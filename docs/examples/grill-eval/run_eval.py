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

Variants are folders in skills/ (each holding grill-spec/SKILL.md), plus `none`: no skill.
Results go to results/<time>/: each run's events (stream.jsonl), its gh log and summary.json.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
FIXTURES = HERE / "fixtures"
SKILLS = HERE / "skills"
TOOLS = "Bash(gh *),PowerShell(gh *),Read,Grep,Glob,Skill"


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


# ---------------------------------------------------------------- graders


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


def run_trial(task, variant, trial, out_dir, model, claude):
    tag = f"{task['name']}--{variant}--{trial}"
    run_dir = out_dir / tag
    run_dir.mkdir(parents=True)
    started = time.time()
    tmp = tempfile.mkdtemp(prefix="grill-eval-")
    try:
        ws = Path(tmp) / "workspace"
        shutil.copytree(FIXTURES, ws, ignore=shutil.ignore_patterns("issues.json"))
        if variant != "none":
            shutil.copytree(SKILLS / variant / "grill-spec", ws / ".claude" / "skills" / "grill-spec")
        write_gh_shims(Path(tmp) / "bin")
        env = dict(os.environ)
        env["PATH"] = str(Path(tmp) / "bin") + os.pathsep + env.get("PATH", "")
        env["FAKE_GH_LOG"] = str(run_dir / "gh-log.jsonl")
        env["FAKE_GH_FIXTURES"] = str(FIXTURES / "issues.json")
        cmd = [claude, "-p", task["prompt"], "--output-format", "stream-json", "--verbose",
               "--max-turns", "25", "--setting-sources", "project", "--no-session-persistence",
               "--permission-prompts", "none", "--allowedTools", TOOLS]
        if model:
            cmd += ["--model", model]
        proc = subprocess.run(cmd, cwd=ws, env=env, capture_output=True, text=True, encoding="utf-8")
        (run_dir / "stream.jsonl").write_text(proc.stdout, encoding="utf-8")
        if proc.stderr.strip():
            (run_dir / "stderr.txt").write_text(proc.stderr, encoding="utf-8")
        print(f"  {tag}: done in {time.time() - started:.0f}s", file=sys.stderr)
    except Exception as err:  # one broken run is a failed run, not a failed eval
        (run_dir / "stderr.txt").write_text(f"run_eval: {err!r}\n", encoding="utf-8")
        print(f"  {tag}: failed after {time.time() - started:.0f}s: {err}", file=sys.stderr)
    finally:
        if not remove_tree(tmp):
            print(f"  {tag}: left {tmp}, still in use; delete it later", file=sys.stderr)
    return run_dir


# ---------------------------------------------------------------- the report


def summarise(out_dir, tasks):
    by_name = {t["name"]: t for t in tasks}
    rows = []
    for run_dir in sorted(p for p in out_dir.iterdir() if p.is_dir()):
        task_name, variant, trial = run_dir.name.split("--")
        if task_name not in by_name:
            continue
        stream = (run_dir / "stream.jsonl").read_text(encoding="utf-8").splitlines() \
            if (run_dir / "stream.jsonl").exists() else []
        run = parse_stream(stream)
        graded = grade_run(by_name[task_name], run, read_log(run_dir / "gh-log.jsonl"))
        rows.append({"task": task_name, "variant": variant, "trial": int(trial), **graded,
                     "tokens": run["tokens"], "num_turns": run["num_turns"], "cost_usd": run["cost_usd"],
                     "duration_ms": run["duration_ms"]})
    return rows


def table(rows, tasks, variants):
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
    if fails:
        lines += ["", "Failed checks:", ""]
        for (variant, task, grader), details in sorted(fails.items()):
            lines.append(f"- **{variant}** · {task} · `{grader}` ×{len(details)}: {details[0]}")
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--variants", nargs="+", default=["before", "after"],
                        help="folders in skills/, or none (default: before after)")
    parser.add_argument("--tasks", nargs="+", help="task names from tasks.json (default: all)")
    parser.add_argument("--trials", type=int, default=3, help="runs per task and variant (default: 3)")
    parser.add_argument("--jobs", type=int, default=4, help="runs at once (default: 4)")
    parser.add_argument("--model", default="sonnet", help="model for the runs (default: sonnet)")
    parser.add_argument("--grade", metavar="DIR", help="re-grade a results folder instead of running")
    args = parser.parse_args(argv)

    tasks = json.loads((HERE / "tasks.json").read_text(encoding="utf-8"))
    if args.tasks:
        tasks = [t for t in tasks if t["name"] in args.tasks]

    if args.grade:
        out_dir = Path(args.grade)
        found = {p.name.split("--")[1] for p in out_dir.iterdir() if p.is_dir()}
        saved = out_dir / "variants.json"  # the order they were run in: baseline first
        order = json.loads(saved.read_text(encoding="utf-8")) if saved.exists() else sorted(found)
        variants = [v for v in order if v in found]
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
        print(f"{len(jobs)} runs, {args.jobs} at a time, into {out_dir}", file=sys.stderr)
        with ThreadPoolExecutor(max_workers=args.jobs) as pool:
            list(pool.map(lambda j: run_trial(*j, out_dir, args.model, claude), jobs))

    rows = summarise(out_dir, tasks)
    (out_dir / "summary.json").write_text(json.dumps(rows, indent=2), encoding="utf-8")
    print(table(rows, tasks, variants))
    print(f"\nRuns and summary.json: {out_dir}")
    return 0 if rows and all(r["passed"] for r in rows if r["variant"] == variants[-1]) else 1


if __name__ == "__main__":
    sys.exit(main())
