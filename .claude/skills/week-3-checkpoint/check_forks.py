#!/usr/bin/env python3
"""Check every participant's forks against week 3's checkpoint.

Reads the forks through the GitHub API (the gh CLI must be signed in), so
nothing is cloned and no participant code runs. It checks only the facts a
script can decide: the bottle spec `<b>` the draw put in the fork, its grill
comment and the `issue-<b>` delivery, the audit on the copy of their own spec
in their recipient's fork, the `headless-<s>` run with its `run.json` and tests
lock, the pack at 0.3.x, the week 3 sections of NOTES.md, the grill eval table
in the pack's README, and the Reflection's title. The judgement calls are left
to the week-3-checkpoint skill.

    python .claude/skills/week-3-checkpoint/check_forks.py              every fork
    python .claude/skills/week-3-checkpoint/check_forks.py alice bob    only these
    python .claude/skills/week-3-checkpoint/check_forks.py --skip carol

Writes JSON to stdout: one entry per participant, each check with a status
of "pass", "fail" or "warn" and a detail line saying what was seen. Read only:
it posts nothing.
"""
import argparse
import importlib.util
import json
import re
import sys
from pathlib import Path


def _load(name, folder):
    path = Path(__file__).resolve().parents[1] / folder / "check_forks.py"
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


# Week 1's script holds the GitHub access and the NOTES.md parsing; week 2's the spec,
# branch, report and ledger checks. Reuse them.
w2 = _load("week_2_checks", "week-2-checkpoint")
w1 = w2.w1

check = w1.check
UPSTREAM_OWNER, ISLAND, MARKET = w1.UPSTREAM_OWNER, w1.ISLAND, w1.MARKET
TEMPLATE = w1.TEMPLATE
WEEK_3_SECTIONS = ["3A", "3B", "3C", "3D"]
# Written by .claude/skills/bottle-draw/draw.py at the top of every copy.
MARKER = re.compile(r"<!-- bottle-draw: from ([\w.-]+)/island-hopper#(\d+) -->")
RUN_KEYS = ["session_id", "num_turns", "usage"]
LOCK_ROW = re.compile(r"check_tests_unchanged|lock check|locked test\S* (?:are )?unchanged|unchanged since", re.I)
IMPLEMENT_ROW = re.compile(r"implement|\bcode\b|feat", re.I)
RED_ROW = re.compile(r"\bred\b|\bfail", re.I)
TRIALS = re.compile(r"(\d+)\s*/\s*(\d+)")


def tag(prefix, checks):
    """Name a copy of week 2's checks after the branch they ran on, so they don't read as week 2's."""
    return [dict(c, check=f"{prefix}: {c['check']}") for c in checks]


def is_test(path):
    return (path.startswith("tests/") or ".test." in path or ".spec." in path) and not path.startswith(".verification/")


def is_code(path):
    return not is_test(path) and not path.startswith(".verification/")


# ---------------------------------------------------------------- the bottle draw


def bottle_index(issues_by_owner):
    """Every bottle copy in every fork. issues_by_owner: {owner: [{number, body}]}.

    Returns [{"author", "spec", "recipient", "issue"}]: the author's spec #spec, copied to
    recipient/island-hopper#issue.
    """
    found = []
    for recipient, issues in issues_by_owner.items():
        for i in issues:
            m = MARKER.search(i.get("body") or "")
            if m:
                found.append({"author": m.group(1), "spec": int(m.group(2)), "recipient": recipient, "issue": i["number"]})
    return found


def bottle_for(index, owner):
    """The bottle copy in this person's fork (the newest, if the draw ran twice), or None."""
    mine = [b for b in index if b["recipient"].lower() == owner.lower()]
    return max(mine, key=lambda b: b["issue"]) if mine else None


def copy_of(index, owner, s):
    """Where this person's own spec was copied to, or None."""
    theirs = [b for b in index if b["author"].lower() == owner.lower() and (s is None or b["spec"] == s)]
    return max(theirs, key=lambda b: b["issue"]) if theirs else None


def grill_checks(bottle, owner, comments, edited):
    """bottle: from bottle_for. comments: [{author, body}] on issue <b>, oldest first."""
    if bottle is None:
        return [check("bottle spec", "fail", "no issue with the bottle-draw marker in the island-hopper fork: "
                      "was this person in the draw?")]
    author, b = bottle["author"], bottle["issue"]
    out = [check("bottle spec", "pass", f"#{b}, a copy of {author}/island-hopper#{bottle['spec']}")]
    mine = [c for c in comments if c["author"].lower() == owner.lower()]
    asks = [c for c in mine if re.search(rf"@{re.escape(author)}\b", c["body"], re.I)]
    if author.lower() == owner.lower():
        out.append(check("grill asks the author", "warn", "the bottle is their own spec: the draw went wrong"))
    else:
        out.append(check("grill asks the author", "pass" if asks else "fail",
                         f"{len(asks)} comment(s) by {owner} mentioning @{author}" if asks else
                         f"no comment by {owner} on #{b} mentioning @{author}"))
    answers = [c for c in comments if c["author"].lower() == author.lower()]
    out.append(check("author answered", "pass" if answers else "warn",
                     f"{len(answers)} comment(s) by {author}" if answers else
                     f"no comment by {author} on #{b}: the report should mark assumption-bound rows"))
    out.append(check("bottle spec not edited", "warn" if edited else "pass",
                     "the copy's body has been edited: the grill should never edit someone else's spec" if edited
                     else "the copy's body is as the draw posted it"))
    linked = any(re.search(rf"\bissue-{b}\b", c["body"]) for c in mine)
    out.append(check("branch linked on the issue", "pass" if linked else "warn",
                     f"a comment links issue-{b}" if linked else f"no comment by {owner} names the issue-{b} branch"))
    return out


def answered_or_assumed(checks, report):
    """Week 3 accepts either: who answered and where, or `assumption-bound` rows."""
    if report and re.search(r"assumption-bound", report, re.I):
        return [dict(c, status="pass", detail="report.md has assumption-bound rows")
                if c["check"] == "who answered" and c["status"] != "pass" else c for c in checks]
    return checks


def criteria_count(body):
    """How many acceptance criteria a spec has, counted the way week 2's spec check counts them."""
    lines = w2.section(body or "", "Acceptance criteria")
    numbered = [l for l in lines if re.match(r"^\s*\d+[.)]\s", l)]
    return len(numbered or [l for l in lines if re.match(r"^[-*+]\s", l)])


def audit_checks(copy, owner, comments, criteria):
    """copy: from copy_of. comments: [{author, body}] on the copy. criteria: how many the spec has."""
    if copy is None:
        return [check("audit", "fail", "no bottle copy of their spec in anyone's fork, so no audit to find")]
    where = f"{copy['recipient']}/island-hopper#{copy['issue']}"
    mine = [c for c in comments if c["author"].lower() == owner.lower()]
    if not mine:
        return [check("audit", "fail", f"no comment by {owner} on {where}")]
    # The audit is the longest comment of theirs: the others are answers to the grill.
    body = max(mine, key=lambda c: len(c["body"]))["body"]
    out = [check("audit", "pass", f"{len(mine)} comment(s) by {owner} on {where}")]
    rows = [l for l in body.splitlines()
            if re.match(r"^\s*(?:[-*+]|\d+[.)]|\|)\s*\S", l) and not re.fullmatch(r"\s*\|[\s\-|:]*\|?\s*", l)]
    if criteria:
        out.append(check("audit covers each criterion", "pass" if len(rows) >= criteria else "warn",
                         f"{len(rows)} line(s) for {criteria} criteria"))
    broke = re.search(r"\bbr(?:eak|oke|oken)\b", body, re.I)
    out.append(check("audit tries a break", "pass" if broke else "warn",
                     "mentions the break" if broke else "doesn't mention the break they tried"))
    return out


# ---------------------------------------------------------------- the headless-<s> branch


def run_json_checks(text, commits, folder):
    """text: run.json as committed, or None. commits: [{sha, files}] oldest first."""
    path = folder + "run.json"
    if text is None:
        return [check("run.json", "fail", f"{path} not found: was the run headless?")]
    try:
        data = json.loads(text)
    except ValueError as err:
        return [check("run.json", "fail", f"{path} isn't JSON: {err}")]
    if isinstance(data, list):  # --output-format stream-json: the result is the last `result` event
        data = next((e for e in reversed(data) if isinstance(e, dict) and e.get("type") == "result"), {})
    if not isinstance(data, dict):
        return [check("run.json", "fail", f"{path} isn't a JSON object")]
    missing = [k for k in RUN_KEYS if k not in data]
    out = [check("run.json", "fail" if missing else "pass",
                 f"no {', '.join(missing)}" if missing else
                 f"{data['num_turns']} turns, session {str(data['session_id'])[:8]}"
                 + (f", ${data['total_cost_usd']:.2f}" if isinstance(data.get("total_cost_usd"), (int, float)) else ""))]
    if data.get("is_error") or data.get("subtype") not in (None, "success"):
        out.append(check("run.json result", "warn", f"subtype {data.get('subtype')}, is_error {data.get('is_error')}: "
                         "the run hit a limit or failed"))
    touched = [i for i, c in enumerate(commits) if path in c["files"]]
    if touched and touched[-1] != len(commits) - 1:
        out.append(check("run.json committed last", "warn", "commits came after run.json's: "
                         "the script commits it after the pack's own commits"))
    return out


def lock_checks(sha, commits, folder):
    """sha: the content of tests-commit, or None. commits: [{sha, files}] oldest first."""
    if sha is None:
        return [check("tests-commit", "fail", f"{folder}tests-commit not found: the tests weren't locked")]
    sha = sha.strip()
    at = next((i for i, c in enumerate(commits) if len(sha) >= 7 and c["sha"].startswith(sha)), None)
    if at is None:
        return [check("tests-commit", "fail", f"{sha[:12]} isn't a commit on the branch")]
    files = commits[at]["files"]
    tests = [f for f in files if is_test(f)]
    code = [f for f in files if is_code(f)]
    other = [f for f in files if f.startswith(".verification/")]
    out = [check("tests-commit", "pass", f"{sha[:8]} is commit {at + 1} of {len(commits)}")]
    if code or not tests:
        out.append(check("tests committed alone", "fail",
                         f"the tests commit changes code: {', '.join(code[:5])}" if code else
                         "the tests commit changes no test files"))
    elif other:
        out.append(check("tests committed alone", "warn", f"{len(tests)} test file(s), and also: {', '.join(other[:5])}"))
    else:
        out.append(check("tests committed alone", "pass", f"{len(tests)} test file(s), nothing else"))
    first_code = next((i for i, c in enumerate(commits) if any(is_code(f) for f in c["files"])), None)
    if first_code is None:
        out.append(check("tests before code", "fail", "no code commit on the branch"))
    elif first_code < at:
        out.append(check("tests before code", "fail", f"code was committed in commit {first_code + 1}, before the tests"))
    elif first_code == at:
        pass  # already a fail above: the tests commit holds code
    else:
        out.append(check("tests before code", "pass", f"the first code commit is {first_code + 1}"))
    return out


def lock_ledger_checks(ledger):
    """The ledger shows red before the lock, and the lock check after the code."""
    if ledger is None:
        return []
    rows = [" | ".join(r) for t in w2.tables(ledger) for r in t[1:]]
    lock = [i for i, r in enumerate(rows) if LOCK_ROW.search(r)]
    out = []
    if not lock:
        out.append(check("lock check in the ledger", "fail", "no ledger row for check_tests_unchanged.py"))
    else:
        after = any(IMPLEMENT_ROW.search(r) for r in rows[:lock[-1]])
        out.append(check("lock check in the ledger", "pass" if after else "warn",
                         rows[lock[-1]][:160] if after else "a lock check row, but no implementation row before it"))
        ok = re.search(r"pass|unchanged|\bok\b|exit 0", rows[lock[-1]], re.I) and not re.search(r"\bchanged since|fail", rows[lock[-1]], re.I)
        if not ok:
            out.append(check("lock check passed", "warn", "the last lock check row doesn't say it passed"))
    red = any(RED_ROW.search(r) for r in rows[:lock[0]]) if lock else any(RED_ROW.search(r) for r in rows)
    out.append(check("red before the lock", "pass" if red else "warn",
                     "a row says verify failed with the new tests" if red else
                     "no row says verify failed with the test designer's tests"))
    return out


def headless_checks(s, compare, tree):
    """compare: {ahead_by, files, commits: [{sha, files}]} for headless-<s>, or None."""
    branch = f"headless-{s}"
    if compare is None:
        return [check(f"{branch} pushed", "fail", f"no `{branch}` branch in the island-hopper fork")]
    out = [check(f"{branch} pushed", "pass", f"{compare['ahead_by']} commit(s) ahead of the fork's main")]
    if compare["ahead_by"] == 0:
        out.append(check(f"{branch} has the run", "fail", "the branch has no commits of its own"))
        return out
    folder = f".verification/issue-{s}/"
    for name in ("report.md", "ledger.md", "verify.log"):
        there = folder + name in tree
        out.append(check(f"{branch}: {name}", "pass" if there else "fail",
                         f"{folder}{name} " + ("committed" if there else "not found")))
    exported = [p for p in tree if p.startswith(".verification/") and re.search(r"session|transcript|\.jsonl$", p, re.I)]
    if exported:
        out.append(check(f"{branch}: no agent session", "warn",
                         "looks like a session export, which can hold secrets: " + ", ".join(exported)))
    out.append(dict(w2.commit_order([c["files"] for c in compare["commits"]], folder), check=f"{branch}: evidence after code"))
    return out


# ---------------------------------------------------------------- the pack, NOTES.md and README


def includes_of(apm_yml):
    """The paths under `includes:` in apm.yml."""
    paths, inside = [], False
    for line in (apm_yml or "").splitlines():
        if re.match(r"^includes:\s*$", line):
            inside = True
        elif inside:
            m = re.match(r"^\s+-\s*['\"]?([^'\"#\s]+)", line)
            if m:
                paths.append(m.group(1))
            elif line.strip() and not line.lstrip().startswith("#"):
                inside = False
    return paths


def included(path, includes):
    return any(path == i.rstrip("/") or path.startswith(i.rstrip("/") + "/") for i in includes)


def frontmatter(text):
    m = re.match(r"^---\s*\n(.*?)\n---", text or "", re.S)
    return m.group(1) if m else ""


AGENT_TOOLS = {"Read", "Glob", "Grep", "Write"}


def pack_checks(name, apm_yml, files, texts):
    """files: every path in the pack's folder, relative to it. texts: {path: text} for the files read."""
    if name is None:
        return [check("pack on main", "fail", "no pack folder other than the basic pack on apm-marketplace main")]
    out = [check("pack on main", "pass", f"packages/{name}")]
    ver = re.search(r"^version:\s*['\"]?([\w.\-]+)", apm_yml or "", re.M)
    v = ver.group(1) if ver else "missing"
    out.append(check("version 0.3.x", "pass" if v.startswith("0.3.") else "fail", f"version: {v}"))
    inc = includes_of(apm_yml)

    def found(label, paths, why):
        if not paths:
            out.append(check(label, "fail", why))
            return None
        listed = [p for p in paths if included(p, inc)]
        out.append(check(label, "pass" if listed else "fail",
                         f"{paths[0]}" + (", in includes:" if listed else ", but not in includes:")))
        return paths[0]

    agent = found("test-designer agent", sorted(f for f in files if f.startswith(".apm/agents/") and "test-design" in f),
                  "no .apm/agents/test-designer.agent.md")
    if agent:
        head = frontmatter(texts.get(agent))
        model = re.search(r"^model:\s*['\"]?(\S+?)['\"]?\s*$", head, re.M)
        tools = set(re.findall(r"\b[A-Z]\w+\b", (re.search(r"^tools:(.*(?:\n\s+-.*)*)", head, re.M) or [None, ""])[1]))
        extra = sorted(tools - AGENT_TOOLS)
        problems = [p for p in [not model and "no model:", model and model.group(1) != "sonnet" and f"model: {model.group(1)}",
                                not tools and "no tools: list", extra and f"also may use {', '.join(extra)}"] if p]
        out.append(check("test designer's model and tools", "warn" if problems else "pass",
                         "; ".join(problems) if problems else "sonnet; Read, Glob, Grep, Write"))
        body = (texts.get(agent) or "").lower()
        if "src/" not in body:
            out.append(check("test designer kept out of src/", "warn", "the agent file doesn't mention src/"))

    script = found("lock check script", sorted(f for f in files if f.endswith("check_tests_unchanged.py")),
                   "no check_tests_unchanged.py in the pack")
    hooks = [f for f in files if f.startswith(".apm/hooks/")]
    hook = found("lock hook", sorted(hooks), "nothing in .apm/hooks/")
    if hook:
        text = "\n".join(texts.get(h) or "" for h in hooks)
        missing = [k for k in ("PreToolUse", "check_tests_unchanged", "--hook") if k not in text]
        if not re.search(r"Edit|Write", text):
            missing.append("Edit|Write")
        out.append(check("hook runs the lock", "warn" if missing else "pass",
                         f"doesn't mention: {', '.join(missing)}" if missing else "PreToolUse on Edit|Write, --hook"))
    headless = found("headless script", sorted(f for f in files if "headless" in f.lower() and not f.endswith(".md")),
                     "no scripts/run-headless.py, .sh or .ps1")
    if headless:
        text = texts.get(headless) or ""
        missing = [k for k in ("claude", "-p", "--output-format", "run.json", "--allowedTools") if k not in text]
        out.append(check("headless script runs claude -p", "warn" if missing else "pass",
                         f"doesn't mention: {', '.join(missing)}" if missing else "claude -p, json output, run.json, --allowedTools"))
        limits = [k for k in ("--max-turns", "--max-budget-usd") if k not in text]
        if limits:
            out.append(check("headless limits", "warn", f"no {', '.join(limits)}"))
        if "dangerously-skip-permissions" in text:
            out.append(check("no skipped permissions", "fail", "the script uses --dangerously-skip-permissions"))
    grill = texts.get(".apm/skills/grill-spec/SKILL.md")
    if grill is None:
        out.append(check("grill-spec SKILL.md", "fail", "no .apm/skills/grill-spec/SKILL.md"))
    else:
        missing = [k for k, v in {"Spec author": r"spec author", "gh api user": r"gh api user"}.items()
                   if not re.search(v, grill, re.I)]
        out.append(check("grill-spec knows whose spec", "warn" if missing else "pass",
                         f"doesn't mention: {', '.join(missing)}" if missing else "reads Spec author: and gh api user"))
    return out


def notes_checks(notes, template):
    if notes is None:
        return [check("NOTES.md", "fail", "no NOTES.md in the pack's folder")]
    out = []
    mine, blank = w1.section_bodies(notes), w1.section_bodies(template)
    for key in WEEK_3_SECTIONS:
        if key not in mine:
            out.append(check(f"NOTES {key}", "fail", f"section {key} is missing: copy it from the basic pack"))
            continue
        template_lines = {line.strip() for line in blank.get(key, [])}
        written = [line for line in mine[key] if not w1._is_filler(line, template_lines)]
        out.append(check(f"NOTES {key}", "pass" if written else "fail",
                         f"{len(written)} line(s) written" if written else "still the blank template"))
    if "3A" in mine:
        link = any("issues/" in line or re.search(r"#\d+", line) for line in mine["3A"])
        out.append(check("NOTES 3A bottle link", "pass" if link else "fail",
                         "links the spec on their board" if link else "no link to the spec on their board"))
    if "3C" in mine:
        rows = [r for t in w2.tables("\n".join(mine["3C"])) for r in t[1:]
                if "headless" in r[0].lower() and sum(1 for c in r[1:] if re.search(r"\d", c)) >= 2]
        out.append(check("NOTES 3C numbers", "pass" if len(rows) >= 2 else "fail",
                         f"{len(rows)} headless run(s) with numbers" + ("" if len(rows) >= 2 else ": block C asks for two")))
    rows = [r for r in w1.changelog_rows(mine.get("D", [])) if w2._clean(r[0]).lstrip("v").startswith("0.3")]
    out.append(check("0.3.x change-log rows", "pass" if rows else "fail",
                     f"{len(rows)} row(s): {', '.join(w2._clean(r[0]) for r in rows)}" if rows else "no rows from 0.3.0"))
    return out


def eval_table(readme):
    """The grill eval's results table: {"variants": [...], "tasks": {task: [(passed, trials), ...]}}, or None."""
    for rows in w2.tables(readme or ""):
        head = [w2._clean(c).lower() for c in rows[0]]
        if not head or head[0] != "task" or len(head) < 3:
            continue
        tasks = {}
        for r in rows[1:]:
            cells = [TRIALS.search(c) for c in r[1:]]
            if r and all(cells) and len(cells) == len(head) - 1:
                tasks[w2._clean(r[0])] = [(int(m.group(1)), int(m.group(2))) for m in cells]
        if tasks:
            return {"variants": [w2._clean(c) for c in rows[0][1:]], "tasks": tasks}
    return None


EXAMPLE_TASKS = {"someone-elses-spec", "your-own-spec", "not-a-grill"}


def eval_checks(readme):
    if readme is None:
        return [check("grill eval table", "fail", "no README.md in the pack's folder")]
    table = eval_table(readme)
    if table is None:
        return [check("grill eval table", "fail", "no table with a Task column and pass counts like `3/3`")]
    variants, tasks = table["variants"], table["tasks"]
    out = [check("grill eval table", "pass" if len(variants) >= 2 else "fail",
                 f"variants: {', '.join(variants)}; {len(tasks)} task(s)")]
    short = sorted(t for t, cells in tasks.items() if any(n < 3 for _, n in cells))
    out.append(check("three trials each", "fail" if short else "pass",
                     f"fewer than 3 trials: {', '.join(short)}" if short else "every cell has 3 or more trials"))
    own = sorted(set(tasks) - EXAMPLE_TASKS)
    out.append(check("own eval task", "pass" if own else "fail",
                     f"also: {', '.join(own)}" if own else "only the example's tasks: block D asks for one of their own"))
    missing = [k for k, p in {"the date": r"\b\d{4}-\d{2}-\d{2}\b", "the model": r"\b(?:sonnet|opus|haiku|claude-)\w*"}.items()
               if not re.search(p, readme, re.I)]
    if missing:
        out.append(check("eval date and model", "warn", f"the README doesn't give {' or '.join(missing)}"))
    return out


def reflection_check(titles, pack, owner, s):
    """titles: every issue title the participant opened in upstream apm-marketplace."""
    reflections = [t for t in titles if t.startswith("Reflection")]
    for t in reflections:
        m = w2.REFLECTION.match(t)
        if (m and m.group(1) == pack and m.group(2).startswith("0.3.")
                and m.group(3).lower() == owner.lower() and str(s) == m.group(4)):
            return check("Reflection", "pass", t)
    if reflections:
        return check("Reflection", "fail", "none at 0.3.x for the headless run; found: " + " | ".join(reflections))
    return check("Reflection", "fail", f"no Reflection issue in {UPSTREAM_OWNER}/{MARKET}")


# ---------------------------------------------------------------- gathering


def all_issues(gh, owner):
    try:
        raw = gh.paged(f"repos/{owner}/{ISLAND}/issues?state=all")
    except RuntimeError:
        return None
    return [{"number": i["number"], "title": i["title"], "body": i.get("body") or "",
             "labels": [l["name"] for l in i["labels"]], "comments": i["comments"],
             "creator": i["user"]["login"]} for i in raw if "pull_request" not in i]


def comments_of(gh, owner, n):
    return [{"author": c["user"]["login"], "body": c.get("body") or ""}
            for c in gh.paged(f"repos/{owner}/{ISLAND}/issues/{n}/comments")]


def commits_of(gh, owner, head):
    data = gh.get(f"repos/{owner}/{ISLAND}/compare/main...{head}")
    if data is None:
        return None
    commits = [{"sha": c["sha"], "files": [f["filename"] for f in
                                           (gh.get(f"repos/{owner}/{ISLAND}/commits/{c['sha']}") or {}).get("files", [])]}
               for c in data.get("commits", [])]
    return {"ahead_by": data.get("ahead_by", 0), "files": [f["filename"] for f in data.get("files", [])],
            "commits": commits}


def check_participant(gh, owner, template, upstream, index, issues_by_owner):
    result = {"participant": owner, "checks": []}
    add = result["checks"].extend
    s = None

    if not gh.get(f"repos/{owner}/{ISLAND}"):
        add([check("island-hopper fork", "fail", "no island-hopper fork")])
    else:
        issues = issues_by_owner.get(owner)
        if issues is None:
            issues = []
            add([check("issues on", "fail", "couldn't list the fork's issues: are Issues turned on?")])
        own = [i for i in issues if i["creator"].lower() == owner.lower() and not MARKER.search(i["body"])]
        specs = w2.pick_spec(own)
        spec = specs[0] if specs else None
        s = result["spec"] = spec["number"] if spec else None
        branches = {b["name"] for b in gh.paged(f"repos/{owner}/{ISLAND}/branches")}
        if s is None:
            runs = sorted(int(b[9:]) for b in branches if re.fullmatch(r"headless-\d+", b))
            if len(runs) == 1:
                s = result["spec"] = runs[0]
                add([check("spec number", "warn", f"no spec issue found; checking the branch headless-{s}")])
            else:
                add([check("spec issue", "fail", "no `Spec:` issue of their own in the island-hopper fork")])

        # A. The bottle: the grill's question, the delivery, and the audit of their own spec.
        bottle = bottle_for(index, owner)
        b = result["bottle"] = bottle and bottle["issue"]
        if bottle:
            result["bottle_author"] = bottle["author"]
            edited = gh.graphql(w2.EDITED, {"owner": owner}, {"n": b})["repository"]["issue"]["lastEditedAt"]
            add(grill_checks(bottle, owner, comments_of(gh, owner, b), bool(edited)))
            branch = f"issue-{b}"
            if branch in branches:
                comp = w2.compare_own(gh, owner, "main", branch, with_commit_files=True)
                paths = w1.tree(gh, owner, ISLAND, branch)
            else:
                comp, paths = None, []
            add(w2.branch_checks(b, comp, paths))
            if comp:
                folder = f".verification/issue-{b}/"
                report = gh.text(owner, ISLAND, folder + "report.md", branch)
                add(tag(branch, answered_or_assumed(w2.report_checks(report, b, paths), report)))
                add(tag(branch, w2.ledger_checks(gh.text(owner, ISLAND, folder + "ledger.md", branch))))
        else:
            add(grill_checks(None, owner, [], False))

        copy = copy_of(index, owner, s)
        result["recipient"] = copy and copy["recipient"]
        comments = comments_of(gh, copy["recipient"], copy["issue"]) if copy else []
        add(audit_checks(copy, owner, comments, criteria_count(spec["body"] if spec else "")))

        # B and C. The headless run, with the tests lock.
        if s is not None:
            branch = f"headless-{s}"
            comp = commits_of(gh, owner, branch) if branch in branches else None
            paths = w1.tree(gh, owner, ISLAND, branch) if comp else []
            add(headless_checks(s, comp, paths))
            if comp and comp["ahead_by"]:
                folder = f".verification/issue-{s}/"
                add(run_json_checks(gh.text(owner, ISLAND, folder + "run.json", branch), comp["commits"], folder))
                add(lock_checks(gh.text(owner, ISLAND, folder + "tests-commit", branch), comp["commits"], folder))
                add(lock_ledger_checks(gh.text(owner, ISLAND, folder + "ledger.md", branch)))

    # The pack, NOTES.md and the eval table, on apm-marketplace main.
    listing = gh.get(f"repos/{owner}/{MARKET}/contents/packages?ref=main")
    if listing is None:
        add([check("apm-marketplace fork", "fail", "no apm-marketplace fork, or no packages/ on main")])
        return result
    own_packs = sorted(e["name"] for e in listing if e["type"] == "dir" and e["name"] not in upstream["packages"])
    own_packs.sort(key=lambda n: n.lower() != f"{owner.lower()}-delivery-pack")
    pack = result["pack"] = own_packs[0] if own_packs else None
    if pack:
        base = f"packages/{pack}/"
        files = [p[len(base):] for p in w1.tree(gh, owner, MARKET, "main") if p.startswith(base)]
        wanted = [f for f in files if f.startswith((".apm/agents/", ".apm/hooks/"))
                  or "headless" in f.lower() or f == ".apm/skills/grill-spec/SKILL.md"]
        texts = {f: gh.text(owner, MARKET, base + f, "main") for f in wanted}
        add(pack_checks(pack, gh.text(owner, MARKET, base + "apm.yml", "main"), files, texts))
        add(notes_checks(gh.text(owner, MARKET, base + "NOTES.md", "main"), template))
        add(eval_checks(gh.text(owner, MARKET, base + "README.md", "main")))
    else:
        add(pack_checks(None, None, [], {}))

    titles = [i["title"] for i in gh.paged(f"repos/{UPSTREAM_OWNER}/{MARKET}/issues?state=all&creator={owner}")
              if "pull_request" not in i]
    add([reflection_check(titles, pack, owner, s)])
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("participants", nargs="*", help="GitHub users to check (default: every fork)")
    parser.add_argument("--skip", nargs="*", default=[], help="GitHub users to leave out")
    args = parser.parse_args(argv)

    gh = w2.GitHub()
    island_forks = sorted({f["owner"]["login"] for f in gh.paged(f"repos/{UPSTREAM_OWNER}/{ISLAND}/forks")}, key=str.lower)
    if args.participants:
        people = args.participants
    else:
        market_forks = {f["owner"]["login"] for f in gh.paged(f"repos/{UPSTREAM_OWNER}/{MARKET}/forks")}
        people = sorted(set(island_forks) | market_forks, key=str.lower)
    skip = {s.lower() for s in args.skip} | {UPSTREAM_OWNER.lower()}
    people = [p for p in people if p.lower() not in skip]

    # Every fork's issues, read once: a person's audit is in their recipient's fork, whoever that is.
    issues_by_owner = {}
    for owner in sorted(set(island_forks) | set(people), key=str.lower):
        print(f"reading issues of {owner}", file=sys.stderr)
        issues_by_owner[owner] = all_issues(gh, owner)
    index = bottle_index({o: i for o, i in issues_by_owner.items() if i})

    upstream = {"packages": {e["name"] for e in gh.get(f"repos/{UPSTREAM_OWNER}/{MARKET}/contents/packages?ref=main")}}
    template = TEMPLATE.read_text(encoding="utf-8")
    results = []
    for person in people:
        print(f"checking {person}", file=sys.stderr)
        try:
            results.append(check_participant(gh, person, template, upstream, index, issues_by_owner))
        except RuntimeError as err:
            results.append({"participant": person, "error": str(err), "checks": []})
    json.dump(results, sys.stdout, indent=2)
    print()


if __name__ == "__main__":
    main()
