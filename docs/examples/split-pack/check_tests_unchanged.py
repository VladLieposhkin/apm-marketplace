#!/usr/bin/env python3
"""The tests lock: once the tests for an issue are committed, nobody changes them.

The test designer's tests say what the issue asks for. If the implementer could edit them, a
failing test could be "fixed" by weakening it. So the tests commit is recorded in
.verification/issue-<n>/tests-commit, and every file in it is locked from then on.

The same rule, in two places:

    python check_tests_unchanged.py <n>      a check: exit 1 if a locked test changed since its
                                             commit, committed or not. Run it after the implementer.
    python check_tests_unchanged.py --hook   a Claude Code PreToolUse hook: exit 2 blocks an Edit
                                             or Write to a locked test before it happens.

The hook stops the agent's file tools; a shell command such as `sed -i` gets past it. The check
catches that too, because it reads git, not the agent's tool calls. Prevent with the hook,
detect with the check.
"""
import json
import re
import subprocess
import sys
from pathlib import Path


def git(repo, *args):
    result = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, encoding="utf-8")
    if result.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)}: {result.stderr.strip()}")
    return result.stdout


def tests_commit(repo, n):
    marker = Path(repo) / ".verification" / f"issue-{n}" / "tests-commit"
    return marker.read_text(encoding="utf-8").strip() if marker.exists() else None


def locked_files(repo, sha):
    """The files the tests commit added or changed."""
    out = git(repo, "show", "--name-only", "--diff-filter=AM", "--format=", sha)
    return sorted(p for p in out.splitlines() if p.strip())


def changed_since(repo, sha, files):
    """Locked files that differ from the tests commit, in later commits or in the working tree."""
    if not files:
        return []
    out = git(repo, "diff", "--name-only", sha, "--", *files)
    gone = [f for f in files if not (Path(repo) / f).exists()]
    return sorted(set(out.splitlines()) | set(gone))


def issue_of_branch(repo):
    branch = git(repo, "rev-parse", "--abbrev-ref", "HEAD").strip()
    m = re.fullmatch(r"issue-(\d+)", branch)
    return m.group(1) if m else None


def check(repo, n):
    sha = tests_commit(repo, n)
    if sha is None:
        print(f"no .verification/issue-{n}/tests-commit: the tests aren't locked yet", file=sys.stderr)
        return 1
    files = locked_files(repo, sha)
    changed = changed_since(repo, sha, files)
    if changed:
        print(f"locked tests changed since {sha[:8]}: " + ", ".join(changed), file=sys.stderr)
        return 1
    print(f"{len(files)} locked test file(s) unchanged since {sha[:8]}")
    return 0


def hook(event):
    """A PreToolUse event: block an edit to a locked test file."""
    path = (event.get("tool_input") or {}).get("file_path") or (event.get("tool_input") or {}).get("notebook_path")
    repo = Path(event.get("cwd") or ".")
    if not path:
        return 0
    try:
        n = issue_of_branch(repo)
        sha = n and tests_commit(repo, n)
        if not sha:
            return 0
        root = Path(git(repo, "rev-parse", "--show-toplevel").strip())
        rel = Path(path) if not Path(path).is_absolute() else Path(path).resolve().relative_to(root.resolve())
    except (RuntimeError, ValueError):
        return 0
    if rel.as_posix() in locked_files(root, sha):
        print(f"{rel.as_posix()} is a locked test (tests commit {sha[:8]}). Don't change the tests: "
              "if one looks wrong, stop and say which and why.", file=sys.stderr)
        return 2
    return 0


def main(argv):
    if argv[:1] == ["--hook"]:
        return hook(json.load(sys.stdin))
    if len(argv) != 1 or not argv[0].isdigit():
        print(__doc__, file=sys.stderr)
        return 1
    return check(Path("."), argv[0])


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
