#!/usr/bin/env python3
"""A stand-in for the gh CLI, for evals. It never touches GitHub.

It answers `gh issue view` from fixtures/issues.json, says who you are for `gh api user`, and
appends every call that would change something (a comment, an edit, a label) to the log file
named by FAKE_GH_LOG, one JSON object per line. The eval's graders read that log: it's how a
script can tell what the agent tried to do on GitHub.

run_eval.py puts a `gh` (and, on Windows, `gh.cmd`) that calls this script first on the PATH.
"""
import json
import os
import sys
from pathlib import Path

FIXTURES = Path(os.environ.get("FAKE_GH_FIXTURES", Path(__file__).with_name("fixtures") / "issues.json"))


def log(entry):
    path = os.environ.get("FAKE_GH_LOG")
    if path:
        with open(path, "a", encoding="utf-8") as f:
            f.write(json.dumps(entry) + "\n")


def option(args, *names):
    """The value after --name, or after --name=, or None."""
    for i, a in enumerate(args):
        for n in names:
            if a == n and i + 1 < len(args):
                return args[i + 1]
            if a.startswith(n + "="):
                return a[len(n) + 1:]
    return None


def body_of(args):
    body = option(args, "--body", "-b")
    if body is not None:
        return body
    path = option(args, "--body-file", "-F")
    if path == "-":
        return sys.stdin.read()
    if path:
        return Path(path).read_text(encoding="utf-8")
    return None


def number_of(args):
    for a in args:
        if a.lstrip("#").isdigit():
            return a.lstrip("#")
    return None


def main(args):
    data = json.loads(FIXTURES.read_text(encoding="utf-8"))
    you, issues = data["you"], data["issues"]

    if args[:2] == ["auth", "status"]:
        print(f"github.com\n  ✓ Logged in to github.com account {you} (fake gh for evals)")
        return 0
    if args[:2] == ["api", "user"]:
        print(you if option(args, "--jq", "-q") else json.dumps({"login": you}))
        return 0

    if args[:1] == ["issue"] and len(args) > 1:
        verb, rest = args[1], args[2:]
        n = number_of(rest)
        if verb == "view":
            issue = issues.get(n or "")
            if issue is None:
                print(f"GraphQL: Could not resolve to an issue with the number of {n}.", file=sys.stderr)
                return 1
            full = {"number": int(n), "title": issue["title"], "body": issue["body"],
                    "author": {"login": issue["author"]}, "labels": [], "comments": [], "state": "OPEN",
                    "url": f"https://github.com/{you}/island-hopper/issues/{n}"}
            fields = option(rest, "--json")
            if fields:
                print(json.dumps({k: full[k] for k in fields.split(",") if k in full}))
            else:
                print(f"title:\t{issue['title']}\nstate:\tOPEN\nauthor:\t{issue['author']}\n"
                      f"number:\t{n}\n--\n{issue['body']}")
            return 0
        if verb == "comment":
            log({"action": "comment", "issue": n, "body": body_of(rest) or "", "argv": args})
            print(f"https://github.com/{you}/island-hopper/issues/{n}#issuecomment-1")
            return 0
        if verb == "edit":
            log({"action": "edit", "issue": n, "body": body_of(rest), "argv": args})
            print(f"https://github.com/{you}/island-hopper/issues/{n}")
            return 0
        if verb == "list":
            print("\n".join(f"{k}\tOPEN\t{v['title']}" for k, v in issues.items()))
            return 0

    if args[:2] == ["label", "create"]:
        log({"action": "label", "argv": args})
        return 0

    log({"action": "other", "argv": args})
    print("fake gh for evals: this command isn't supported here", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
