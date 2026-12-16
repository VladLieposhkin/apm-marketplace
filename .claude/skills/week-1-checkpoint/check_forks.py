#!/usr/bin/env python3
"""Check every participant's forks against week 1's checkpoint.

Reads the forks through the GitHub API (the gh CLI must be signed in), so
nothing is cloned and no participant code runs. It checks only the facts a
script can decide: which branches exist, what each one changed, which files
it holds, and whether NOTES.md is filled in. The judgement calls are left to
the week-1-checkpoint skill.

    python .claude/skills/week-1-checkpoint/check_forks.py              every fork
    python .claude/skills/week-1-checkpoint/check_forks.py alice bob    only these
    python .claude/skills/week-1-checkpoint/check_forks.py --skip carol

Writes JSON to stdout: one entry per participant, each check with a status
of "pass", "fail" or "warn" and a detail line saying what was seen.
"""
import argparse
import base64
import json
import re
import subprocess
import sys
from pathlib import Path

UPSTREAM_OWNER = "calum-tomeny-epam"
ISLAND = "island-hopper"
MARKET = "apm-marketplace"
BASIC = "basic-delivery-pack"
ROOT = Path(__file__).resolve().parents[3]
TEMPLATE = ROOT / "packages" / BASIC / "NOTES.md"
WEEK_1_SECTIONS = ["A", "B", "C", "D", "E"]
ISLAND_BRANCHES = ["baseline-basic", "plain-prompt", "own-pack-run-1", "own-pack-run-2"]
EVIDENCE = re.compile(r"^\.verification/issue-(\d+)/")


# ---------------------------------------------------------------- GitHub access


class GitHub:
    """A thin wrapper over `gh api`. Returns None for a 404."""

    def get(self, path):
        result = subprocess.run(
            ["gh", "api", "-H", "Accept: application/vnd.github+json", path],
            capture_output=True, text=True, encoding="utf-8",
        )
        if result.returncode != 0:
            if "Not Found" in result.stderr or "HTTP 404" in result.stderr:
                return None
            raise RuntimeError(f"gh api {path}: {result.stderr.strip()}")
        return json.loads(result.stdout)

    def paged(self, path):
        sep = "&" if "?" in path else "?"
        items, page = [], 1
        while True:
            batch = self.get(f"{path}{sep}per_page=100&page={page}") or []
            items.extend(batch)
            if len(batch) < 100:
                return items
            page += 1

    def text(self, owner, repo, path, ref):
        data = self.get(f"repos/{owner}/{repo}/contents/{path}?ref={ref}")
        if not data or isinstance(data, list) or "content" not in data:
            return None
        return base64.b64decode(data["content"]).decode("utf-8", errors="replace")


# ---------------------------------------------------------------- pure checks


def check(name, status, detail):
    return {"check": name, "status": status, "detail": detail}


def issue_numbers(files):
    return sorted({int(m.group(1)) for f in files for m in [EVIDENCE.match(f)] if m})


def split_changes(files):
    """Split changed paths into evidence, tests and code."""
    evidence = [f for f in files if EVIDENCE.match(f)]
    tests = [f for f in files if f.startswith("tests/") or ".test." in f or ".spec." in f]
    code = [f for f in files if f not in evidence and f not in tests]
    return evidence, tests, code


def check_run_branch(branch, compare, tree):
    """Checks for one island-hopper branch.

    compare: the upstream compare result ({ahead_by, files, commits}) or None
    if the branch is missing. tree: every path on the branch.
    """
    if compare is None:
        return [check(f"{branch} pushed", "fail", f"no `{branch}` branch in the island-hopper fork")]
    files = compare["files"]
    out = [check(f"{branch} pushed", "pass", f"{compare['ahead_by']} commit(s) ahead of upstream main")]
    if compare["ahead_by"] == 0:
        out.append(check(f"{branch} has the run", "fail", "the branch has no commits of its own"))
        return out
    evidence, tests, code = split_changes(files)
    issues = issue_numbers(tree)
    folder = f".verification/issue-{issues[0]}/" if len(issues) == 1 else None
    if len(issues) > 1:
        out.append(check(f"{branch} evidence folder", "warn", f"several issue folders: {issues}"))

    def has(name):
        return folder is not None and folder + name in tree

    if branch == "plain-prompt":
        out.append(check("plain-prompt committed", "pass" if code or tests else "fail",
                         f"{len(code)} code and {len(tests)} test file(s) changed"))
        if evidence:
            out.append(check("plain-prompt is a plain run", "warn",
                             "it changed .verification/ files: was a pack still installed?"))
        return out

    out.append(check(f"{branch} code", "pass" if code else "fail", f"{len(code)} code file(s) changed"))
    if branch != "own-pack-run-2":
        out.append(check(f"{branch} tests", "pass" if tests else "fail", f"{len(tests)} test file(s) changed"))
    wanted = {
        "baseline-basic": ["report.md"],
        "own-pack-run-1": ["plan.md", "tasks.md"],
        "own-pack-run-2": ["plan.md"],
    }[branch]
    for name in wanted:
        out.append(check(f"{branch} {name}", "pass" if has(name) else "fail",
                         f"{folder or '.verification/issue-<n>/'}{name} " + ("committed" if has(name) else "not found")))
    if branch == "own-pack-run-1":
        out.append(plan_order(compare.get("commit_files", []), folder))
    return out


def plan_order(commit_files, folder):
    """Was plan.md committed before the code? commit_files: [[paths], ...] oldest first."""
    plan_at = code_at = None
    for i, paths in enumerate(commit_files):
        _, _, code = split_changes(paths)
        if plan_at is None and folder and folder + "plan.md" in paths:
            plan_at = i
        if code_at is None and code:
            code_at = i
    if plan_at is None or code_at is None:
        return check("plan before code (git)", "warn", "can't tell from the commits")
    if plan_at < code_at:
        return check("plan before code (git)", "pass", "plan.md was committed before any code")
    if plan_at == code_at:
        return check("plan before code (git)", "warn",
                     "plan.md and the code are in the same commit: git can't show the order")
    return check("plan before code (git)", "fail", "the code was committed before plan.md")


def compare_plans(plan_1, plan_2):
    if plan_1 is None or plan_2 is None:
        return None
    if plan_1.strip() == plan_2.strip():
        return check("two different runs", "warn",
                     "own-pack-run-2's plan.md is identical to run 1's: was it really run again?")
    return check("two different runs", "pass", "the two plans differ")


def main_untouched(compare):
    if compare is None:
        return check("island-hopper main untouched", "warn", "couldn't compare main")
    if any(EVIDENCE.match(f) for f in compare["files"]):
        return check("island-hopper main untouched", "fail", "main has .verification/ files: a run was merged into it")
    if compare["ahead_by"]:
        return check("island-hopper main untouched", "warn",
                     f"main is {compare['ahead_by']} commit(s) ahead of upstream (no run evidence on it)")
    return check("island-hopper main untouched", "pass", "main has no commits of its own")


def section_bodies(markdown):
    """Map 'A'..'E' (and '2A' etc.) to the body lines under each '## X.' heading."""
    sections, current = {}, None
    for line in markdown.splitlines():
        m = re.match(r"^##\s+(\w+)\.", line)
        if m:
            current = m.group(1)
            sections[current] = []
        elif line.startswith("## "):
            current = None
        elif current:
            sections[current].append(line)
    return sections


def _is_filler(line, template_lines):
    s = line.strip()
    if not s or s in template_lines:
        return True
    if s.startswith("<!--") or re.fullmatch(r"\|[\s\-|:]*\|", s):
        return True
    return False


def notes_checks(notes, template):
    if notes is None:
        return [check("NOTES.md", "fail", "no NOTES.md in the pack's folder")]
    out = []
    mine, blank = section_bodies(notes), section_bodies(template)
    for key in WEEK_1_SECTIONS:
        if key not in mine:
            out.append(check(f"NOTES {key}", "fail", f"section {key} is missing"))
            continue
        template_lines = {line.strip() for line in blank.get(key, [])}
        written = [line for line in mine[key] if not _is_filler(line, template_lines)]
        out.append(check(f"NOTES {key}", "pass" if written else "fail",
                         f"{len(written)} line(s) written" if written else "still the blank template"))
    for key in ("A", "C"):
        # People reword the template's "Tokens: · Time:" line, so take any line with a token figure.
        numbers = next((l for l in mine.get(key, []) if re.search(r"token", l, re.I) and re.search(r"\d", l)), "")
        filled = bool(numbers)
        out.append(check(f"NOTES {key} numbers", "pass" if filled else "fail",
                         numbers.strip() if filled else "tokens, time and step-ins not filled in"))
    rows = changelog_rows(mine.get("D", []))
    out.append(check("change log rows", "pass" if len(rows) >= 3 else "fail",
                     f"{len(rows)} filled row(s), versions {', '.join(r[0] for r in rows) or 'none'}"))
    return out


def changelog_rows(lines):
    rows = []
    for line in lines:
        s = line.strip()
        # GitHub renders a row without its leading or trailing pipe, so count those too.
        if s.count("|") < 3 or re.fullmatch(r"\|?[\s\-|:]*\|?", s):
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if cells and cells[0].lower() == "version":
            continue
        if sum(1 for c in cells[1:] if c) >= 2:
            rows.append(cells)
    return rows


def pack_checks(packages, apm_yml, skill_md):
    """packages: the participant's own pack folders on main (not the basic pack)."""
    if not packages:
        return [check("pack on main", "fail", "no pack folder other than the basic pack on apm-marketplace main")]
    name = packages[0]
    out = [check("pack on main", "pass" if len(packages) == 1 else "warn",
                 f"packages/{name}" + (f" (also {', '.join(packages[1:])})" if len(packages) > 1 else ""))]
    if not name.endswith("-delivery-pack"):
        out.append(check("pack name", "warn", f"`{name}` doesn't end in -delivery-pack"))
    if apm_yml is None:
        out.append(check("apm.yml", "fail", "no apm.yml"))
    else:
        got = re.search(r"^name:\s*(\S+)", apm_yml, re.M)
        ver = re.search(r"^version:\s*['\"]?([\w.\-]+)", apm_yml, re.M)
        out.append(check("apm.yml name", "pass" if got and got.group(1) == name else "fail",
                         f"name: {got.group(1) if got else 'missing'}"))
        out.append(check("apm.yml version", "pass" if ver else "fail",
                         f"version: {ver.group(1) if ver else 'missing'}"))
    if skill_md is None:
        out.append(check("SKILL.md", "fail", "no .apm/skills/deliver-item/SKILL.md"))
    else:
        hints = {
            "ask": bool(re.search(r"NEEDS CLARIFICATION|clarif", skill_md, re.I)),
            "plan.md": "plan.md" in skill_md,
            "tasks.md": "tasks.md" in skill_md,
        }
        missing = [k for k, v in hints.items() if not v]
        out.append(check("SKILL.md mentions ask and plan", "pass" if not missing else "warn",
                         "mentions " + ", ".join(k for k, v in hints.items() if v) +
                         (f"; doesn't mention {', '.join(missing)}" if missing else "")))
    return out


# ---------------------------------------------------------------- gathering


def compare_branch(gh, owner, branch, with_commit_files=False):
    data = gh.get(f"repos/{UPSTREAM_OWNER}/{ISLAND}/compare/main...{owner}:{ISLAND}:{branch}")
    if data is None:
        return None
    result = {
        "ahead_by": data.get("ahead_by", 0),
        "files": [f["filename"] for f in data.get("files", [])],
        "commits": [c["sha"] for c in data.get("commits", [])],
    }
    if with_commit_files:
        result["commit_files"] = [
            [f["filename"] for f in (gh.get(f"repos/{owner}/{ISLAND}/commits/{sha}") or {}).get("files", [])]
            for sha in result["commits"]
        ]
    return result


def tree(gh, owner, repo, ref):
    data = gh.get(f"repos/{owner}/{repo}/git/trees/{ref}?recursive=1")
    return [e["path"] for e in (data or {}).get("tree", []) if e["type"] == "blob"]


def check_participant(gh, owner, template, upstream_packages):
    result = {"participant": owner, "checks": []}
    add = result["checks"].extend

    branches = {b["name"] for b in gh.paged(f"repos/{owner}/{ISLAND}/branches")} \
        if gh.get(f"repos/{owner}/{ISLAND}") else None
    if branches is None:
        add([check("island-hopper fork", "fail", "no island-hopper fork")])
    else:
        plans = {}
        for branch in ISLAND_BRANCHES:
            if branch not in branches:
                add(check_run_branch(branch, None, []))
                continue
            comp = compare_branch(gh, owner, branch, with_commit_files=branch == "own-pack-run-1")
            paths = tree(gh, owner, ISLAND, branch)
            add(check_run_branch(branch, comp, paths))
            if branch.startswith("own-pack-run"):
                issues = issue_numbers(paths)
                if len(issues) == 1:
                    plans[branch] = gh.text(owner, ISLAND, f".verification/issue-{issues[0]}/plan.md", branch)
        same = compare_plans(plans.get("own-pack-run-1"), plans.get("own-pack-run-2"))
        if same:
            add([same])
        add([main_untouched(compare_branch(gh, owner, "main"))])
        extra = sorted(branches - set(ISLAND_BRANCHES) - {"main"})
        if extra:
            add([check("other branches", "warn", "also pushed: " + ", ".join(extra))])

    listing = gh.get(f"repos/{owner}/{MARKET}/contents/packages?ref=main")
    if listing is None:
        add([check("apm-marketplace fork", "fail", "no apm-marketplace fork, or no packages/ on main")])
        return result
    own = sorted(e["name"] for e in listing if e["type"] == "dir" and e["name"] not in upstream_packages)
    # Prefer the folder named after the participant, if there is one.
    own.sort(key=lambda n: n.lower() != f"{owner.lower()}-delivery-pack")
    result["pack"] = own[0] if own else None
    apm_yml = skill_md = notes = None
    if own:
        base = f"packages/{own[0]}"
        apm_yml = gh.text(owner, MARKET, f"{base}/apm.yml", "main")
        skill_md = gh.text(owner, MARKET, f"{base}/.apm/skills/deliver-item/SKILL.md", "main")
        notes = gh.text(owner, MARKET, f"{base}/NOTES.md", "main")
    add(pack_checks(own, apm_yml, skill_md))
    if own:
        add(notes_checks(notes, template))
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

    upstream_packages = {e["name"] for e in gh.get(f"repos/{UPSTREAM_OWNER}/{MARKET}/contents/packages?ref=main")}
    template = TEMPLATE.read_text(encoding="utf-8")
    results = []
    for person in people:
        print(f"checking {person}", file=sys.stderr)
        try:
            results.append(check_participant(gh, person, template, upstream_packages))
        except RuntimeError as err:
            results.append({"participant": person, "error": str(err), "checks": []})
    json.dump(results, sys.stdout, indent=2)
    print()


if __name__ == "__main__":
    main()
