"""Tests for the pure checks in .claude/skills/week-1-checkpoint/check_forks.py.

Run with: python -m unittest discover -s tests
"""
import importlib.util
import os
import unittest

SCRIPT = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "..", ".claude", "skills", "week-1-checkpoint", "check_forks.py",
)
spec = importlib.util.spec_from_file_location("check_forks", SCRIPT)
cf = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cf)

with open(cf.TEMPLATE, encoding="utf-8") as f:
    TEMPLATE = f.read()

RUN_FILES = [
    ".verification/issue-1/plan.md", ".verification/issue-1/tasks.md",
    ".verification/issue-1/report.md", "src/App.tsx", "tests/unit/postcard.test.ts",
]


def statuses(checks):
    return {c["check"]: c["status"] for c in checks}


def compare(files, commit_files=None):
    return {"ahead_by": 1, "files": files, "commits": ["x"], "commit_files": commit_files or [files]}


class RunBranchTests(unittest.TestCase):
    def test_missing_branch_fails(self):
        self.assertEqual(statuses(cf.check_run_branch("plain-prompt", None, [])),
                         {"plain-prompt pushed": "fail"})

    def test_branch_with_no_commits_fails(self):
        got = statuses(cf.check_run_branch("baseline-basic", {"ahead_by": 0, "files": [], "commits": []}, []))
        self.assertEqual(got["baseline-basic has the run"], "fail")

    def test_complete_own_pack_run(self):
        got = statuses(cf.check_run_branch("own-pack-run-1", compare(RUN_FILES), RUN_FILES))
        for name in ("own-pack-run-1 code", "own-pack-run-1 tests",
                     "own-pack-run-1 plan.md", "own-pack-run-1 tasks.md"):
            self.assertEqual(got[name], "pass", name)
        self.assertEqual(got["plan before code (git)"], "warn")

    def test_missing_tasks_fails(self):
        files = [f for f in RUN_FILES if not f.endswith("tasks.md")]
        got = statuses(cf.check_run_branch("own-pack-run-1", compare(files), files))
        self.assertEqual(got["own-pack-run-1 tasks.md"], "fail")

    def test_baseline_needs_report(self):
        files = [f for f in RUN_FILES if not f.endswith("report.md")]
        got = statuses(cf.check_run_branch("baseline-basic", compare(files), files))
        self.assertEqual(got["baseline-basic report.md"], "fail")

    def test_plain_prompt_with_evidence_warns(self):
        got = statuses(cf.check_run_branch("plain-prompt", compare(RUN_FILES), RUN_FILES))
        self.assertEqual(got["plain-prompt committed"], "pass")
        self.assertEqual(got["plain-prompt is a plain run"], "warn")


class PlanOrderTests(unittest.TestCase):
    folder = ".verification/issue-1/"

    def test_plan_first_passes(self):
        got = cf.plan_order([[self.folder + "plan.md"], ["src/App.tsx"]], self.folder)
        self.assertEqual(got["status"], "pass")

    def test_code_first_fails(self):
        got = cf.plan_order([["src/App.tsx"], [self.folder + "plan.md"]], self.folder)
        self.assertEqual(got["status"], "fail")


class MainTests(unittest.TestCase):
    def test_run_merged_into_main_fails(self):
        self.assertEqual(cf.main_untouched(compare(RUN_FILES))["status"], "fail")

    def test_clean_main_passes(self):
        self.assertEqual(cf.main_untouched({"ahead_by": 0, "files": []})["status"], "pass")


class PlanCompareTests(unittest.TestCase):
    def test_identical_plans_warn(self):
        self.assertEqual(cf.compare_plans("a\n", "a")["status"], "warn")

    def test_different_plans_pass(self):
        self.assertEqual(cf.compare_plans("a", "b")["status"], "pass")


class NotesTests(unittest.TestCase):
    def test_blank_template_fails_every_section(self):
        got = statuses(cf.notes_checks(TEMPLATE, TEMPLATE))
        for key in cf.WEEK_1_SECTIONS:
            self.assertEqual(got[f"NOTES {key}"], "fail", key)
        self.assertEqual(got["NOTES A numbers"], "fail")
        self.assertEqual(got["change log rows"], "fail")

    def test_filled_notes_pass(self):
        notes = TEMPLATE
        notes = notes.replace("Tokens (`/usage`): · Time: · Times I stepped in:",
                              "Tokens (`/usage`): 80K · Time: 13m · Times I stepped in: 2\n- It read the issue.", 1)
        notes = notes.replace("Tokens: · Time: · Times I stepped in:",
                              "Tokens: 40K · Time: 3m · Times I stepped in: 1\n- It added tests.", 1)
        notes = notes.replace("|  |  |  |\n|  |  |  |", "| AC1 | Yes | Removed the button; a test failed |")
        notes = notes.replace(
            "| 0.1.0 |  |  |  |",
            "| 0.1.0 | Restate | A restatement | It did |\n"
            "| 0.1.1 | Ask | It asks | It asked |\n"
            "| 0.1.2 | Plan | plan.md | Written first |")
        notes = notes.replace("- What differed between the two plans, and what rule would stop it?",
                              "- What differed between the two plans, and what rule would stop it?\n"
                              "- Run 2 had no test for AC3.")
        got = statuses(cf.notes_checks(notes, TEMPLATE))
        self.assertTrue(all(s == "pass" for s in got.values()), got)

    def test_reworded_numbers_and_rows_without_outer_pipes_count(self):
        notes = TEMPLATE.replace(
            "Tokens (`/usage`): · Time: · Times I stepped in:",
            "- Run metrics: 3,388,140 input tokens; 4 min 54 sec.", 1)
        notes = notes.replace(
            "| 0.1.0 |  |  |  |",
            "| 0.1.0 | Restate | A restatement | It did |\n"
            "0.1.1 | Ask | It asks | It asked |\n"
            "0.1.2 | Plan | plan.md | Written first")
        got = statuses(cf.notes_checks(notes, TEMPLATE))
        self.assertEqual(got["NOTES A numbers"], "pass")
        self.assertEqual(got["change log rows"], "pass")

    def test_missing_notes_fails(self):
        self.assertEqual(cf.notes_checks(None, TEMPLATE)[0]["status"], "fail")


class PackTests(unittest.TestCase):
    def test_no_pack_fails(self):
        self.assertEqual(cf.pack_checks([], None, None)[0]["status"], "fail")

    def test_good_pack(self):
        got = statuses(cf.pack_checks(
            ["alice-delivery-pack"],
            "name: alice-delivery-pack\nversion: 0.1.3\n",
            "Ask about [NEEDS CLARIFICATION] and end the turn. Write plan.md, then tasks.md.",
        ))
        self.assertTrue(all(s == "pass" for s in got.values()), got)

    def test_name_mismatch_fails(self):
        got = statuses(cf.pack_checks(["alice-delivery-pack"], "name: basic-delivery-pack\nversion: 0.1.0\n", ""))
        self.assertEqual(got["apm.yml name"], "fail")
        self.assertEqual(got["SKILL.md mentions ask and plan"], "warn")


if __name__ == "__main__":
    unittest.main()
