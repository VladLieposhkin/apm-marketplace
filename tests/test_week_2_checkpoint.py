"""Tests for the pure checks in .claude/skills/week-2-checkpoint/check_forks.py.

Run with: python -m unittest discover -s tests
"""
import importlib.util
import os
import unittest

SCRIPT = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "..", ".claude", "skills", "week-2-checkpoint", "check_forks.py",
)
spec = importlib.util.spec_from_file_location("week_2_checks", SCRIPT)
cf = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cf)

with open(cf.TEMPLATE, encoding="utf-8") as f:
    TEMPLATE = f.read()

SPEC = """# Spec: Reset confirmation

## Why
Resetting by accident loses a trip.

## User story
As an explorer, I want to confirm a reset.

## Example
Press Reset trip, then Cancel: the trip stays.

## Functional requirements
- **FR-1** Reset trip asks first.

## Acceptance criteria
1. **Given** a trip, **when** I press **Reset trip**, **then** I'm asked to confirm.
2. **Given** the question, **when** I press **Cancel**, **then** the trip stays.

## Edge cases
- An empty trip.

## Out of scope
- Undo.

## Needs clarification
- **[NEEDS CLARIFICATION]** Should Escape cancel?
"""

S = 4
FOLDER = f".verification/issue-{S}/"
TREE = [FOLDER + f for f in cf.RUN_FILES] + [
    FOLDER + "screenshots/confirm-desktop.png", FOLDER + "screenshots/confirm-small-screen.png",
    FOLDER + "video/confirm-desktop.webm", f"tests/evidence/issue-{S}.spec.ts",
    "src/App.tsx", "tests/component/Reset.test.tsx",
]
CODE = ["src/App.tsx", "tests/component/Reset.test.tsx", f"tests/evidence/issue-{S}.spec.ts"]
GOOD_COMMITS = [[FOLDER + "plan.md", FOLDER + "tasks.md", FOLDER + "ledger.md"], CODE,
                [FOLDER + "report.md", FOLDER + "verify.log", FOLDER + "ledger.md"]]

REPORT = f"""# Report

- Issue: https://github.com/alice/island-hopper/issues/{S}
- Pack: alice-delivery-pack 0.2.3
- Date: 2026-12-17
- The question was answered by alice on the issue.

| # | Criterion | Result | Evidence type | Evidence |
| --- | --- | --- | --- | --- |
| 1 | Asks first | Met | test, runtime | tests/component/Reset.test.tsx › "asks", screenshots/confirm-desktop.png |
| 2 | Cancel keeps it | Met | test | tests/component/Reset.test.tsx › "cancel" |
"""

LEDGER = """| Time (UTC) | Step | Action | Result |
| --- | --- | --- | --- |
| 14:02 | Start | npm run verify | Passed |
| 14:05 | Ask | Question on Escape | waiting for an answer to "Should Escape cancel?" |
| 09:10 | Resume | Read the answer | Escape cancels |
"""


def statuses(checks):
    return {c["check"]: c["status"] for c in checks}


def issue(body=SPEC, labels=("grilled",), comments=2):
    return {"number": S, "title": "Spec: Reset confirmation", "body": body, "labels": list(labels), "comments": comments}


class SpecTests(unittest.TestCase):
    def test_good_spec_passes(self):
        got = statuses(cf.spec_checks(issue(), True))
        self.assertTrue(all(s == "pass" for s in got.values()), got)

    def test_starter_issue_shape_passes(self):
        got = statuses(cf.spec_checks(issue(SPEC.replace("# Spec", "## Spec")), True))
        self.assertEqual(got["spec parts"], "pass")

    def test_missing_spec_fails(self):
        self.assertEqual(cf.spec_checks(None, False)[0]["status"], "fail")

    def test_missing_parts_and_marker_fail(self):
        body = SPEC.replace("## Out of scope", "## Later").replace("[NEEDS CLARIFICATION]", "")
        got = statuses(cf.spec_checks(issue(body), True))
        self.assertEqual(got["spec parts"], "fail")
        self.assertEqual(got["one [NEEDS CLARIFICATION]"], "fail")

    def test_two_markers_fail(self):
        body = SPEC + "- **[NEEDS CLARIFICATION]** And Enter?\n"
        self.assertEqual(statuses(cf.spec_checks(issue(body), True))["one [NEEDS CLARIFICATION]"], "fail")

    def test_criterion_without_given_then_fails(self):
        body = SPEC.replace("2. **Given** the question, **when** I press **Cancel**, **then** the trip stays.",
                            "2. Cancel keeps the trip.")
        got = cf.spec_checks(issue(body), True)
        row = next(c for c in got if c["check"] == "Given / When / Then")
        self.assertEqual(row["status"], "fail")
        self.assertIn("2", row["detail"])

    def test_ungrilled_unedited_fails(self):
        got = statuses(cf.spec_checks(issue(labels=(), comments=0), False))
        self.assertEqual(got["grilled label"], "fail")
        self.assertEqual(got["grill and fix comments"], "fail")
        self.assertEqual(got["spec edited"], "fail")

    def test_one_comment_warns(self):
        self.assertEqual(statuses(cf.spec_checks(issue(comments=1), True))["grill and fix comments"], "warn")

    def test_bulleted_criteria_count(self):
        body = SPEC.replace("1. **Given** a trip", "- **AC-1** Given a trip") \
                   .replace("2. **Given** the question", "- **AC-2** Given the question")
        row = next(c for c in cf.spec_checks(issue(body), True) if c["check"] == "Given / When / Then")
        self.assertEqual(row["status"], "pass", row["detail"])
        self.assertIn("2 criteria", row["detail"])

    def test_bulleted_criterion_without_then_is_named(self):
        body = SPEC.replace("1. **Given** a trip", "- **AC-1** Given a trip") \
                   .replace("2. **Given** the question, **when** I press **Cancel**, **then** the trip stays.",
                            "- **AC-2** Cancel keeps the trip.")
        row = next(c for c in cf.spec_checks(issue(body), True) if c["check"] == "Given / When / Then")
        self.assertEqual(row["status"], "fail")
        self.assertIn("AC-2", row["detail"])

    def test_indented_proof_notes_are_not_criteria(self):
        body = SPEC.replace("**then** I'm asked to confirm.",
                            "**then** I'm asked to confirm.\n   - Proof note: show the question on screen.")
        row = next(c for c in cf.spec_checks(issue(body), True) if c["check"] == "Given / When / Then")
        self.assertEqual(row["status"], "pass", row["detail"])

    def test_proof_note_bullets_after_numbered_criteria_are_not_criteria(self):
        body = SPEC.replace("## Edge cases", "Proof notes:\n- Show the question on screen.\n\n## Edge cases")
        row = next(c for c in cf.spec_checks(issue(body), True) if c["check"] == "Given / When / Then")
        self.assertEqual(row["status"], "pass", row["detail"])

    def test_pick_spec_skips_the_starter_issue(self):
        issues = [{"number": 1, "title": "Spec: Trip postcard", "labels": [], "body": "# Spec: Trip postcard"},
                  {"number": 2, "title": "🏝️ Trip postcard: send greetings", "labels": [], "body": ""}]
        self.assertEqual(cf.pick_spec(issues), [])

    def test_pick_spec_prefers_grilled(self):
        issues = [{"number": 5, "title": "Spec: B", "labels": []},
                  {"number": 4, "title": "Spec: A", "labels": ["grilled"]},
                  {"number": 1, "title": "Trip postcard", "labels": []}]
        self.assertEqual([i["number"] for i in cf.pick_spec(issues)], [4, 5])


class BranchTests(unittest.TestCase):
    def compare(self, commits=GOOD_COMMITS):
        files = sorted({f for c in commits for f in c})
        return {"ahead_by": len(commits), "files": files, "commit_files": commits}

    def test_complete_run_passes(self):
        got = statuses(cf.branch_checks(S, self.compare(), TREE))
        self.assertTrue(all(s == "pass" for s in got.values()), got)

    def test_missing_branch_fails(self):
        self.assertEqual(statuses(cf.branch_checks(S, None, [])), {f"issue-{S} pushed": "fail"})

    def test_missing_ledger_and_small_screen_fail(self):
        tree = [p for p in TREE if not p.endswith(("ledger.md", "small-screen.png"))]
        got = statuses(cf.branch_checks(S, self.compare(), tree))
        self.assertEqual(got["ledger.md"], "fail")
        self.assertEqual(got["screenshots"], "fail")

    def test_code_after_evidence_fails(self):
        commits = GOOD_COMMITS + [["src/App.tsx"]]
        self.assertEqual(statuses(cf.branch_checks(S, self.compare(commits), TREE))["evidence after code"], "fail")

    def test_evidence_with_code_fails(self):
        commits = [GOOD_COMMITS[0], CODE + [FOLDER + "report.md", FOLDER + "verify.log"]]
        self.assertEqual(cf.commit_order(commits, FOLDER)["status"], "fail")

    def test_walkthrough_only_is_not_a_test(self):
        commits = [[f"tests/evidence/issue-{S}.spec.ts", "src/App.tsx"], [FOLDER + "report.md", FOLDER + "verify.log"]]
        self.assertEqual(statuses(cf.branch_checks(S, self.compare(commits), TREE))["tests changed"], "fail")

    def test_session_export_warns(self):
        got = statuses(cf.branch_checks(S, self.compare(), TREE + [FOLDER + "session.jsonl"]))
        self.assertEqual(got["no agent session"], "warn")


class ReportTests(unittest.TestCase):
    def test_good_report_passes(self):
        got = statuses(cf.report_checks(REPORT, S, TREE))
        self.assertTrue(all(s == "pass" for s in got.values()), got)

    def test_met_without_evidence_fails(self):
        report = REPORT.replace('| test | tests/component/Reset.test.tsx › "cancel" |', "| test |  |")
        self.assertEqual(statuses(cf.report_checks(report, S, TREE))["no Met without evidence"], "fail")

    def test_no_runtime_row_fails(self):
        report = REPORT.replace("test, runtime", "test")
        self.assertEqual(statuses(cf.report_checks(report, S, TREE))["runtime evidence cited"], "fail")

    def test_missing_run_details_fail(self):
        report = REPORT.replace(f"issues/{S}", "issues").replace("2026-12-17", "today")
        got = cf.report_checks(report, S, TREE)
        row = next(c for c in got if c["check"] == "run details")
        self.assertEqual(row["status"], "fail")
        self.assertIn("issue link", row["detail"])
        self.assertIn("date", row["detail"])

    def test_cited_file_missing_warns(self):
        report = REPORT.replace("confirm-desktop.png", "gone.png")
        self.assertEqual(statuses(cf.report_checks(report, S, TREE))["cited files exist"], "warn")

    def test_no_table_fails(self):
        self.assertEqual(statuses(cf.report_checks("# Report\n", S, TREE))["criteria table"], "fail")


class LedgerTests(unittest.TestCase):
    def test_live_ledger_passes(self):
        got = statuses(cf.ledger_checks(LEDGER))
        self.assertTrue(all(s == "pass" for s in got.values()), got)

    def test_one_time_warns(self):
        ledger = LEDGER.replace("14:05", "14:02").replace("09:10", "14:02")
        self.assertEqual(statuses(cf.ledger_checks(ledger))["ledger written as it goes"], "warn")

    def test_no_wait_warns(self):
        ledger = LEDGER.replace("waiting for an answer", "asked")
        self.assertEqual(statuses(cf.ledger_checks(ledger))["stopped for an answer"], "warn")


FIXTURES = """export const test = base.extend<Evidence>({
  shot: async ({ page }, provide, testInfo) => {
    await provide(async (name) => {
      await page.screenshot({ path: name });
    });
  },

  caption: async ({ page }, provide) => {
    await provide(async (text) => {
      await page.evaluate(() => {});
    });
  },
});
"""
CONFIG = "export default defineConfig({\n  workers: 1,\n  use: {},\n});\n"
PACED_FIXTURES = FIXTURES.replace("await page.screenshot({ path: name });",
                                  "await page.waitForTimeout(1500);\n      await page.screenshot({ path: name });") \
                         .replace("await page.evaluate(() => {});",
                                  "await page.evaluate(() => {});\n      await page.waitForTimeout(2000);")
PACED_CONFIG = CONFIG.replace("  use: {},", "  timeout: 120_000,\n  use: { launchOptions: { slowMo: 400 } },")
OK_RUN = [{"name": "npm run verify", "conclusion": "success"}]


class RecorderTests(unittest.TestCase):
    def test_paced_recorder_passes(self):
        got = statuses(cf.recorder_checks({"files": cf.RECORDER}, PACED_FIXTURES, PACED_CONFIG, FIXTURES, CONFIG, OK_RUN))
        self.assertTrue(all(s == "pass" for s in got.values()), got)

    def test_unchanged_recorder_fails(self):
        got = statuses(cf.recorder_checks({"files": []}, FIXTURES, CONFIG, FIXTURES, CONFIG, OK_RUN))
        self.assertEqual(got["recorder fix"], "fail")
        self.assertNotIn("paced actions", got)

    def test_changed_but_unpaced_recorder_warns(self):
        config = CONFIG.replace("workers: 1", "workers: 2")
        got = statuses(cf.recorder_checks({"files": cf.RECORDER[:1]}, FIXTURES, config, FIXTURES, CONFIG, OK_RUN))
        self.assertEqual(got["recorder fix"], "pass")
        self.assertEqual(got["pause in caption()"], "warn")
        self.assertEqual(got["paced actions"], "warn")

    def test_run_on_main_and_failed_ci_fail(self):
        compare = {"files": cf.RECORDER + [".verification/issue-1/report.md"]}
        got = statuses(cf.recorder_checks(compare, PACED_FIXTURES, PACED_CONFIG, FIXTURES, CONFIG,
                                          [{"name": "npm run verify", "conclusion": "failure"}]))
        self.assertEqual(got["island-hopper main has no runs"], "fail")
        self.assertEqual(got["verify on main (CI)"], "fail")

    def test_no_ci_warns(self):
        got = statuses(cf.recorder_checks({"files": cf.RECORDER}, PACED_FIXTURES, PACED_CONFIG, FIXTURES, CONFIG, []))
        self.assertEqual(got["verify on main (CI)"], "warn")


class PackTests(unittest.TestCase):
    FILES = [".apm/skills/deliver-item/SKILL.md", ".apm/skills/deliver-item/report-template.md",
             ".apm/skills/deliver-item/ledger-template.md", ".apm/skills/grill-spec/SKILL.md"]
    APM = "name: alice-delivery-pack\nversion: 0.2.3\nincludes:\n  - .apm/skills/deliver-item/\n  - .apm/skills/grill-spec/\n"
    SKILL = ("Add a ledger row, waiting for an answer. Mark assumption-bound rows. Check with git ls-tree. "
             "Draft the Reflection. Record runtime evidence the way AGENTS.md describes.")
    GRILL = "Ask one question at a time. Edit with gh issue edit on a yes, then add the grilled label."

    def test_good_pack_passes(self):
        got = statuses(cf.pack_checks("alice-delivery-pack", self.APM, self.FILES, self.SKILL, self.GRILL))
        self.assertTrue(all(s == "pass" for s in got.values()), got)

    def test_week_1_pack_fails(self):
        apm = "name: alice-delivery-pack\nversion: 0.1.4\nincludes:\n  - .apm/skills/deliver-item/\n"
        got = statuses(cf.pack_checks("alice-delivery-pack", apm, self.FILES[:1], "", None))
        for name in ("version 0.2.x", "grill-spec in includes", "grill-spec SKILL.md",
                     "report-template.md", "ledger-template.md"):
            self.assertEqual(got[name], "fail", name)
        self.assertEqual(got["deliver-item mentions week 2"], "warn")

    def test_no_pack_fails(self):
        self.assertEqual(cf.pack_checks(None, None, [], None, None)[0]["status"], "fail")


class NotesTests(unittest.TestCase):
    def test_blank_template_fails(self):
        got = statuses(cf.notes_checks(TEMPLATE, TEMPLATE))
        for key in cf.WEEK_2_SECTIONS:
            self.assertEqual(got[f"NOTES {key}"], "fail", key)
        self.assertEqual(got["NOTES 2A spec link"], "fail")
        self.assertEqual(got["NOTES 2D numbers"], "fail")
        self.assertEqual(got["0.2.x change-log rows"], "fail")

    def test_week_1_notes_without_week_2_sections_fail(self):
        notes = TEMPLATE.split("## 2A.")[0]
        self.assertEqual(statuses(cf.notes_checks(notes, TEMPLATE))["NOTES 2A"], "fail")

    def test_filled_notes_pass(self):
        notes = TEMPLATE.replace("- Spec: *(link to the issue in your fork)*",
                                 f"- Spec: https://github.com/alice/island-hopper/issues/{S}")
        notes = notes.replace("- What my week 1 run was missing, or had wrong, against the Required table:",
                              "- What my week 1 run was missing: no ledger.")
        notes = notes.replace("- What I changed in the recorder:", "- What I changed in the recorder: slowMo 400.")
        notes = notes.replace("|  |  |  |\n\n- What did the proof cost", "| 310K | 24m | 2 |\n\n- What did the proof cost")
        notes = notes.replace("| 0.1.0 |  |  |  |", "| 0.1.0 | Restate | A restatement | It did |\n"
                                                     "| 0.2.0 | Live ledger | Rows as it goes | Times differ |")
        got = statuses(cf.notes_checks(notes, TEMPLATE))
        self.assertTrue(all(s == "pass" for s in got.values()), got)


class ReflectionTests(unittest.TestCase):
    def test_matching_title_passes(self):
        titles = [f"Reflection: alice-delivery-pack v0.2.3 on alice/island-hopper#{S}"]
        self.assertEqual(cf.reflection_check(titles, "alice-delivery-pack", "alice", S)["status"], "pass")

    def test_week_1_reflection_fails(self):
        titles = ["Reflection: alice-delivery-pack v0.1.4 on alice/island-hopper#1"]
        self.assertEqual(cf.reflection_check(titles, "alice-delivery-pack", "alice", S)["status"], "fail")

    def test_none_fails(self):
        self.assertEqual(cf.reflection_check([], "alice-delivery-pack", "alice", S)["status"], "fail")


if __name__ == "__main__":
    unittest.main()
