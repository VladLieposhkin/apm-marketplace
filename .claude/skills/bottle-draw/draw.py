#!/usr/bin/env python3
"""Week 3's message in a bottle: draw who delivers whose spec, and post the copies.

Reads the forks through the GitHub API (the gh CLI must be signed in). It picks
everyone who finished week 2 (a `Spec:` issue labelled `grilled` and a pushed
`issue-<s>` branch), shuffles them with a seed it prints, and chains them: each
person's spec goes to the next person, and the last person's to the first, so
nobody delivers the spec of the person delivering theirs.

The copy is the spec's body and title only: no comments and no `grilled` label,
because the recipient grills it themselves. A line at the top names the author,
so the recipient's /grill-spec can ask them on the issue.

    python .claude/skills/bottle-draw/draw.py                   dry run: who is in, and the draw
    python .claude/skills/bottle-draw/draw.py --seed reef-2026  the same draw every time
    python .claude/skills/bottle-draw/draw.py --seed reef-2026 --apply   post the copies

Without --apply nothing is posted. With it, a copy already in a fork (found by
its marker) is not posted again, so a second --apply with the same seed is safe.
Writes JSON to stdout.
"""
import argparse
import importlib.util
import json
import random
import re
import secrets
import subprocess
import sys
from pathlib import Path

# Week 2's script holds the GitHub access and the spec-picking rule; reuse them.
_WEEK_2 = Path(__file__).resolve().parents[1] / "week-2-checkpoint" / "check_forks.py"
_spec = importlib.util.spec_from_file_location("week_2_checks", _WEEK_2)
w2 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(w2)

UPSTREAM_OWNER, ISLAND = w2.UPSTREAM_OWNER, w2.ISLAND
MARKER = re.compile(r"<!-- bottle-draw: from ([\w.-]+)/island-hopper#(\d+) -->")


# ---------------------------------------------------------------- pure parts


def eligibility(owner, issues, branches):
    """Has this person finished week 2? issues: [{number, title, labels, body}]; branches: names.

    Returns {"participant", "spec", "title", "body"} when they're in, or {"participant", "reason"}.
    """
    specs = [i for i in w2.pick_spec(issues) if "grilled" in i["labels"]]
    if not specs:
        return {"participant": owner, "reason": "no `Spec:` issue labelled `grilled`"}
    spec = specs[0]
    if f"issue-{spec['number']}" not in branches:
        return {"participant": owner, "reason": f"no `issue-{spec['number']}` branch pushed for #{spec['number']}"}
    return {"participant": owner, "spec": spec["number"], "title": spec["title"], "body": spec["body"]}


def draw(people, seed):
    """One chain through everyone: [(sender, recipient), ...]. The same seed gives the same chain."""
    if len(people) < 2:
        raise ValueError("the draw needs at least two people who finished week 2")
    order = sorted(people, key=str.lower)
    random.Random(seed).shuffle(order)
    return [(order[i], order[(i + 1) % len(order)]) for i in range(len(order))]


def bottle_body(author, number, body):
    """The copy a recipient gets: an author line, a marker for re-runs, then the spec as written."""
    head = (
        f"> **Spec author: @{author}** · copied from {author}/island-hopper#{number} by the bottle draw.\n"
        f"> You deliver it; @{author} is its product owner this week. Ask your questions on this issue,"
        f" mentioning @{author}. Don't edit the spec.\n\n"
        f"<!-- bottle-draw: from {author}/island-hopper#{number} -->\n\n"
    )
    return head + body.strip() + "\n"


def already_posted(recipient_issues, author, number):
    """The number of the recipient's issue that already holds this copy, or None."""
    for issue in recipient_issues:
        m = MARKER.search(issue.get("body") or "")
        if m and m.group(1).lower() == author.lower() and int(m.group(2)) == number:
            return issue["number"]
    return None


# ---------------------------------------------------------------- GitHub


def issues_of(gh, owner):
    raw = [i for i in gh.paged(f"repos/{owner}/{ISLAND}/issues?state=all") if "pull_request" not in i]
    return [{"number": i["number"], "title": i["title"], "body": i.get("body") or "",
             "labels": [l["name"] for l in i["labels"]], "creator": i["user"]["login"]} for i in raw]


def post(recipient, title, body):
    result = subprocess.run(
        ["gh", "issue", "create", "--repo", f"{recipient}/{ISLAND}", "--title", title, "--body-file", "-"],
        input=body, capture_output=True, text=True, encoding="utf-8",
    )
    if result.returncode != 0:
        raise RuntimeError(f"gh issue create in {recipient}/{ISLAND}: {result.stderr.strip()}")
    return result.stdout.strip()


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("participants", nargs="*", help="GitHub users to include (default: every fork)")
    parser.add_argument("--skip", nargs="*", default=[], help="GitHub users to leave out")
    parser.add_argument("--seed", help="seed for the shuffle (default: a new random one, printed)")
    parser.add_argument("--apply", action="store_true", help="post the copies (default: dry run)")
    args = parser.parse_args(argv)

    gh = w2.GitHub()
    if args.participants:
        people = args.participants
    else:
        forks = gh.paged(f"repos/{UPSTREAM_OWNER}/{ISLAND}/forks")
        people = sorted({f["owner"]["login"] for f in forks}, key=str.lower)
    skip = {s.lower() for s in args.skip} | {UPSTREAM_OWNER.lower()}
    people = [p for p in people if p.lower() not in skip]

    entries, issues = {}, {}
    out = {"seed": args.seed or secrets.token_hex(4), "applied": args.apply, "left_out": [], "chain": []}
    for person in people:
        print(f"reading {person}", file=sys.stderr)
        repo = gh.get(f"repos/{person}/{ISLAND}")
        if not repo:
            out["left_out"].append({"participant": person, "reason": "no island-hopper fork"})
            continue
        if not repo.get("has_issues"):
            out["left_out"].append({"participant": person, "reason": "Issues are turned off in their fork"})
            continue
        issues[person] = issues_of(gh, person)
        own = [i for i in issues[person] if i["creator"].lower() == person.lower()]
        branches = {b["name"] for b in gh.paged(f"repos/{person}/{ISLAND}/branches")}
        entry = eligibility(person, own, branches)
        if "reason" in entry:
            out["left_out"].append(entry)
        else:
            entries[person] = entry

    try:
        pairs = draw(list(entries), out["seed"])
    except ValueError as err:
        out["error"] = str(err)
        json.dump(out, sys.stdout, indent=2)
        print()
        return 1

    for sender, recipient in pairs:
        spec = entries[sender]
        link = {"from": sender, "spec": spec["spec"], "title": spec["title"], "to": recipient}
        existing = already_posted(issues[recipient], sender, spec["spec"])
        if existing:
            link["posted"] = f"already there: {recipient}/{ISLAND}#{existing}"
        elif args.apply:
            link["posted"] = post(recipient, spec["title"], bottle_body(sender, spec["spec"], spec["body"]))
        else:
            link["posted"] = None
        out["chain"].append(link)

    json.dump(out, sys.stdout, indent=2)
    print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
