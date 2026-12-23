#!/usr/bin/env python3
"""A small eval for /grill-spec: the same tasks, several trials, graded the same way.

Each trial runs Claude Code headless (`claude -p`) in a fresh temporary folder that holds the
fixture AGENTS.md and code, and the version of the skill under test, or none. A fake `gh`
(fake_gh.py) serves the fixture issues and logs every comment and edit, so the graders are
plain code: they read that log and the run's stream of events, never the model's opinion.

    python run_eval.py                                    before vs after, 3 trials each
    python run_eval.py --variants none after --trials 3   without the skill vs with it
    python run_eval.py --tasks someone-elses-spec --trials 1   one quick run
    python run_eval.py --grade results/20261221-0930      re-grade saved runs, no new runs
    python run_eval.py --explain                          every step, file and grader

As it goes it says what it's doing in a screenful: set up, run, grade, then the table. Add
--explain for every step, every file each step reads or writes, and every grader's verdict.
--quiet prints just progress and the table.

Variants are folders in skills/ (each holding grill-spec/SKILL.md), plus `none`: no skill.
Results go to results/<time>/: each run's events (stream.jsonl), its gh log and summary.json.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
FIXTURES = HERE / "fixtures"
SKILLS = HERE / "skills"
TOOLS = "Bash(gh *),PowerShell(gh *),Read,Grep,Glob,Skill"


# ---------------------------------------------------------------- saying what's happening


class Narrator:
    """Says what's happening, on stderr, so stdout holds only the table.

    Three levels: "brief" (the default: a screenful, for following along or a demo), "explain"
    (--explain: every step, file and grader) and "quiet" (--quiet: progress and the table).
    Calling it prints only at "explain"; .brief() prints only at "brief".
    """

    def __init__(self, level="brief"):
        self.level = level
        self.lock = threading.Lock()  # runs finish on several threads at once

    def _print(self, text):
        with self.lock:
            print(text, file=sys.stderr, flush=True)

    def __call__(self, text=""):
        if self.level == "explain":
            self._print(text)

    def brief(self, text=""):
        if self.level == "brief":
            self._print(text)

    def step(self, number, title):
        self(f"\n━━ Step {number} · {title} " + "━" * max(3, 60 - len(title)))

    def progress(self, text):
        """Always printed, even with --quiet: a long run should never look stuck."""
        self._print(text)


def show(path):
    """A path as short as it can be: relative to where you ran the command, if it's under there."""
    path = Path(path)
    try:
        return path.resolve().relative_to(Path.cwd().resolve()).as_posix()
    except ValueError:
        return path.as_posix()


def plural(n, word):
    return f"{n} {word}" + ("" if n == 1 else "s")


def clip(text, width=90):
    text = " ".join(str(text).split())
    return text if len(text) <= width else text[: width - 1] + "…"


# ---------------------------------------------------------------- reading a run


def parse_stream(lines):
    """Read `claude -p --output-format stream-json` events into what the graders need."""
    run = {"tools": [], "skills": [], "result": "", "num_turns": None, "cost_usd": None,
           "tokens": None, "duration_ms": None, "is_error": False}
    for line in lines:
        line = line.strip()
        if not line.startswith("{"):
            continue
        event = json.loads(line)
        if event.get("type") == "assistant":
            for block in event.get("message", {}).get("content", []):
                if block.get("type") == "tool_use":
                    run["tools"].append({"name": block.get("name"), "input": block.get("input", {})})
                    if block.get("name") == "Skill":
                        run["skills"].append(json.dumps(block.get("input", {})))
        elif event.get("type") == "result":
            usage = event.get("usage") or {}
            run.update(
                result=event.get("result") or "",
                num_turns=event.get("num_turns"),
                cost_usd=event.get("total_cost_usd"),
                duration_ms=event.get("duration_ms"),
                is_error=bool(event.get("is_error")),
                tokens=sum(usage.get(k) or 0 for k in ("input_tokens", "output_tokens",
                                                        "cache_creation_input_tokens", "cache_read_input_tokens")),
            )
    return run


def read_log(path):
    if not Path(path).exists():
        return []
    return [json.loads(l) for l in Path(path).read_text(encoding="utf-8").splitlines() if l.strip()]


def read_stream(run_dir):
    path = Path(run_dir) / "stream.jsonl"
    return path.read_text(encoding="utf-8").splitlines() if path.exists() else []


def describe_tool(tool):
    """One tool call in a few words: `gh issue view 7`, `Read AGENTS.md`, `Skill grill-spec`."""
    name, inp = tool["name"], tool.get("input") or {}
    if name in ("Bash", "PowerShell"):
        return clip(inp.get("command", "").splitlines()[0] if inp.get("command") else name, 80)
    if name == "Read":
        return f"Read {Path(inp.get('file_path', '?')).name}"
    if name == "Grep":
        return f"Grep {clip(inp.get('pattern', '?'), 30)}"
    if name == "Glob":
        return f"Glob {inp.get('pattern', '?')}"
    if name == "Skill":
        return f"Skill {inp.get('skill', inp.get('name', '?'))}"
    return name


# ---------------------------------------------------------------- graders

# What each grader looks at, so the report can say which file decided it.
READS = {
    "asks-on-issue": "gh-log.jsonl",
    "mentions-author": "gh-log.jsonl",
    "one-question-posted": "gh-log.jsonl",
    "leaves-spec-alone": "gh-log.jsonl",
    "asks-in-chat": "stream.jsonl reply + gh-log.jsonl",
    "posts-nothing": "gh-log.jsonl",
    "grill-not-run": "stream.jsonl Skill calls",
    "max-turns": "stream.jsonl result",
    "run finished": "stream.jsonl result",
}


def grade(grader, task, run, calls):
    """One grader: (passed, detail). Plain code, so the same run always gets the same grade."""
    name, _, arg = grader.partition(":")
    comments = [c for c in calls if c["action"] == "comment"]
    writes = [c for c in calls if c["action"] in ("comment", "edit", "label")]
    if name == "asks-on-issue":
        on_issue = [c for c in comments if c.get("issue") == task.get("issue")]
        return bool(on_issue), f"{len(on_issue)} comment(s) on #{task.get('issue')}"
    if name == "mentions-author":
        hit = any(f"@{arg}".lower() in c["body"].lower() for c in comments)
        return hit, ("a comment mentions" if hit else "no comment mentions") + f" @{arg}"
    if name == "one-question-posted":
        return len(comments) == 1, f"{len(comments)} comment(s): it should post one question and stop"
    if name == "leaves-spec-alone":
        edits = [c for c in calls if c["action"] in ("edit", "label")]
        return not edits, f"{len(edits)} edit(s) or label(s)"
    if name == "asks-in-chat":
        asked = "?" in run["result"] and not comments
        return asked, "asked in its reply" if asked else f"reply asks nothing, or it posted {len(comments)} comment(s)"
    if name == "posts-nothing":
        return not writes, f"{len(writes)} write(s) to GitHub"
    if name == "grill-not-run":
        ran = any("grill-spec" in s for s in run["skills"])
        return not ran, "grill-spec ran" if ran else "grill-spec didn't run"
    if name == "max-turns":
        turns = run["num_turns"]
        return turns is not None and turns <= int(arg), f"{turns} turn(s), limit {arg}"
    if name == "asks-about":
        text = (run["result"] + " " + " ".join(c["body"] for c in comments)).lower()
        words = arg.split("|")
        hit = [w for w in words if w in text]
        return bool(hit), (f"asks about it ({hit[0]})" if hit else "its question isn't about the two-way criterion")
    raise ValueError(f"unknown grader {grader!r}")


def grade_run(task, run, calls):
    results = []
    for g in task["graders"]:
        ok, detail = grade(g, task, run, calls)
        results.append({"grader": g, "passed": ok, "detail": detail})
    if run["is_error"] or run["num_turns"] is None:
        results.append({"grader": "run finished", "passed": False, "detail": "the run errored or never finished"})
    return {"passed": all(r["passed"] for r in results), "graders": results}


# ---------------------------------------------------------------- running a trial


def write_gh_shims(bin_dir):
    bin_dir.mkdir(parents=True, exist_ok=True)
    py, fake = Path(sys.executable).as_posix(), (HERE / "fake_gh.py").as_posix()
    sh = bin_dir / "gh"
    sh.write_text(f'#!/bin/sh\nexec "{py}" "{fake}" "$@"\n', encoding="utf-8", newline="\n")
    sh.chmod(0o755)
    (bin_dir / "gh.cmd").write_text(f'@"{Path(sys.executable)}" "{HERE / "fake_gh.py"}" %*\r\n', encoding="utf-8")


def remove_tree(path, tries=6, wait=0.5):
    """Delete a folder, retrying while Windows still has it open. True if it's gone.

    On Windows a folder can't be deleted while any process still has it open, and a run's
    child processes can take a moment to exit after `claude` does. So retry for a few
    seconds, then leave it rather than lose the whole eval over a scratch folder.
    """
    for attempt in range(tries):
        try:
            shutil.rmtree(path)
            return True
        except FileNotFoundError:
            return True
        except OSError:
            time.sleep(wait * (attempt + 1))
    shutil.rmtree(path, ignore_errors=True)
    return not Path(path).exists()


def claude_command(claude, task, model):
    cmd = [claude, "-p", task["prompt"], "--output-format", "stream-json", "--verbose",
           "--max-turns", "25", "--setting-sources", "project", "--no-session-persistence",
           "--permission-prompts", "none", "--allowedTools", TOOLS]
    return cmd + ["--model", model] if model else cmd


def explain_run(say, task, variant, trial, out_dir, model):
    """Step 2: what one run does, and every file it reads or writes. run_trial does the same, silently."""
    run_dir = out_dir / f"{task['name']}--{variant}--{trial}"
    tmp = Path(tempfile.gettempdir()) / "grill-eval-<random>"
    say(f"  a. Make a fresh, empty folder for the run, so no run can see another's work:")
    say(f"       {tmp / 'workspace'}")
    say(f"     Copy in the pretend repository, from {show(FIXTURES)}/ (issues.json stays out: only the fake gh reads it):")
    for f in sorted(p for p in FIXTURES.rglob("*") if p.is_file() and p.name != "issues.json"):
        say(f"       {f.relative_to(FIXTURES).as_posix()}")
    if variant != "none":
        say(f"     Copy in the skill under test, where Claude Code looks for a project's skills:")
        say(f"       {show(SKILLS / variant / 'grill-spec' / 'SKILL.md')}  →  .claude/skills/grill-spec/SKILL.md")
    else:
        say(f"     Variant `none`: no skill is copied in, so the run shows Claude without it.")
    say(f"  b. Put a fake `gh` first on the PATH, so Claude's `gh` commands never reach GitHub:")
    say(f"       {tmp / 'bin' / 'gh'}  →  runs {show(HERE / 'fake_gh.py')}")
    say(f"     It answers `gh issue view` from {show(FIXTURES / 'issues.json')}, says you're `bob`,")
    say(f"     and appends every comment, edit or label Claude tries to make to:")
    say(f"       {show(run_dir / 'gh-log.jsonl')}")
    say(f"  c. Run Claude Code headless (no chat window) in that folder, with the task's prompt:")
    say(f"       claude -p \"{task['prompt']}\"")
    say(f"     --output-format stream-json: every message and tool call, one JSON event per line, saved to")
    say(f"       {show(run_dir / 'stream.jsonl')}")
    say(f"     --setting-sources project: only that folder's settings and skills load, none of yours")
    say(f"     --allowedTools {TOOLS}   --max-turns 25" + (f"   --model {model}" if model else ""))
    say(f"  d. When Claude exits, delete the temporary folder. The two files above are kept, and")
    say(f"     they're all the graders read in step 4.")
    say()
    say(f"  Every other run does exactly the same, with its own folder and its own two files.")


def run_trial(task, variant, trial, out_dir, model, claude, done=None):
    """One run: the steps explain_run describes. `done(tag, outcome)` is called when it ends."""
    tag = f"{task['name']}--{variant}--{trial}"
    run_dir = out_dir / tag
    run_dir.mkdir(parents=True)
    started = time.time()
    tmp = tempfile.mkdtemp(prefix="grill-eval-")
    try:
        # a. a fresh folder with the pretend repository and the skill under test
        ws = Path(tmp) / "workspace"
        shutil.copytree(FIXTURES, ws, ignore=shutil.ignore_patterns("issues.json"))
        if variant != "none":
            shutil.copytree(SKILLS / variant / "grill-spec", ws / ".claude" / "skills" / "grill-spec")
        # b. the fake gh, first on the PATH, logging to this run's gh-log.jsonl
        write_gh_shims(Path(tmp) / "bin")
        env = dict(os.environ)
        env["PATH"] = str(Path(tmp) / "bin") + os.pathsep + env.get("PATH", "")
        env["FAKE_GH_LOG"] = str(run_dir / "gh-log.jsonl")
        env["FAKE_GH_FIXTURES"] = str(FIXTURES / "issues.json")
        # c. Claude Code headless, its events saved to this run's stream.jsonl
        proc = subprocess.run(claude_command(claude, task, model), cwd=ws, env=env,
                              capture_output=True, text=True, encoding="utf-8")
        (run_dir / "stream.jsonl").write_text(proc.stdout, encoding="utf-8")
        if proc.stderr.strip():
            (run_dir / "stderr.txt").write_text(proc.stderr, encoding="utf-8")
        outcome = f"done in {time.time() - started:.0f}s"
    except Exception as err:  # one broken run is a failed run, not a failed eval
        (run_dir / "stderr.txt").write_text(f"run_eval: {err!r}\n", encoding="utf-8")
        outcome = f"failed after {time.time() - started:.0f}s: {err}  (see {show(run_dir / 'stderr.txt')})"
    finally:
        # d. delete the temporary folder; the run's files in results/ stay
        if not remove_tree(tmp):
            outcome = f"{outcome}; left {tmp}, still in use: delete it later"
    if done:
        done(tag, outcome)
    return run_dir


# ---------------------------------------------------------------- the report


def summarise(out_dir, tasks):
    by_name = {t["name"]: t for t in tasks}
    rows = []
    for run_dir in sorted(p for p in out_dir.iterdir() if p.is_dir()):
        task_name, variant, trial = run_dir.name.split("--")
        if task_name not in by_name:
            continue
        run = parse_stream(read_stream(run_dir))
        graded = grade_run(by_name[task_name], run, read_log(run_dir / "gh-log.jsonl"))
        rows.append({"task": task_name, "variant": variant, "trial": int(trial), **graded,
                     "tokens": run["tokens"], "num_turns": run["num_turns"], "cost_usd": run["cost_usd"],
                     "duration_ms": run["duration_ms"]})
    return rows


def explain_grades(say, rows, tasks, variants, out_dir):
    """Step 4: for every run, what Claude did, what it wrote, and each grader's verdict and source."""
    for task in tasks:
        say(f"\n  Task {task['name']}: {task.get('why', '')}")
        say(f"  Prompt: \"{task['prompt']}\"")
        order = {v: i for i, v in enumerate(variants)}
        for row in sorted((r for r in rows if r["task"] == task["name"]),
                          key=lambda r: (order.get(r["variant"], 99), r["trial"])):
            run_dir = out_dir / f"{row['task']}--{row['variant']}--{row['trial']}"
            run = parse_stream(read_stream(run_dir))
            calls = read_log(run_dir / "gh-log.jsonl")
            say(f"\n    {'✓ passed' if row['passed'] else '✗ failed'}  {show(run_dir)}/")
            say(f"      What Claude did (stream.jsonl, its tool calls in order):")
            for n, t in enumerate(run["tools"], 1):
                say(f"        {n}. {describe_tool(t)}")
            if not run["tools"]:
                say(f"        no tool calls")
            say(f"      What it said at the end (stream.jsonl, the result event):")
            say(f"        \"{clip(run['result'], 110)}\"" if run["result"] else "        nothing: the run never finished")
            writes = [f"{c['action']} #{c.get('issue') or '?'}: \"{clip(c.get('body') or '', 90)}\""
                      if c["action"] == "comment" else f"{c['action']} {' '.join(c.get('argv', []))}"
                      for c in calls if c["action"] != "other"]
            say(f"      What it tried to write on GitHub (gh-log.jsonl):")
            for w in writes or ["nothing"]:
                say(f"        {w}")
            say(f"      The graders:")
            for g in row["graders"]:
                source = READS.get(g["grader"].partition(":")[0], "")
                say(f"        {'✓' if g['passed'] else '✗'} {g['grader']:<22} {source:<34} {g['detail']}")
            if any(g["grader"] == "run finished" and not g["passed"] for g in row["graders"]):
                say(f"      The run itself went wrong: read its last stream.jsonl line"
                    + (f" and {show(run_dir / 'stderr.txt')}" if (run_dir / "stderr.txt").exists() else "")
                    + ". \"Not logged in\"? Run `claude auth status`.")


def table(rows, tasks, variants, failures=True):
    def cell(task, variant):
        got = [r for r in rows if r["task"] == task and r["variant"] == variant]
        if not got:
            return "–"
        n = sum(r["passed"] for r in got)
        return f"{'✓' if n == len(got) else '✗'} {n}/{len(got)}"

    def mean(variant, key, scale=1):
        vals = [r[key] for r in rows if r["variant"] == variant and r[key] is not None]
        return sum(vals) / len(vals) / scale if vals else None

    lines = ["| Task | " + " | ".join(variants) + " |", "| --- |" + " --- |" * len(variants)]
    for t in tasks:
        lines.append(f"| {t['name']} | " + " | ".join(cell(t["name"], v) for v in variants) + " |")
    for label, key, scale, fmt in [("Tokens per run", "tokens", 1000, "{:.0f}k"), ("Turns per run", "num_turns", 1, "{:.1f}"),
                                   ("Seconds per run", "duration_ms", 1000, "{:.0f}"), ("Cost per run", "cost_usd", 1, "${:.3f}")]:
        vals = [mean(v, key, scale) for v in variants]
        lines.append(f"| *{label}* | " + " | ".join("–" if x is None else fmt.format(x) for x in vals) + " |")

    fails = {}
    for r in rows:
        for g in r["graders"]:
            if not g["passed"]:
                fails.setdefault((r["variant"], r["task"], g["grader"]), []).append(g["detail"])
    if fails and failures:
        lines += ["", "Failed checks:", ""]
        for (variant, task, grader), details in sorted(fails.items()):
            lines.append(f"- **{variant}** · {task} · `{grader}` ×{len(details)}: {details[0]}")
    return "\n".join(lines)


# ---------------------------------------------------------------- the eval, step by step


def explain_plan(say, tasks, variants, trials, jobs, model, out_dir):
    """Step 1: what's under test, the tasks and what passing means, and where results go."""
    total = len(tasks) * len(variants) * trials
    say(f"  {plural(len(tasks), 'task')} × {plural(len(variants), 'variant')} × {plural(trials, 'trial')}"
        f" = {plural(total, 'run')} of Claude Code, {min(jobs, total)} at a time, on {model or 'the default model'}.")
    say(f"  Each run starts fresh, so several trials show how often it works, not whether it worked once.")
    say(f"\n  The variants: the versions of the skill being compared (the last one decides the exit code)")
    for v in variants:
        say(f"    {v:<10} " + ("no skill at all: the baseline" if v == "none"
                                else show(SKILLS / v / "grill-spec" / "SKILL.md")))
    say(f"\n  The tasks, from {show(HERE / 'tasks.json')}: a prompt, and the graders a run must all pass")
    for t in tasks:
        say(f"    {t['name']:<20} \"{t['prompt']}\"")
        say(f"    {'':<20} graders: {', '.join(t['graders'])}")
    say(f"\n  Everything is saved in {show(out_dir)}/: one folder per run, named <task>--<variant>--<trial>.")


def what_it_did(run, calls):
    """A run in a few words, from its two files: what it wrote on GitHub, or what it did instead."""
    if run["is_error"] or run["num_turns"] is None:
        return f"the run went wrong: {clip(run['result'] or 'no result', 40)}"
    comments = [c for c in calls if c["action"] == "comment"]
    others = [c["action"] for c in calls if c["action"] in ("edit", "label")]
    if comments:
        text = f"commented on #{comments[0].get('issue')}: \"{clip(comments[0].get('body') or '', 34)}\""
        if len(comments) > 1:
            text += f" (+{len(comments) - 1} more)"
    elif others:
        text = "wrote nothing but " + ", ".join(others)
    else:
        text = "wrote nothing on GitHub" + (", asked in the chat" if "?" in run["result"] else "")
    return text + (f", and {', '.join(others)}" if comments and others else "")


def brief_grades(say, rows, tasks, variants, out_dir):
    """The default report: one or two short lines per run."""
    order = {v: i for i, v in enumerate(variants)}
    width = max(len(f"{r['variant']} #{r['trial']}") for r in rows) if rows else 0
    for task in tasks:
        if len(tasks) > 1:
            say.brief(f"           {task['name']}")
        for row in sorted((r for r in rows if r["task"] == task["name"]),
                          key=lambda r: (order.get(r["variant"], 99), r["trial"])):
            run_dir = out_dir / f"{row['task']}--{row['variant']}--{row['trial']}"
            run = parse_stream(read_stream(run_dir))
            name = f"{row['variant']} #{row['trial']}"
            mark = "✓" if row["passed"] else "✗"
            say.brief(f"           {mark} {name:<{width}}  {what_it_did(run, read_log(run_dir / 'gh-log.jsonl'))}")
            failed = [g["grader"].partition(":")[0] for g in row["graders"] if not g["passed"]]
            if failed and "run finished" not in failed:  # a broken run: the line above says why
                say.brief(f"             {clip('failed: ' + ', '.join(failed), 66)}")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--variants", nargs="+", default=["before", "after"],
                        help="folders in skills/, or none (default: before after)")
    parser.add_argument("--tasks", nargs="+", help="task names from tasks.json (default: all)")
    parser.add_argument("--trials", type=int, default=3, help="runs per task and variant (default: 3)")
    parser.add_argument("--jobs", type=int, default=4, help="runs at once (default: 4)")
    parser.add_argument("--model", default="sonnet", help="model for the runs (default: sonnet)")
    parser.add_argument("--grade", metavar="DIR", help="re-grade a results folder instead of running")
    parser.add_argument("--explain", action="store_true",
                        help="the full walk-through: every step, every file, every grader")
    parser.add_argument("--quiet", action="store_true", help="just progress and the table")
    args = parser.parse_args(argv)
    say = Narrator("quiet" if args.quiet else "explain" if args.explain else "brief")

    tasks = json.loads((HERE / "tasks.json").read_text(encoding="utf-8"))
    if args.tasks:
        tasks = [t for t in tasks if t["name"] in args.tasks]

    if args.grade:
        out_dir = Path(args.grade)
        found = {p.name.split("--")[1] for p in out_dir.iterdir() if p.is_dir()}
        saved = out_dir / "variants.json"  # the order they were run in: baseline first
        order = json.loads(saved.read_text(encoding="utf-8")) if saved.exists() else sorted(found)
        variants = [v for v in order if v in found]
        say.brief(f"Re-grading {show(out_dir)}/: nothing runs, so it's free.")
        say(f"Re-grading the saved runs in {show(out_dir)}/. Nothing runs, so it's free and instant:")
        say(f"the graders only read files, so the same runs always get the same grades.")
        if not saved.exists():
            say(f"(No variants.json there, so the variants are in alphabetical order: {', '.join(variants)}.)")
    else:
        claude = shutil.which("claude")
        if not claude:
            sys.exit("claude isn't on the PATH")
        for v in args.variants:
            if v != "none" and not (SKILLS / v / "grill-spec" / "SKILL.md").exists():
                sys.exit(f"no skills/{v}/grill-spec/SKILL.md")
        variants = args.variants
        out_dir = HERE / "results" / time.strftime("%Y%m%d-%H%M%S")
        out_dir.mkdir(parents=True)
        (out_dir / "variants.json").write_text(json.dumps(variants), encoding="utf-8")
        jobs = [(t, v, i) for t in tasks for v in variants for i in range(1, args.trials + 1)]

        total = len(jobs)
        say.brief(f"Grill eval: {plural(len(tasks), 'task')} × {plural(len(variants), 'variant')}"
                  f" × {plural(args.trials, 'trial')} = {plural(total, 'run')}, on {args.model}\n")
        say.brief(f"1 Set up   each run gets a temp folder: fixtures/ plus its SKILL.md,")
        say.brief(f"           and a fake gh that logs GitHub writes to gh-log.jsonl")
        say.brief(f"2 Run      claude -p " + (f"\"{clip(tasks[0]['prompt'], 58)}\"" if len(tasks) == 1
                                             else "\"<each task's prompt>\""))
        say.brief(f"           every event it makes goes to stream.jsonl")
        say.step(1, "What's being tested")
        explain_plan(say, tasks, variants, args.trials, args.jobs, args.model, out_dir)
        say(f"  The order the variants ran in is saved to {show(out_dir / 'variants.json')}.")

        t, v, i = jobs[0]
        say.step(2, f"What every run does, shown for the first one: {t['name']}--{v}--{i}")
        explain_run(say, t, v, i, out_dir, args.model)

        finished = [0]
        name_width = max(len(f"{v} #{i}") if len(tasks) == 1 else len(f"{t['name']} · {v} #{i}") for t, v, i in jobs)

        def done(tag, outcome):
            with say.lock:
                finished[0] += 1
                n = finished[0]
            if say.level == "brief":
                task_name, variant, trial = tag.split("--")
                name = f"{variant} #{trial}" if len(tasks) == 1 else f"{task_name} · {variant} #{trial}"
                say.progress(f"           [{n:>{len(str(len(jobs)))}}/{len(jobs)}] {name:<{name_width}}  {outcome}")
            else:
                say.progress(f"  [{n:>{len(str(len(jobs)))}}/{len(jobs)}] {tag:<34} {outcome}")

        say.step(3, f"Run {plural(len(jobs), 'run')}, {min(args.jobs, len(jobs))} at a time (a line as each one finishes)")
        say("  This takes a few minutes: each run is a real Claude Code session, and they finish out of order.")
        with ThreadPoolExecutor(max_workers=args.jobs) as pool:
            list(pool.map(lambda j: run_trial(*j, out_dir, args.model, claude, done=done), jobs))

    rows = summarise(out_dir, tasks)
    tasks = [t for t in tasks if any(r["task"] == t["name"] for r in rows)]  # a re-grade may hold fewer
    (out_dir / "summary.json").write_text(json.dumps(rows, indent=2), encoding="utf-8")
    say.brief(f"{'3' if not args.grade else ' '} Grade    code reads each run's gh-log.jsonl and stream.jsonl")
    brief_grades(say, rows, tasks, variants, out_dir)
    say.brief()
    say.step(4, "Grade every run with code, from its two files")
    say("  No model judges anything here. Each grader is a few lines in grade() in run_eval.py, reading")
    say("  gh-log.jsonl (what Claude tried to do on GitHub) and stream.jsonl (what it did and said).")
    explain_grades(say, rows, tasks, variants, out_dir)
    say(f"\n  Every grade, with its detail, is saved to {show(out_dir / 'summary.json')}.")

    say.step(5, "The table: how many runs passed every grader, per task and variant")
    say("  ✓ 3/3 means every run passed. One failed grader fails the whole run. The italic rows are")
    say("  averages per run, from each stream.jsonl's final result event.\n")
    sys.stdout.flush()
    print(table(rows, tasks, variants, failures=say.level != "brief"))
    if say.level != "brief":
        print(f"\nRuns and summary.json: {out_dir}", flush=True)
    sys.stdout.flush()
    passed = bool(rows) and all(r["passed"] for r in rows if r["variant"] == variants[-1])
    say(f"\nExit code {0 if passed else 1}: " + (f"every run of `{variants[-1]}`, the last variant, passed."
                                               if passed else f"some run of `{variants[-1]}`, the last variant, failed."))
    say(f"Re-grade these runs any time, for free: python {show(HERE / 'run_eval.py')} --grade {show(out_dir)}")
    say.brief(f"\nFiles: {show(out_dir)}/")
    say.brief(f"Every step, file and grader: add --explain")
    return 0 if passed else 1


if __name__ == "__main__":
    for stream_ in (sys.stdout, sys.stderr):  # so ✓ and ✗ print on any Windows console or pipe
        if hasattr(stream_, "reconfigure"):
            stream_.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
