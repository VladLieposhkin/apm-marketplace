#!/usr/bin/env python3
"""Claude Code Stop hook: check the required evidence is committed before the agent finishes.

This is deterministic: the same repository state always gives the same answer.

- It only acts on branches named issue-<n>. Any other branch passes.
- It only acts once .verification/issue-<n>/report.md exists in the working tree, which means the
  agent has reached the evidence stage. Before that, the agent may stop to ask a question or to
  wait for approval of its plan, and blocking it then would push it to guess instead of asking.
- Exit 0: nothing to do, or all evidence is present.
- Exit 2: evidence is missing. Claude Code shows stderr to the agent and sends it back to work.
- If the agent has already been sent back once (stop_hook_active), it warns instead of blocking,
  so the session can never get stuck in a loop.
- The runtime evidence folder comes from the repository's stack adapter: the `evidence-adapter`
  block in AGENTS.md (`runtime_evidence: screenshots/` in island-hopper). Without one, it
  expects screenshots/.
"""
import json
import os
import re
import subprocess
import sys

REQUIRED_FILES = ["report.md", "ledger.md", "verify.log"]
DEFAULT_RUNTIME_EVIDENCE = "screenshots/"


def git(repo, *args):
    result = subprocess.run(["git", "-C", repo, *args], capture_output=True, text=True)
    return result.stdout.strip()


def read_adapter(repo):
    """Return the key: value pairs in AGENTS.md's ```yaml evidence-adapter block, or {}."""
    try:
        with open(os.path.join(repo, "AGENTS.md"), encoding="utf-8") as file:
            text = file.read()
    except OSError:
        return {}
    block = re.search(r"^```ya?ml evidence-adapter\s*\n(.*?)^```", text, re.MULTILINE | re.DOTALL)
    if not block:
        return {}
    pairs = re.findall(r"^([A-Za-z_]+):\s*(.+?)\s*$", block.group(1), re.MULTILINE)
    return dict(pairs)


def main():
    try:
        event = json.load(sys.stdin)
    except ValueError:
        event = {}

    repo = event.get("cwd") or os.environ.get("CLAUDE_PROJECT_DIR") or "."
    match = re.fullmatch(r"issue-(\d+)", git(repo, "rev-parse", "--abbrev-ref", "HEAD"))
    if not match:
        return 0

    folder = f".verification/issue-{match.group(1)}/"
    # No report yet: the agent hasn't reached the evidence stage, so let it stop (to ask, for example).
    if not os.path.isfile(os.path.join(repo, folder, "report.md")):
        return 0

    # Read the last commit, not the index: a staged but uncommitted file doesn't count.
    committed = set(git(repo, "ls-tree", "-r", "--name-only", "HEAD", "--", folder).splitlines())
    missing = [folder + name for name in REQUIRED_FILES if folder + name not in committed]
    runtime = read_adapter(repo).get("runtime_evidence", DEFAULT_RUNTIME_EVIDENCE).strip("/") + "/"
    if not any(path.startswith(folder + runtime) for path in committed):
        missing.append(folder + runtime + " (at least one file of runtime evidence)")

    if not missing:
        return 0

    message = "Required evidence is missing or not committed:\n"
    message += "\n".join(f"- {path}" for path in missing)
    message += "\nCreate and commit it before finishing."
    print(message, file=sys.stderr)
    return 0 if event.get("stop_hook_active") else 2


if __name__ == "__main__":
    sys.exit(main())
