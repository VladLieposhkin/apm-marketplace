#!/usr/bin/env python3
"""Deliver an issue in stages, each a separate agent with its own context and model.

The basic pack is one SKILL.md: every step is prose, and we hope the agent follows it. Here a
script runs the steps in order, and code checks each one before the next starts. The agents only
do what needs judgement.

    stage            who                           sees                              gate (code)
    1 start          this script                   git, AGENTS.md                    clean tree, verify passes
    2 test design    test-designer agent (sonnet)  the issue, AGENTS.md, tests/ only  verify now fails: red
    3 lock          this script                   git                               tests committed, sha recorded
    4 implement      implementer agent (opus)      everything; a hook locks tests    tests unchanged, verify passes
    5 report         reporter agent (haiku)        the evidence files                report.md written
    6 evidence       this script                   git                               every file committed

Run it from the root of the project, on a clean main:

    python <path>/deliver.py 7
    python <path>/deliver.py 7 --models sonnet sonnet haiku

Each agent runs headless (`claude -p --output-format json`). Its result, with its tokens and cost,
is saved in .verification/issue-<n>/runs/, and the script writes the ledger, so every row is
written when its stage ends.
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
AGENTS = HERE / "agents"
LOCK = HERE / "check_tests_unchanged.py"


class Stop(Exception):
    """A gate failed: the run stops here, and says why."""


# ---------------------------------------------------------------- small helpers


def adapter(agents_md):
    """The evidence-adapter block's keys, such as setup and verify."""
    m = re.search(r"```ya?ml evidence-adapter\n(.*?)```|```evidence-adapter\n(.*?)```", agents_md, re.S)
    if not m:
        return {}
    block = m.group(1) or m.group(2)
    return dict(re.findall(r"^(\w+):\s*(.+?)\s*$", block, re.M))


def agent(name):
    """An agent file: (frontmatter dict, body)."""
    text = (AGENTS / f"{name}.md").read_text(encoding="utf-8")
    _, front, body = text.split("---", 2)
    return dict(re.findall(r"^(\w+):\s*(.+?)\s*$", front, re.M)), body.strip()


def run(cmd, cwd=".", log=None):
    result = subprocess.run(cmd, cwd=cwd, shell=isinstance(cmd, str), capture_output=True, text=True, encoding="utf-8")
    if log:
        Path(log).write_text(result.stdout + result.stderr, encoding="utf-8")
    return result


def git(*args):
    result = run(["git", *args])
    if result.returncode != 0:
        raise Stop(f"git {' '.join(args)}: {result.stderr.strip()}")
    return result.stdout.strip()


class Ledger:
    def __init__(self, path):
        self.path = path
        if not path.exists():
            path.write_text("| Time (UTC) | Step | Action | Result |\n| --- | --- | --- | --- |\n", encoding="utf-8")

    def row(self, step, action, result):
        with open(self.path, "a", encoding="utf-8") as f:
            f.write(f"| {time.strftime('%H:%M', time.gmtime())} | {step} | {action} | {result} |\n")
        print(f"{step}: {result}")


def ask_agent(name, prompt, cwd, model, runs_dir, settings=None):
    """Run one agent headless. Returns its JSON result, saved to runs/<name>.json."""
    front, body = agent(name)
    cmd = ["claude", "-p", prompt, "--output-format", "json", "--append-system-prompt", body,
           "--model", model or front.get("model", "sonnet"), "--allowedTools", front["tools"],
           "--permission-mode", "acceptEdits", "--no-session-persistence", "--max-turns", "60"]
    if settings:
        cmd += ["--settings", json.dumps(settings)]
    result = run(cmd, cwd=cwd)
    try:
        data = json.loads(result.stdout)
    except json.JSONDecodeError:
        raise Stop(f"{name} didn't finish: {result.stderr.strip()[:300]}")
    (runs_dir / f"{name}.json").write_text(json.dumps(data, indent=2), encoding="utf-8")
    if data.get("is_error"):
        raise Stop(f"{name} stopped: {data.get('result', '')[:300]}")
    return data


def usage(data):
    u = data.get("usage") or {}
    tokens = sum(u.get(k) or 0 for k in ("input_tokens", "output_tokens",
                                         "cache_creation_input_tokens", "cache_read_input_tokens"))
    return f"{data.get('num_turns')} turns, {tokens // 1000}k tokens, ${data.get('total_cost_usd') or 0:.2f}"


# ---------------------------------------------------------------- the stages


def deliver(n, models):
    root = Path(".").resolve()
    agents_md = (root / "AGENTS.md").read_text(encoding="utf-8")
    verify = adapter(agents_md).get("verify")
    if not verify:
        raise Stop("no verify command in AGENTS.md's evidence-adapter block")

    # 1. Start: clean tree, a passing verify, a new branch.
    if git("status", "--porcelain"):
        raise Stop("the working tree isn't clean")
    if run(verify).returncode != 0:
        raise Stop(f"`{verify}` fails before any change: fix main first")
    git("switch", "-c", f"issue-{n}")
    folder = root / ".verification" / f"issue-{n}"
    runs_dir = folder / "runs"
    runs_dir.mkdir(parents=True)
    ledger = Ledger(folder / "ledger.md")
    found = run(["gh", "issue", "view", str(n), "--json", "title,body,url"])
    if found.returncode != 0:
        raise Stop(f"couldn't read issue {n} with gh: {found.stderr.strip()}")
    issue = json.loads(found.stdout)
    (folder / "issue.md").write_text(f"# {issue['title']}\n\n{issue['url']}\n\n{issue['body']}\n", encoding="utf-8")
    ledger.row("Start", f"clean tree, `{verify}`, branch issue-{n}", "verify passed")

    # 2. Test design, in a folder with no src/: the agent can't read the code, because it isn't there.
    with tempfile.TemporaryDirectory(prefix="test-design-") as tmp:
        tmp = Path(tmp)
        for name in ("AGENTS.md", "package.json"):
            if (root / name).exists():
                shutil.copy(root / name, tmp / name)
        shutil.copytree(root / "tests", tmp / "tests")
        shutil.copy(folder / "issue.md", tmp / "issue.md")
        before = {p.relative_to(tmp).as_posix(): p.read_bytes() for p in (tmp / "tests").rglob("*") if p.is_file()}
        data = ask_agent("test-designer", f"Write the failing tests for the issue in issue.md (#{n}).",
                         tmp, models[0], runs_dir)
        written = [p.relative_to(tmp).as_posix() for p in (tmp / "tests").rglob("*")
                   if p.is_file() and before.get(p.relative_to(tmp).as_posix()) != p.read_bytes()]
        if not written:
            raise Stop("the test designer wrote no tests")
        changed_existing = [w for w in written if w in before]
        if changed_existing:
            raise Stop(f"the test designer changed existing tests: {', '.join(changed_existing)}")
        for rel in written:
            (root / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(tmp / rel, root / rel)
    ledger.row("Test design", f"test-designer wrote {', '.join(written)}", usage(data))

    # Red: with new tests and no code, verify has to fail. If it passes, the tests don't test the change.
    if run(verify, log=folder / "red.log").returncode == 0:
        raise Stop("verify passes with the new tests and no code: they don't test the change")
    ledger.row("Red", f"`{verify}` with the new tests", "failed, as it should (red.log)")

    # 3. Lock: commit the tests on their own, and record the commit.
    git("add", "--", *written)
    git("commit", "-m", f"test: tests for #{n}, from the issue alone")
    sha = git("rev-parse", "HEAD")
    (folder / "tests-commit").write_text(sha + "\n", encoding="utf-8")
    (folder / "tests.txt").write_text("\n".join(written) + "\n", encoding="utf-8")
    ledger.row("Lock", f"committed the tests as {sha[:8]}", f"{len(written)} file(s) locked")

    # 4. Implement, with a hook that blocks edits to the locked tests. Up to three rounds.
    hook = {"hooks": {"PreToolUse": [{"matcher": "Edit|Write|MultiEdit|NotebookEdit", "hooks": [
        {"type": "command", "command": f'python "{LOCK.as_posix()}" --hook'}]}]}}
    prompt = (f"Make the failing tests for issue #{n} pass. The issue is in .verification/issue-{n}/issue.md, "
              f"and the locked tests are listed in .verification/issue-{n}/tests.txt.")
    for attempt in (1, 2, 3):
        data = ask_agent("implementer", prompt, root, models[1], runs_dir, settings=hook)
        ledger.row("Implement", f"implementer, round {attempt}", usage(data))
        if run(["python", str(LOCK), str(n)]).returncode != 0:
            raise Stop("the implementer changed a locked test: see check_tests_unchanged.py's output")
        if run(verify, log=folder / "verify.log").returncode == 0:
            ledger.row("Verify", f"`{verify}`", "passed (verify.log)")
            break
        ledger.row("Verify", f"`{verify}`", "failed: back to the implementer")
        prompt = f"`{verify}` still fails. Its output is in .verification/issue-{n}/verify.log. " + prompt
    else:
        raise Stop("verify still fails after three rounds")
    git("add", "-A", "--", ".", f":!.verification/issue-{n}")
    git("commit", "-m", f"feat: deliver #{n}: {issue['title']}")

    # 5. Report, by a small model, from the files alone.
    data = ask_agent("reporter", f"Write .verification/issue-{n}/report.md for issue #{n}.", root, models[2], runs_dir)
    if not (folder / "report.md").exists():
        raise Stop("the reporter wrote no report.md")
    ledger.row("Report", "reporter wrote report.md", usage(data))

    # 6. Evidence: commit the folder, then check git has every file.
    ledger.row("Evidence", "commit .verification/", "committed")
    git("add", "-f", "--", str(folder.relative_to(root)))
    git("commit", "-m", f"evidence: #{n}")
    tree = git("ls-tree", "-r", "--name-only", "HEAD", "--", f".verification/issue-{n}/").splitlines()
    missing = [f for f in ("issue.md", "ledger.md", "red.log", "verify.log", "report.md", "tests-commit")
               if f".verification/issue-{n}/{f}" not in tree]
    if missing:
        raise Stop(f"not committed: {', '.join(missing)}")
    print(f"Delivered #{n} on issue-{n}. Evidence: .verification/issue-{n}/")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("issue", type=int)
    parser.add_argument("--models", nargs=3, metavar=("DESIGNER", "IMPLEMENTER", "REPORTER"),
                        help="override the models in the agent files")
    args = parser.parse_args(argv)
    try:
        deliver(args.issue, args.models or [None, None, None])
    except Stop as stop:
        print(f"Stopped: {stop}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
