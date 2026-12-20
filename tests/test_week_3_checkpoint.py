"""Tests for the pure checks in .claude/skills/week-3-checkpoint/check_forks.py.

Run with: python -m unittest discover -s tests
"""
import importlib.util
import json
import os
import unittest

SCRIPT = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "..", ".claude", "skills", "week-3-checkpoint", "check_forks.py",
)
spec = importlib.util.spec_from_file_location("week_3_checks", SCRIPT)
cf = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cf)

with open(cf.TEMPLATE, encoding="utf-8") as f:
    TEMPLATE = f.read()

S, B = 4, 9
FOLDER = f".verification/issue-{S}/"
TESTS = ["tests/component/Reset.test.tsx"]
CODE = ["src/App.tsx", f"tests/evidence/issue-{S}.spec.ts"]
SHA = "a1b2c3d4e5f6a7b8c9d0a1b2c3d4e5f6a7b8c9d0"
COMMITS = [
    {"sha": SHA, "files": TESTS},
    {"sha": "b" * 40, "files": CODE},
    {"sha": "c" * 40, "files": [FOLDER + f for f in ("report.md", "ledger.md", "verify.log", "tests-commit")]},
    {"sha": "d" * 40, "files": [FOLDER + "run.json"]},
]
TREE = [FOLDER + f for f in ("report.md", "ledger.md", "verify.log", "tests-commit", "run.json")] + TESTS + CODE
RUN = {"type": "result", "subtype": "success", "is_error": False, "num_turns": 41,
       "session_id": "0f3c9a12-5b6d-4e1f-9a8b-7c6d5e4f3a2b", "total_cost_usd": 2.31,
       "usage": {"input_tokens": 1200, "output_tokens": 30000}}
LEDGER = """| Time (UTC) | Step | Action | Result |
| --- | --- | --- | --- |
| 10:01 | Test design | test-designer wrote Reset.test.tsx | 3 tests |
| 10:04 | Red | npm run verify | failed, as it should |
| 10:05 | Lock | committed the tests as a1b2c3d4 | 1 file locked |
| 10:20 | Implement | implementer | done |
| 10:24 | Lock check | python check_tests_unchanged.py 4 | 1 locked test file(s) unchanged since a1b2c3d4 |
"""
INDEX = [
    {"author": "alice", "spec": S, "recipient": "bob", "issue": 12},
    {"author": "bob", "spec": 3, "recipient": "carol", "issue": B},
    {"author": "carol", "spec": 5, "recipient": "alice", "issue": B},
]


def statuses(checks):
    return {c["check"]: c["status"] for c in checks}


def all_pass(test, checks):
    got = statuses(checks)
    test.assertTrue(all(s == "pass" for s in got.values()), got)


class BottleTests(unittest.TestCase):
    def test_index_reads_the_draws_marker(self):
        body = "> **Spec author: @carol**\n\n<!-- bottle-draw: from carol/island-hopper#5 -->\n\n# Spec: X\n"
        got = cf.bottle_index({"alice": [{"number": B, "body": body}, {"number": 2, "body": "Spec: mine"}]})
        self.assertEqual(got, [{"author": "carol", "spec": 5, "recipient": "alice", "issue": B}])

    def test_bottle_and_copy_are_found_by_case_insensitive_name(self):
        self.assertEqual(cf.bottle_for(INDEX, "Alice")["author"], "carol")
        self.assertEqual(cf.copy_of(INDEX, "ALICE", S)["recipient"], "bob")
        self.assertIsNone(cf.copy_of(INDEX, "alice", 99))
        self.assertIsNone(cf.bottle_for(INDEX, "dave"))

    def test_good_grill_passes(self):
        comments = [{"author": "alice", "body": "@carol Should Escape cancel?"},
                    {"author": "carol", "body": "Yes."},
                    {"author": "alice", "body": "Delivered on https://github.com/alice/island-hopper/tree/issue-9"}]
        all_pass(self, cf.grill_checks(cf.bottle_for(INDEX, "alice"), "alice", comments, False))

    def test_no_bottle_fails(self):
        self.assertEqual(cf.grill_checks(None, "dave", [], False)[0]["status"], "fail")

    def test_grill_that_asks_without_mentioning_fails(self):
        comments = [{"author": "alice", "body": "Should Escape cancel?"}, {"author": "carol", "body": "@alice no"}]
        got = statuses(cf.grill_checks(cf.bottle_for(INDEX, "alice"), "alice", comments, True))
        self.assertEqual(got["grill asks the author"], "fail")
        self.assertEqual(got["bottle spec not edited"], "warn")
        self.assertEqual(got["branch linked on the issue"], "warn")

    def test_unanswered_grill_warns(self):
        got = statuses(cf.grill_checks(cf.bottle_for(INDEX, "alice"), "alice",
                                       [{"author": "alice", "body": "@carol ?"}], False))
        self.assertEqual(got["author answered"], "warn")

    def test_assumption_bound_report_counts_as_answered(self):
        checks = [cf.check("who answered", "warn", "no answer"), cf.check("criteria table", "pass", "")]
        got = statuses(cf.answered_or_assumed(checks, "| 2 | ... | Met (assumption-bound) |"))
        self.assertEqual(got["who answered"], "pass")
        self.assertEqual(statuses(cf.answered_or_assumed(checks, "no such rows"))["who answered"], "warn")

    def test_tag_names_the_branch(self):
        self.assertEqual(cf.tag("issue-9", [cf.check("ledger rows", "pass", "")])[0]["check"], "issue-9: ledger rows")


SPEC = """## Acceptance criteria
1. **Given** a trip, **when** I press Reset, **then** I'm asked.
   - Proof note: show it.
2. **Given** the question, **when** I press Cancel, **then** the trip stays.

## Edge cases
- Empty trip.
"""
AUDIT = """Audit of bob's delivery:
1. Met: the test checks the question appears.
2. Not proven: the video doesn't show Cancel.
Break I tried: removed the confirm() call, and test 1 failed."""


class AuditTests(unittest.TestCase):
    COPY = INDEX[0]

    def test_criteria_count_skips_proof_notes(self):
        self.assertEqual(cf.criteria_count(SPEC), 2)

    def test_good_audit_passes(self):
        comments = [{"author": "alice", "body": "Yes, Escape cancels."}, {"author": "alice", "body": AUDIT}]
        all_pass(self, cf.audit_checks(self.COPY, "alice", comments, 2))

    def test_no_copy_or_no_comment_fails(self):
        self.assertEqual(cf.audit_checks(None, "alice", [], 2)[0]["status"], "fail")
        got = cf.audit_checks(self.COPY, "alice", [{"author": "bob", "body": AUDIT}], 2)
        self.assertEqual(got[0]["status"], "fail")
        self.assertIn("bob/island-hopper#12", got[0]["detail"])

    def test_short_audit_without_a_break_warns(self):
        got = statuses(cf.audit_checks(self.COPY, "alice", [{"author": "alice", "body": "Looks good!"}], 2))
        self.assertEqual(got["audit covers each criterion"], "warn")
        self.assertEqual(got["audit tries a break"], "warn")


class RunJsonTests(unittest.TestCase):
    def test_good_run_json_passes(self):
        all_pass(self, cf.run_json_checks(json.dumps(RUN), COMMITS, FOLDER))

    def test_missing_or_broken_fails(self):
        self.assertEqual(cf.run_json_checks(None, COMMITS, FOLDER)[0]["status"], "fail")
        self.assertEqual(cf.run_json_checks("{not json", COMMITS, FOLDER)[0]["status"], "fail")

    def test_missing_keys_are_named(self):
        got = cf.run_json_checks(json.dumps({"num_turns": 3}), COMMITS, FOLDER)[0]
        self.assertEqual(got["status"], "fail")
        self.assertIn("session_id", got["detail"])
        self.assertIn("usage", got["detail"])

    def test_stream_json_uses_the_result_event(self):
        events = [{"type": "system"}, RUN]
        self.assertEqual(cf.run_json_checks(json.dumps(events), COMMITS, FOLDER)[0]["status"], "pass")

    def test_stopped_run_and_late_commits_warn(self):
        run = dict(RUN, subtype="error_max_turns", is_error=True)
        got = statuses(cf.run_json_checks(json.dumps(run), COMMITS + [{"sha": "e" * 40, "files": ["src/App.tsx"]}], FOLDER))
        self.assertEqual(got["run.json result"], "warn")
        self.assertEqual(got["run.json committed last"], "warn")


class LockTests(unittest.TestCase):
    def test_good_lock_passes(self):
        all_pass(self, cf.lock_checks(SHA[:12] + "\n", COMMITS, FOLDER))

    def test_missing_or_unknown_sha_fails(self):
        self.assertEqual(cf.lock_checks(None, COMMITS, FOLDER)[0]["status"], "fail")
        self.assertEqual(cf.lock_checks("f" * 40, COMMITS, FOLDER)[0]["status"], "fail")
        self.assertEqual(cf.lock_checks("a1", COMMITS, FOLDER)[0]["status"], "fail")

    def test_tests_with_code_fail(self):
        commits = [{"sha": SHA, "files": TESTS + CODE}] + COMMITS[2:]
        got = statuses(cf.lock_checks(SHA, commits, FOLDER))
        self.assertEqual(got["tests committed alone"], "fail")
        self.assertNotIn("tests before code", got)

    def test_code_before_tests_fails(self):
        commits = [COMMITS[1], COMMITS[0]] + COMMITS[2:]
        self.assertEqual(statuses(cf.lock_checks(SHA, commits, FOLDER))["tests before code"], "fail")

    def test_ledger_in_the_tests_commit_warns(self):
        commits = [{"sha": SHA, "files": TESTS + [FOLDER + "ledger.md"]}] + COMMITS[1:]
        self.assertEqual(statuses(cf.lock_checks(SHA, commits, FOLDER))["tests committed alone"], "warn")

    def test_walkthrough_alone_is_code_not_a_locked_test(self):
        self.assertTrue(cf.is_test("tests/component/Reset.test.tsx"))
        self.assertFalse(cf.is_test(FOLDER + "red.log"))


class LockLedgerTests(unittest.TestCase):
    def test_good_ledger_passes(self):
        all_pass(self, cf.lock_ledger_checks(LEDGER))

    def test_no_lock_check_fails(self):
        ledger = LEDGER.replace("| 10:24 | Lock check | python check_tests_unchanged.py 4 | 1 locked test file(s) unchanged since a1b2c3d4 |\n", "")
        self.assertEqual(statuses(cf.lock_ledger_checks(ledger))["lock check in the ledger"], "fail")

    def test_failed_lock_check_warns(self):
        ledger = LEDGER.replace("1 locked test file(s) unchanged since a1b2c3d4",
                                "locked tests changed since a1b2c3d4: Reset.test.tsx")
        self.assertEqual(statuses(cf.lock_ledger_checks(ledger))["lock check passed"], "warn")

    def test_no_red_row_warns(self):
        ledger = LEDGER.replace("| 10:04 | Red | npm run verify | failed, as it should |\n", "")
        self.assertEqual(statuses(cf.lock_ledger_checks(ledger))["red before the lock"], "warn")

    def test_lock_check_before_the_code_warns(self):
        ledger = LEDGER.replace("| 10:20 | Implement | implementer | done |\n", "")
        self.assertEqual(statuses(cf.lock_ledger_checks(ledger))["lock check in the ledger"], "warn")


class HeadlessBranchTests(unittest.TestCase):
    def compare(self, commits=COMMITS):
        return {"ahead_by": len(commits), "files": sorted({f for c in commits for f in c["files"]}), "commits": commits}

    def test_good_branch_passes(self):
        all_pass(self, cf.headless_checks(S, self.compare(), TREE))

    def test_missing_branch_fails(self):
        self.assertEqual(statuses(cf.headless_checks(S, None, [])), {f"headless-{S} pushed": "fail"})

    def test_code_after_evidence_fails(self):
        commits = COMMITS + [{"sha": "e" * 40, "files": ["src/App.tsx"]}]
        got = statuses(cf.headless_checks(S, self.compare(commits), TREE))
        self.assertEqual(got[f"headless-{S}: evidence after code"], "fail")

    def test_session_export_warns(self):
        got = statuses(cf.headless_checks(S, self.compare(), TREE + [FOLDER + "transcript.jsonl"]))
        self.assertEqual(got[f"headless-{S}: no agent session"], "warn")


APM = """name: alice-delivery-pack
version: 0.3.2
includes:
  - .apm/skills/deliver-item/
  - .apm/skills/grill-spec/
  - .apm/agents/test-designer.agent.md
  - .apm/hooks/
  - scripts/run-headless.py
"""
FILES = [".apm/skills/deliver-item/SKILL.md", ".apm/skills/deliver-item/check_tests_unchanged.py",
         ".apm/skills/grill-spec/SKILL.md", ".apm/agents/test-designer.agent.md",
         ".apm/hooks/lock-tests.json", "scripts/run-headless.py"]
TEXTS = {
    ".apm/agents/test-designer.agent.md":
        "---\nname: test-designer\nmodel: sonnet\ntools: Read, Glob, Grep, Write\n---\nNever open src/.",
    ".apm/hooks/lock-tests.json":
        '{"hooks": {"PreToolUse": [{"matcher": "Edit|Write", "hooks": [{"type": "command", '
        '"command": "python check_tests_unchanged.py --hook"}]}]}}',
    "scripts/run-headless.py":
        'cmd = ["claude", "-p", f"/deliver-item {n}", "--output-format", "json", "--max-turns", "80",\n'
        '       "--max-budget-usd", "5", "--allowedTools", "Read Glob"]\nsave(".verification/issue-%s/run.json")',
    ".apm/skills/grill-spec/SKILL.md": "Find the `Spec author:` line. Who you are: `gh api user --jq .login`.",
}


class PackTests(unittest.TestCase):
    def test_good_pack_passes(self):
        all_pass(self, cf.pack_checks("alice-delivery-pack", APM, FILES, TEXTS))

    def test_includes_parsing(self):
        self.assertEqual(cf.includes_of(APM)[-1], "scripts/run-headless.py")
        self.assertTrue(cf.included(".apm/hooks/lock-tests.json", [".apm/hooks/"]))
        self.assertTrue(cf.included(".apm/hooks/lock-tests.json", [".apm/hooks"]))
        self.assertFalse(cf.included(".apm/hooks-old/x", [".apm/hooks"]))

    def test_week_2_pack_fails(self):
        apm = "name: alice-delivery-pack\nversion: 0.2.3\nincludes:\n  - .apm/skills/deliver-item/\n"
        got = statuses(cf.pack_checks("alice-delivery-pack", apm, FILES[:1], {}))
        for name in ("version 0.3.x", "test-designer agent", "lock check script", "lock hook",
                     "headless script", "grill-spec SKILL.md"):
            self.assertEqual(got[name], "fail", name)

    def test_files_not_in_includes_fail(self):
        apm = APM.replace("  - .apm/hooks/\n", "").replace("  - scripts/run-headless.py\n", "")
        got = cf.pack_checks("alice-delivery-pack", apm, FILES, TEXTS)
        self.assertEqual(statuses(got)["lock hook"], "fail")
        self.assertEqual(statuses(got)["headless script"], "fail")
        self.assertIn("not in includes", next(c for c in got if c["check"] == "lock hook")["detail"])

    def test_agent_with_more_tools_warns(self):
        texts = dict(TEXTS)
        texts[".apm/agents/test-designer.agent.md"] = "---\nmodel: opus\ntools:\n  - Read\n  - Bash\n---\nsrc/"
        row = next(c for c in cf.pack_checks("alice-delivery-pack", APM, FILES, texts)
                   if c["check"] == "test designer's model and tools")
        self.assertEqual(row["status"], "warn")
        self.assertIn("opus", row["detail"])
        self.assertIn("Bash", row["detail"])

    def test_skipped_permissions_fail(self):
        texts = dict(TEXTS)
        texts["scripts/run-headless.py"] += "\n# --dangerously-skip-permissions"
        self.assertEqual(statuses(cf.pack_checks("alice-delivery-pack", APM, FILES, texts))["no skipped permissions"], "fail")

    def test_no_pack_fails(self):
        self.assertEqual(cf.pack_checks(None, None, [], {})[0]["status"], "fail")


class NotesTests(unittest.TestCase):
    def test_blank_template_fails(self):
        got = statuses(cf.notes_checks(TEMPLATE, TEMPLATE))
        for key in cf.WEEK_3_SECTIONS:
            self.assertEqual(got[f"NOTES {key}"], "fail", key)
        self.assertEqual(got["NOTES 3A bottle link"], "fail")
        self.assertEqual(got["NOTES 3C numbers"], "fail")
        self.assertEqual(got["0.3.x change-log rows"], "fail")

    def test_week_2_notes_without_week_3_sections_fail(self):
        notes = TEMPLATE.split("## 3A.")[0]
        self.assertEqual(statuses(cf.notes_checks(notes, TEMPLATE))["NOTES 3A"], "fail")

    def test_filled_notes_pass(self):
        notes = TEMPLATE.replace("- The spec on my board: *(link)* · Its author:",
                                 f"- The spec on my board: https://github.com/alice/island-hopper/issues/{B} · carol")
        notes = notes.replace("- What happened when I tried to edit a locked test:",
                              "- What happened when I tried to edit a locked test: the hook blocked it.")
        notes = notes.replace("| Headless run 1 |  |  |  |  |", "| Headless run 1 | 410K | 22m | 41 | $2.31 |")
        notes = notes.replace("| Headless run 2 |  |  |  |  |", "| Headless run 2 | 380K | 20m | 38 | $2.10 |")
        notes = notes.replace("- My new task, and its grader:", "- My new task: two-questions, graded on comment count.")
        notes = notes.replace("| 0.1.0 |  |  |  |", "| 0.1.0 | Restate | A restatement | It did |\n"
                                                     "| 0.3.0 | Test designer | Its own agent | Stayed out of src/ |")
        all_pass(self, cf.notes_checks(notes, TEMPLATE))


README = """# alice-delivery-pack

## Grill eval

2026-12-17, sonnet, 3 trials.

| Task | week-2 | week-3 |
| --- | --- | --- |
| someone-elses-spec | ✗ 0/3 | ✓ 3/3 |
| your-own-spec | ✓ 3/3 | ✓ 3/3 |
| not-a-grill | ✓ 3/3 | ✓ 3/3 |
| two-questions | ✗ 1/3 | ✓ 3/3 |
| *Tokens per run* | 40k | 42k |
"""


class EvalTests(unittest.TestCase):
    def test_good_table_passes(self):
        all_pass(self, cf.eval_checks(README))

    def test_table_is_parsed(self):
        table = cf.eval_table(README)
        self.assertEqual(table["variants"], ["week-2", "week-3"])
        self.assertEqual(table["tasks"]["two-questions"], [(1, 3), (3, 3)])
        self.assertNotIn("Tokens per run", table["tasks"])

    def test_no_readme_or_table_fails(self):
        self.assertEqual(cf.eval_checks(None)[0]["status"], "fail")
        self.assertEqual(cf.eval_checks("# A pack\n")[0]["status"], "fail")

    def test_one_trial_and_no_own_task_fail(self):
        readme = README.replace("| two-questions | ✗ 1/3 | ✓ 3/3 |\n", "").replace("✓ 3/3 |\n| not", "✓ 1/1 |\n| not")
        got = statuses(cf.eval_checks(readme))
        self.assertEqual(got["three trials each"], "fail")
        self.assertEqual(got["own eval task"], "fail")

    def test_one_variant_fails(self):
        readme = "| Task | after |\n| --- | --- |\n| your-own-spec | ✓ 3/3 |\n"
        self.assertEqual(statuses(cf.eval_checks(readme))["grill eval table"], "fail")

    def test_no_date_or_model_warns(self):
        readme = README.replace("2026-12-17, sonnet, 3 trials.", "")
        self.assertEqual(statuses(cf.eval_checks(readme))["eval date and model"], "warn")


class ReflectionTests(unittest.TestCase):
    def test_matching_title_passes(self):
        titles = [f"Reflection: alice-delivery-pack v0.3.2 on alice/island-hopper#{S}"]
        self.assertEqual(cf.reflection_check(titles, "alice-delivery-pack", "alice", S)["status"], "pass")

    def test_week_2_reflection_fails(self):
        titles = [f"Reflection: alice-delivery-pack v0.2.3 on alice/island-hopper#{S}"]
        self.assertEqual(cf.reflection_check(titles, "alice-delivery-pack", "alice", S)["status"], "fail")

    def test_none_fails(self):
        self.assertEqual(cf.reflection_check([], "alice-delivery-pack", "alice", S)["status"], "fail")


class FakeGitHub:
    """Serves alice's forks for check_participant: the paths a finished week 3 leaves."""

    def __init__(self):
        import base64
        enc = lambda t: {"content": base64.b64encode(t.encode()).decode()}
        bf = f".verification/issue-{B}/"
        island = {f"{FOLDER}run.json": json.dumps(RUN), f"{FOLDER}tests-commit": SHA + "\n", f"{FOLDER}ledger.md": LEDGER,
                  f"{bf}report.md": f"issues/{B} alice-delivery-pack 0.3.1 2026-12-17\n\n| Result | Evidence type | Evidence |\n"
                                    "| --- | --- | --- |\n| Met | runtime | x.png |\nanswered by carol",
                  f"{bf}ledger.md": "| Time |\n| --- |\n| 10:00 a |\n| 10:05 b |\n| 10:09 waiting for an answer |"}
        pack = {"apm.yml": APM, "NOTES.md": TEMPLATE, "README.md": README, **TEXTS}
        self.files = {**{f"repos/alice/island-hopper/contents/{p}": enc(t) for p, t in island.items()},
                      **{f"repos/alice/apm-marketplace/contents/packages/alice-delivery-pack/{p}": enc(t)
                         for p, t in pack.items()}}
        self.routes = {
            "repos/alice/island-hopper": {"name": "island-hopper"},
            "repos/alice/apm-marketplace/contents/packages": [{"name": "basic-delivery-pack", "type": "dir"},
                                                              {"name": "alice-delivery-pack", "type": "dir"}],
            f"repos/alice/island-hopper/compare/main...headless-{S}": {
                "ahead_by": 4, "files": [], "commits": [{"sha": c["sha"]} for c in COMMITS]},
            f"repos/alice/island-hopper/compare/main...issue-{B}": {
                "ahead_by": 1, "files": [{"filename": "src/App.tsx"}], "commits": [{"sha": "9" * 40}]},
            f"repos/alice/island-hopper/git/trees/headless-{S}": {"tree": [{"path": p, "type": "blob"} for p in TREE]},
            f"repos/alice/island-hopper/git/trees/issue-{B}": {"tree": [{"path": f".verification/issue-{B}/report.md",
                                                                       "type": "blob"}]},
            "repos/alice/apm-marketplace/git/trees/main": {"tree": [
                {"path": f"packages/alice-delivery-pack/{p}", "type": "blob"} for p in FILES]},
            **{f"repos/alice/island-hopper/commits/{c['sha']}": {"files": [{"filename": f} for f in c["files"]]}
               for c in COMMITS},
        }
        self.lists = {
            "repos/alice/island-hopper/branches": [{"name": n} for n in ("main", f"issue-{B}", f"headless-{S}")],
            f"repos/alice/island-hopper/issues/{B}/comments": [
                {"user": {"login": "alice"}, "body": "@carol Should Escape cancel?"},
                {"user": {"login": "carol"}, "body": "Yes"}],
            "repos/bob/island-hopper/issues/12/comments": [{"user": {"login": "alice"}, "body": AUDIT}],
            "repos/calum-tomeny-epam/apm-marketplace/issues": [
                {"title": f"Reflection: alice-delivery-pack v0.3.2 on alice/island-hopper#{S}"}],
        }

    def get(self, path):
        path = path.split("?")[0]
        return self.files.get(path) or self.routes.get(path)

    def paged(self, path):
        return self.lists.get(path.split("?")[0], [])

    def text(self, owner, repo, path, ref):
        import base64
        data = self.files.get(f"repos/{owner}/{repo}/contents/{path}")
        return base64.b64decode(data["content"]).decode() if data else None

    def graphql(self, query, strings=None, numbers=None):
        return {"repository": {"issue": {"lastEditedAt": None}}}


class GatheringTests(unittest.TestCase):
    def test_a_finished_week_3_runs_end_to_end(self):
        issues = {"alice": [{"number": S, "title": "Spec: Reset confirmation", "body": SPEC, "labels": ["grilled"],
                             "comments": 2, "creator": "alice"}]}
        got = cf.check_participant(FakeGitHub(), "alice", TEMPLATE, {"packages": {"basic-delivery-pack"}}, INDEX, issues)
        self.assertEqual((got["spec"], got["bottle"], got["bottle_author"], got["recipient"], got["pack"]),
                         (S, B, "carol", "bob", "alice-delivery-pack"))
        status = statuses(got["checks"])
        for name in ("grill asks the author", "audit", "run.json", "tests-commit", "tests before code",
                     "lock check in the ledger", "test-designer agent", "grill eval table", "Reflection",
                     f"issue-{B} pushed", f"issue-{B}: who answered"):
            self.assertEqual(status[name], "pass", name)
        self.assertEqual(status["NOTES 3A"], "fail")  # the blank template


if __name__ == "__main__":
    unittest.main()
