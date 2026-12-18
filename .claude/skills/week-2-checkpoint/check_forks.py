#!/usr/bin/env python3
"""Check every participant's forks against week 2's checkpoint.

Reads the forks through the GitHub API (the gh CLI must be signed in), so
nothing is cloned and no participant code runs. It checks only the facts a
script can decide: the spec issue's shape, the recorder fix on island-hopper's
main, the files and commit order on `issue-<s>`, the pack at 0.2.x, the week 2
sections of NOTES.md and the Reflection's title. The judgement calls are left
to the week-2-checkpoint skill.

    python .claude/skills/week-2-checkpoint/check_forks.py              every fork
    python .claude/skills/week-2-checkpoint/check_forks.py alice bob    only these
    python .claude/skills/week-2-checkpoint/check_forks.py --skip carol

Writes JSON to stdout: one entry per participant, each check with a status
of "pass", "fail" or "warn" and a detail line saying what was seen.
"""
import argparse
import importlib.util
import json
import re
import subprocess
import sys
from pathlib import Path

# Week 1's script holds the GitHub access and the NOTES.md parsing; reuse them.
_WEEK_1 = Path(__file__).resolve().parents[1] / "week-1-checkpoint" / "check_forks.py"
_spec = importlib.util.spec_from_file_location("week_1_checks", _WEEK_1)
w1 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(w1)

check = w1.check
UPSTREAM_OWNER, ISLAND, MARKET = w1.UPSTREAM_OWNER, w1.ISLAND, w1.MARKET
TEMPLATE = w1.TEMPLATE
WEEK_2_SECTIONS = ["2A", "2B", "2C", "2D"]
SPEC_PARTS = ["Why", "User story", "Example", "Functional requirements",
              "Acceptance criteria", "Edge cases", "Out of scope"]
RUN_FILES = ["plan.md", "tasks.md", "report.md", "ledger.md", "verify.log"]
RESULTS = {"met", "not met", "not verified"}
EVIDENCE_TYPES = {"test", "runtime", "static"}
REFLECTION = re.compile(r"^Reflection: (\S+) v(\d+\.\d+\.\d+) on ([\w.-]+)/island-hopper#(\d+)$")
RECORDER = ["playwright.evidence.config.ts", "tests/evidence/fixtures.ts"]


class GitHub(w1.GitHub):
    def graphql(self, query, strings=None, numbers=None):
        args = ["gh", "api", "graphql", "-f", f"query={query}"]
        for key, value in (strings or {}).items():
            args += ["-f", f"{key}={value}"]
        for key, value in (numbers or {}).items():
            args += ["-F", f"{key}={value}"]
        result = subprocess.run(args, capture_output=True, text=True, encoding="utf-8")
        if result.returncode != 0:
            raise RuntimeError(f"gh api graphql: {result.stderr.strip()}")
        return json.loads(result.stdout)["data"]


# ---------------------------------------------------------------- markdown helpers


def _clean(cell):
    return re.sub(r"[*`_]", "", cell).strip()


def tables(markdown):
    """Every Markdown table as a list of rows (lists of cells), header first, separator dropped."""
    found, current = [], []
    for line in markdown.splitlines() + [""]:
        s = line.strip()
        if s.count("|") >= 2:
            if not re.fullmatch(r"\|?[\s\-|:]*\|?", s):
                current.append([c.strip() for c in s.strip("|").split("|")])
            continue
        if current:
            found.append(current)
            current = []
    return found


def headings(markdown):
    return [m.group(1).strip() for m in re.finditer(r"^#{1,6}\s+(.+)$", markdown, re.M)]


def section(markdown, title):
    """The lines under the first heading that contains `title`, up to the next heading."""
    lines, inside = [], False
    for line in markdown.splitlines():
        if re.match(r"^#{1,6}\s", line):
            if inside:
                break
            inside = title.lower() in line.lower()
        elif inside:
            lines.append(line)
    return lines


# ---------------------------------------------------------------- the spec issue


STARTER = "trip postcard"


def is_starter(issue):
    """A copy of week 1's starter issue, which some people titled `Spec: Trip postcard`."""
    return STARTER in issue["title"].lower() or f"# spec: {STARTER}" in (issue.get("body") or "").lower()


def pick_spec(issues):
    """issues: [{number, title, labels, body}]. Skips the starter; prefers a grilled one, then the newest."""
    specs = [i for i in issues if i["title"].startswith("Spec:") and not is_starter(i)]
    specs.sort(key=lambda i: ("grilled" in i["labels"], i["number"]), reverse=True)
    return specs


def spec_checks(issue, edited):
    """issue: {number, title, body, labels, comments}, or None. edited: has its body been edited?"""
    if issue is None:
        return [check("spec issue", "fail", "no issue titled `Spec: <feature>` in the island-hopper fork")]
    body = issue["body"] or ""
    out = [check("spec issue", "pass", f"#{issue['number']}: {issue['title']}")]
    heads = [h.lower() for h in headings(body)]
    missing = [p for p in SPEC_PARTS if not any(p.lower() in h for h in heads)]
    out.append(check("spec parts", "fail" if missing else "pass",
                     f"no heading for: {', '.join(missing)}" if missing else "has every part of the starter issue"))

    # Numbered items; failing those, top-level bullets (`- **AC-1** Given ...`). Bullets beside
    # numbered criteria, or indented under them, are proof notes.
    lines = section(body, "Acceptance criteria")
    criteria = [l for l in lines if re.match(r"^\s*\d+[.)]\s", l)] or [l for l in lines if re.match(r"^[-*+]\s", l)]

    def label(line, i):
        m = re.match(r"^\s*(\d+)[.)]", line) or re.search(r"\b(AC-?\d+)\b", line, re.I)
        return m.group(1) if m else f"bullet {i + 1}"

    lacking = [label(l, i) for i, l in enumerate(criteria)
               if not (re.search(r"\bgiven\b", l, re.I) and re.search(r"\bthen\b", l, re.I))]
    if not criteria:
        out.append(check("Given / When / Then", "fail", "no numbered acceptance criteria"))
    else:
        out.append(check("Given / When / Then", "fail" if lacking else "pass",
                         f"criteria without Given and Then: {', '.join(lacking)}" if lacking
                         else f"all {len(criteria)} criteria are Given / Then scenarios"))

    marks = len(re.findall(r"\[NEEDS CLARIFICATION\]", body, re.I))
    out.append(check("one [NEEDS CLARIFICATION]", "pass" if marks == 1 else "fail",
                     f"{marks} found" + ("" if marks == 1 else ": the spec leaves exactly one open")))
    grilled = "grilled" in issue["labels"]
    out.append(check("grilled label", "pass" if grilled else "fail",
                     "labelled `grilled`" if grilled else "no `grilled` label: has /grill-spec run?"))
    n = issue["comments"]
    out.append(check("grill and fix comments", "pass" if n >= 2 else "warn" if n == 1 else "fail",
                     f"{n} comment(s)" + {0: ": no grill comment", 1: ": block D asks for a second, "
                                          "saying what changed in the spec after the run"}.get(n, "")))
    out.append(check("spec edited", "pass" if edited else "fail",
                     "the body has been edited" if edited else "the body was never edited: the grill should have"))
    return out


# ---------------------------------------------------------------- island-hopper main


def _fixture_blocks(fixtures):
    """Map each top-level fixture (`  name:` at two spaces) to its source."""
    parts = re.split(r"^  (\w+):", fixtures, flags=re.M)
    return {parts[i]: parts[i + 1] for i in range(1, len(parts) - 1, 2)}


PAUSE = re.compile(r"waitForTimeout|setTimeout|\bsleep\b|\bpause\b|\bdelay\b|\bhold\b", re.I)


def recorder_checks(compare, fixtures, config, upstream_fixtures, upstream_config, runs):
    """compare: fork main vs upstream main ({files}). runs: check runs on fork main's head."""
    if compare is None or fixtures is None or config is None:
        return [check("recorder fix", "fail", "couldn't read island-hopper main's recorder files")]
    out = []
    unchanged = (fixtures.strip() == (upstream_fixtures or "").strip()
                 and config.strip() == (upstream_config or "").strip())
    if unchanged:
        out.append(check("recorder fix", "fail", "fixtures.ts and playwright.evidence.config.ts are as upstream"))
    else:
        out.append(check("recorder fix", "pass", "changed: " + ", ".join(f for f in RECORDER if f in compare["files"])))
        out.extend(pacing_checks(fixtures, config))
    out.extend(main_checks(compare, runs))
    return out


def pacing_checks(fixtures, config):
    out = []
    paced = "slowMo" in config or "slowMo" in fixtures
    out.append(check("paced actions", "pass" if paced else "warn",
                     "uses slowMo" if paced else "no slowMo: look at how clicks and key presses are paced"))
    blocks = _fixture_blocks(fixtures)
    for name in ("caption", "shot"):
        held = bool(PAUSE.search(blocks.get(name, "")))
        out.append(check(f"pause in {name}()", "pass" if held else "warn",
                         "holds before going on" if held else f"no wait found in {name}()"))
    timeout = re.search(r"^  timeout:\s*([\w_]+)", config, re.M) or re.search(r"setTimeout\(\s*([\w_]+)", fixtures)
    out.append(check("timeout raised", "pass" if timeout else "warn",
                     f"timeout {timeout.group(1)}" if timeout else "no test timeout set: Playwright's 30s default"))
    return out


def main_checks(compare, runs):
    out = []
    if any(f.startswith(".verification/") for f in compare["files"]):
        out.append(check("island-hopper main has no runs", "fail", "main has .verification/ files: a run was merged into it"))
    other = [f for f in compare["files"] if f not in RECORDER and not f.startswith(".verification/")]
    if other:
        out.append(check("other changes on main", "warn", ", ".join(other[:10]) + (" ..." if len(other) > 10 else "")))

    if not runs:
        out.append(check("verify on main (CI)", "warn",
                         "no CI run on main's latest commit (Actions may be off in the fork): can't tell if verify passes"))
    elif any(r.get("conclusion") in ("failure", "timed_out", "cancelled") for r in runs):
        bad = [r["name"] for r in runs if r.get("conclusion") in ("failure", "timed_out", "cancelled")]
        out.append(check("verify on main (CI)", "fail", "failed: " + ", ".join(bad)))
    elif all(r.get("conclusion") == "success" for r in runs):
        out.append(check("verify on main (CI)", "pass", "CI passed on main's latest commit"))
    else:
        out.append(check("verify on main (CI)", "warn", "CI hasn't finished on main's latest commit"))
    return out


# ---------------------------------------------------------------- the issue-<s> branch


def commit_order(commit_files, folder):
    """Is report.md and verify.log's last commit after the implementation commit? Oldest first."""
    impl = None
    for i, paths in enumerate(commit_files):
        if any(not p.startswith(".verification/") for p in paths):
            impl = i
    if impl is None:
        return check("evidence after code", "warn", "can't find an implementation commit")
    late = []
    for name in ("report.md", "verify.log"):
        touched = [i for i, paths in enumerate(commit_files) if folder + name in paths]
        if touched and touched[-1] <= impl:
            late.append(name)
    if late:
        return check("evidence after code", "fail",
                     f"the code changed in or after the last commit of {', '.join(late)}: "
                     "commit the code and tests first, then the evidence")
    return check("evidence after code", "pass", f"the implementation commit is {impl + 1} of {len(commit_files)}, "
                 "and the evidence comes after it")


def branch_checks(s, compare, tree):
    branch = f"issue-{s}"
    if compare is None:
        return [check(f"{branch} pushed", "fail", f"no `{branch}` branch in the island-hopper fork")]
    out = [check(f"{branch} pushed", "pass", f"{compare['ahead_by']} commit(s) ahead of the fork's main")]
    if compare["ahead_by"] == 0:
        out.append(check(f"{branch} has the run", "fail", "the branch has no commits of its own"))
        return out
    folder = f".verification/issue-{s}/"
    for name in RUN_FILES:
        there = folder + name in tree
        out.append(check(name, "pass" if there else "fail", f"{folder}{name} " + ("committed" if there else "not found")))

    shots = [p for p in tree if p.startswith(folder + "screenshots/") and p.endswith(".png")]
    sizes = [size for size in ("desktop", "small-screen") if any(p.endswith(f"-{size}.png") for p in shots)]
    out.append(check("screenshots", "pass" if len(sizes) == 2 else "fail",
                     f"{len(shots)} screenshot(s)" + ("" if len(sizes) == 2 else
                     f"; none at {' or '.join(x for x in ('desktop', 'small-screen') if x not in sizes)}")))
    videos = [p for p in tree if p.startswith(folder + "video/") and p.endswith(".webm")]
    out.append(check("video", "pass" if videos else "fail", f"{len(videos)} video(s)"))
    walk = f"tests/evidence/issue-{s}.spec.ts"
    out.append(check("walkthrough", "pass" if walk in tree else "fail",
                     f"{walk} " + ("committed" if walk in tree else "not found")))
    tests = [f for f in compare["files"] if (f.startswith("tests/") or ".test." in f or ".spec." in f)
             and not f.startswith("tests/evidence/")]
    out.append(check("tests changed", "pass" if tests else "fail", f"{len(tests)} test file(s) changed"))
    exported = [p for p in tree if p.startswith(".verification/") and re.search(r"session|transcript|\.jsonl$", p, re.I)]
    if exported:
        out.append(check("no agent session", "warn", "looks like a session export, which can hold secrets: "
                         + ", ".join(exported)))
    out.append(commit_order(compare.get("commit_files", []), folder))
    return out


def criteria_table(report):
    """The table with Result, Evidence type and Evidence columns, as dicts. None if there isn't one."""
    for rows in tables(report):
        head = [_clean(c).lower() for c in rows[0]]
        if "result" in head and "evidence type" in head and "evidence" in head:
            idx = {k: head.index(k) for k in ("result", "evidence type", "evidence")}
            return [{k: _clean(r[i]) if i < len(r) else "" for k, i in idx.items()} for r in rows[1:]]
    return None


PATH = re.compile(r"[\w./-]+\.(?:png|webm|log|tsx?|md)\b")


def report_checks(report, s, tree):
    if report is None:
        return []
    folder = f".verification/issue-{s}/"
    head = "\n".join(report.splitlines()[:30])
    missing = [what for what, pattern in [
        ("the issue link", rf"issues/{s}\b|#{s}\b"),
        ("the pack's name", r"[\w-]+-delivery-pack"),
        ("the version", r"\bv?\d+\.\d+\.\d+\b"),
        ("the date", r"\b\d{4}-\d{2}-\d{2}\b"),
    ] if not re.search(pattern, head)]
    out = [check("run details", "fail" if missing else "pass",
                 f"the top of report.md has no {', '.join(missing)}" if missing else "issue link, pack, version and date")]
    version = re.search(r"\bv?(\d+\.\d+\.\d+)\b", head)
    if version and not version.group(1).startswith("0.2."):
        out.append(check("run version", "warn", f"report.md says {version.group(1)}, not 0.2.x"))

    rows = criteria_table(report)
    if rows is None:
        out.append(check("criteria table", "fail", "no table with Result, Evidence type and Evidence columns"))
        return out
    bare = [str(i + 1) for i, r in enumerate(rows) if r["result"].lower() == "met" and not r["evidence"]]
    odd_results = sorted({r["result"] for r in rows if r["result"].lower() not in RESULTS})
    types = [t for r in rows for t in re.split(r"\s*(?:,|\+|/|&|\band\b)\s*", r["evidence type"].lower()) if t]
    odd_types = sorted(set(types) - EVIDENCE_TYPES)
    out.append(check("criteria table", "pass", f"{len(rows)} row(s)"))
    out.append(check("no Met without evidence", "fail" if bare else "pass",
                     f"row(s) {', '.join(bare)} say Met with no evidence" if bare else "every Met cites evidence"))
    if odd_results or odd_types:
        out.append(check("result and type values", "warn",
                         "; ".join(x for x in [odd_results and f"results: {', '.join(odd_results)}",
                                               odd_types and f"types: {', '.join(odd_types)}"] if x)))
    out.append(check("runtime evidence cited", "pass" if "runtime" in types else "fail",
                     f"{types.count('runtime')} runtime row(s)"))
    cited = {p for r in rows for p in PATH.findall(r["evidence"])}
    absent = sorted(p for p in cited if p not in tree and folder + p not in tree
                    and not any(t.endswith("/" + p) for t in tree))
    if absent:
        out.append(check("cited files exist", "warn", "not on the branch: " + ", ".join(absent)))
    answered = re.search(r"answer", report, re.I)
    out.append(check("who answered", "pass" if answered else "warn",
                     "report.md mentions the answer" if answered else
                     "report.md doesn't mention an answer: it should say who answered the question, and where"))
    return out


def ledger_checks(ledger):
    if ledger is None:
        return []
    rows = [r for t in tables(ledger) for r in t[1:] if r and re.search(r"\d{1,2}:\d{2}", r[0])]
    times = {re.search(r"\d{1,2}:\d{2}", r[0]).group(0) for r in rows}
    out = [check("ledger rows", "pass" if len(rows) >= 3 else "fail", f"{len(rows)} timed row(s)")]
    if len(rows) >= 3 and len(times) <= 1:
        out.append(check("ledger written as it goes", "warn", "every row has the same time: written at the end?"))
    elif rows:
        out.append(check("ledger written as it goes", "pass", f"{len(times)} different times"))
    waited = re.search(r"waiting for an answer", ledger, re.I)
    out.append(check("stopped for an answer", "pass" if waited else "warn",
                     "has a 'waiting for an answer' row" if waited else
                     "no 'waiting for an answer' row: did the baseline run stop at its question?"))
    return out


# ---------------------------------------------------------------- the pack and NOTES.md


def pack_checks(name, apm_yml, files, skill_text, grill_text):
    """files: every path in the pack's folder, relative to it."""
    if name is None:
        return [check("pack on main", "fail", "no pack folder other than the basic pack on apm-marketplace main")]
    out = [check("pack on main", "pass", f"packages/{name}")]
    ver = re.search(r"^version:\s*['\"]?([\w.\-]+)", apm_yml or "", re.M)
    v = ver.group(1) if ver else "missing"
    out.append(check("version 0.2.x", "pass" if v.startswith("0.2.") else "fail", f"version: {v}"))
    includes = (apm_yml or "").split("includes:", 1)[1] if "includes:" in (apm_yml or "") else ""
    out.append(check("grill-spec in includes", "pass" if "grill-spec" in includes else "fail",
                     "listed" if "grill-spec" in includes else "`.apm/skills/grill-spec/` isn't in includes:"))
    out.append(check("grill-spec SKILL.md", "pass" if grill_text else "fail",
                     ".apm/skills/grill-spec/SKILL.md " + ("found" if grill_text else "not found")))
    for template in ("report-template.md", "ledger-template.md"):
        there = f".apm/skills/deliver-item/{template}" in files
        out.append(check(template, "pass" if there else "fail",
                         f"{'found' if there else 'not found'} in deliver-item's folder"))
    hints = {"ledger": "ledger", "assumption-bound": "assumption-bound", "waiting for an answer": "waiting for an answer",
             "git ls-tree": "ls-tree", "Reflection": "reflection", "AGENTS.md": "agents.md"}
    text = (skill_text or "").lower()
    missing = [k for k, v in hints.items() if v not in text]
    out.append(check("deliver-item mentions week 2", "warn" if missing else "pass",
                     f"doesn't mention: {', '.join(missing)}" if missing else "mentions " + ", ".join(hints)))
    if grill_text:
        g = grill_text.lower()
        gmissing = [k for k in ("one question", "gh issue edit", "grilled") if k not in g]
        out.append(check("grill-spec mentions", "warn" if gmissing else "pass",
                         f"doesn't mention: {', '.join(gmissing)}" if gmissing else "one question, gh issue edit, grilled"))
    return out


def notes_checks(notes, template):
    if notes is None:
        return [check("NOTES.md", "fail", "no NOTES.md in the pack's folder")]
    out = []
    mine, blank = w1.section_bodies(notes), w1.section_bodies(template)
    for key in WEEK_2_SECTIONS:
        if key not in mine:
            out.append(check(f"NOTES {key}", "fail", f"section {key} is missing: copy it from the basic pack"))
            continue
        template_lines = {line.strip() for line in blank.get(key, [])}
        written = [line for line in mine[key] if not w1._is_filler(line, template_lines)]
        out.append(check(f"NOTES {key}", "pass" if written else "fail",
                         f"{len(written)} line(s) written" if written else "still the blank template"))
    if "2A" in mine:
        link = any("issues/" in line for line in mine["2A"])
        out.append(check("NOTES 2A spec link", "pass" if link else "fail",
                         "links the spec issue" if link else "no link to the spec issue"))
    if "2D" in mine:
        numbers = [r for t in tables("\n".join(mine["2D"])) for r in t[1:] if any(re.search(r"\d", c) for c in r)]
        out.append(check("NOTES 2D numbers", "pass" if numbers else "fail",
                         " · ".join(numbers[0]) if numbers else "tokens, time and step-ins not filled in"))
    rows = [r for r in w1.changelog_rows(mine.get("D", [])) if _clean(r[0]).lstrip("v").startswith("0.2")]
    out.append(check("0.2.x change-log rows", "pass" if rows else "fail",
                     f"{len(rows)} row(s): {', '.join(_clean(r[0]) for r in rows)}" if rows else "no rows from 0.2.0"))
    return out


def reflection_check(titles, pack, owner, s):
    """titles: every issue title the participant opened in upstream apm-marketplace."""
    reflections = [t for t in titles if t.startswith("Reflection")]
    for t in reflections:
        m = REFLECTION.match(t)
        if (m and m.group(1) == pack and m.group(2).startswith("0.2.")
                and m.group(3).lower() == owner.lower() and str(s) == m.group(4)):
            return check("Reflection", "pass", t)
    if reflections:
        return check("Reflection", "fail", "none in the format for this run; found: " + " | ".join(reflections))
    return check("Reflection", "fail", f"no Reflection issue in {UPSTREAM_OWNER}/{MARKET}")


# ---------------------------------------------------------------- gathering


def compare_own(gh, owner, base, head, with_commit_files=False):
    data = gh.get(f"repos/{owner}/{ISLAND}/compare/{base}...{head}")
    if data is None:
        return None
    result = {"ahead_by": data.get("ahead_by", 0), "files": [f["filename"] for f in data.get("files", [])]}
    if with_commit_files:
        result["commit_files"] = [
            [f["filename"] for f in (gh.get(f"repos/{owner}/{ISLAND}/commits/{c['sha']}") or {}).get("files", [])]
            for c in data.get("commits", [])
        ]
    return result


EDITED = "query($owner:String!,$n:Int!){repository(owner:$owner,name:\"island-hopper\"){issue(number:$n){lastEditedAt}}}"


def check_participant(gh, owner, template, upstream):
    result = {"participant": owner, "checks": []}
    add = result["checks"].extend

    if not gh.get(f"repos/{owner}/{ISLAND}"):
        add([check("island-hopper fork", "fail", "no island-hopper fork")])
        s = None
    else:
        try:
            raw = [i for i in gh.paged(f"repos/{owner}/{ISLAND}/issues?state=all&creator={owner}")
                   if "pull_request" not in i]
        except RuntimeError:
            raw = []
            add([check("issues on", "fail", "couldn't list the fork's issues: are Issues turned on?")])
        issues = [{"number": i["number"], "title": i["title"], "body": i.get("body") or "",
                   "labels": [l["name"] for l in i["labels"]], "comments": i["comments"]} for i in raw]
        specs = pick_spec(issues)
        spec = specs[0] if specs else None
        if len(specs) > 1:
            add([check("one spec", "warn", "several Spec: issues: " + ", ".join(f"#{i['number']}" for i in specs)
                       + f"; checking #{spec['number']}")])
        edited = bool(spec and gh.graphql(EDITED, {"owner": owner}, {"n": spec["number"]})["repository"]["issue"]["lastEditedAt"])
        add(spec_checks(spec, edited))
        branches = {b["name"] for b in gh.paged(f"repos/{owner}/{ISLAND}/branches")}
        s = spec["number"] if spec else None
        if s is None:
            runs = sorted(int(b[6:]) for b in branches if re.fullmatch(r"issue-\d+", b) and b != "issue-1")
            if len(runs) == 1:
                s = runs[0]
                add([check("spec number", "warn", f"no spec issue found; checking the branch issue-{s}")])
        result["spec"] = s

        main_compare = gh.get(f"repos/{UPSTREAM_OWNER}/{ISLAND}/compare/main...{owner}:{ISLAND}:main")
        main_compare = main_compare and {"files": [f["filename"] for f in main_compare.get("files", [])]}
        runs = (gh.get(f"repos/{owner}/{ISLAND}/commits/main/check-runs") or {}).get("check_runs", [])
        add(recorder_checks(main_compare,
                            gh.text(owner, ISLAND, RECORDER[1], "main"), gh.text(owner, ISLAND, RECORDER[0], "main"),
                            upstream["fixtures"], upstream["config"], runs))

        if s is not None:
            if f"issue-{s}" in branches:
                comp = compare_own(gh, owner, "main", f"issue-{s}", with_commit_files=True)
                paths = w1.tree(gh, owner, ISLAND, f"issue-{s}")
            else:
                comp, paths = None, []
            add(branch_checks(s, comp, paths))
            if comp:
                folder = f".verification/issue-{s}/"
                add(report_checks(gh.text(owner, ISLAND, folder + "report.md", f"issue-{s}"), s, paths))
                add(ledger_checks(gh.text(owner, ISLAND, folder + "ledger.md", f"issue-{s}")))

    listing = gh.get(f"repos/{owner}/{MARKET}/contents/packages?ref=main")
    if listing is None:
        add([check("apm-marketplace fork", "fail", "no apm-marketplace fork, or no packages/ on main")])
        return result
    own = sorted(e["name"] for e in listing if e["type"] == "dir" and e["name"] not in upstream["packages"])
    own.sort(key=lambda n: n.lower() != f"{owner.lower()}-delivery-pack")
    pack = result["pack"] = own[0] if own else None
    if pack:
        base = f"packages/{pack}/"
        files = [p[len(base):] for p in w1.tree(gh, owner, MARKET, "main") if p.startswith(base)]
        deliver = [gh.text(owner, MARKET, base + f, "main") for f in files
                   if f.startswith(".apm/skills/deliver-item/") and f.endswith(".md")]
        add(pack_checks(pack, gh.text(owner, MARKET, base + "apm.yml", "main"), files,
                        "\n".join(t for t in deliver if t),
                        gh.text(owner, MARKET, base + ".apm/skills/grill-spec/SKILL.md", "main")))
        add(notes_checks(gh.text(owner, MARKET, base + "NOTES.md", "main"), template))
    else:
        add(pack_checks(None, None, [], None, None))

    titles = [i["title"] for i in gh.paged(f"repos/{UPSTREAM_OWNER}/{MARKET}/issues?state=all&creator={owner}")
              if "pull_request" not in i]
    add([reflection_check(titles, pack, owner, s)])
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("participants", nargs="*", help="GitHub users to check (default: every fork)")
    parser.add_argument("--skip", nargs="*", default=[], help="GitHub users to leave out")
    args = parser.parse_args(argv)

    gh = GitHub()
    if args.participants:
        people = args.participants
    else:
        forks = gh.paged(f"repos/{UPSTREAM_OWNER}/{ISLAND}/forks") + gh.paged(f"repos/{UPSTREAM_OWNER}/{MARKET}/forks")
        people = sorted({f["owner"]["login"] for f in forks}, key=str.lower)
    skip = {s.lower() for s in args.skip} | {UPSTREAM_OWNER.lower()}
    people = [p for p in people if p.lower() not in skip]

    upstream = {
        "packages": {e["name"] for e in gh.get(f"repos/{UPSTREAM_OWNER}/{MARKET}/contents/packages?ref=main")},
        "fixtures": gh.text(UPSTREAM_OWNER, ISLAND, RECORDER[1], "main"),
        "config": gh.text(UPSTREAM_OWNER, ISLAND, RECORDER[0], "main"),
    }
    template = TEMPLATE.read_text(encoding="utf-8")
    results = []
    for person in people:
        print(f"checking {person}", file=sys.stderr)
        try:
            results.append(check_participant(gh, person, template, upstream))
        except RuntimeError as err:
            results.append({"participant": person, "error": str(err), "checks": []})
    json.dump(results, sys.stdout, indent=2)
    print()


if __name__ == "__main__":
    main()
