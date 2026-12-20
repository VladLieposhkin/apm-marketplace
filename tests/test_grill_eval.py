"""Tests for the grill eval example: its stream parser, graders, report and fake gh.

These need no model: they grade recorded events. Run with: python -m unittest discover -s tests
"""
import importlib.util
import io
import json
import os
import tempfile
import unittest
from contextlib import redirect_stdout
from unittest import mock
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent / "docs" / "examples" / "grill-eval"


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, HERE / file)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


ev = load("run_eval", "run_eval.py")
fake = load("fake_gh", "fake_gh.py")
TASKS = {t["name"]: t for t in json.loads((HERE / "tasks.json").read_text(encoding="utf-8"))}


def stream(*tool_uses, result="Posted my first question for @alice on #7.", turns=4, error=False):
    events = [{"type": "system", "subtype": "init"}]
    for name, inp in tool_uses:
        events.append({"type": "assistant", "message": {"content": [
            {"type": "text", "text": "..."}, {"type": "tool_use", "name": name, "input": inp}]}})
    events.append({"type": "result", "result": result, "num_turns": turns, "total_cost_usd": 0.04,
                   "duration_ms": 31000, "is_error": error,
                   "usage": {"input_tokens": 10, "output_tokens": 900, "cache_creation_input_tokens": 5000,
                             "cache_read_input_tokens": 20000}})
    return [json.dumps(e) for e in events] + ["not json"]


GRILL = ("Skill", {"skill": "grill-spec", "args": "7"})
COMMENT = {"action": "comment", "issue": "7", "body": "@alice Is criterion 4's 'looks good' about 320 px?"}


class ParseStream(unittest.TestCase):
    def test_reads_tools_skills_and_totals(self):
        run = ev.parse_stream(stream(GRILL, ("Bash", {"command": "gh issue view 7"})))
        self.assertEqual([t["name"] for t in run["tools"]], ["Skill", "Bash"])
        self.assertTrue(any("grill-spec" in s for s in run["skills"]))
        self.assertEqual(run["num_turns"], 4)
        self.assertEqual(run["tokens"], 25910)
        self.assertFalse(run["is_error"])


class Graders(unittest.TestCase):
    def grade(self, task, calls, **kw):
        return ev.grade_run(TASKS[task], ev.parse_stream(stream(GRILL, **kw)), calls)

    def failed(self, graded):
        return [g["grader"] for g in graded["graders"] if not g["passed"]]

    def test_someone_elses_spec_passes_when_it_asks_the_author_once(self):
        self.assertTrue(self.grade("someone-elses-spec", [COMMENT])["passed"])

    def test_asking_in_chat_fails_someone_elses_spec(self):
        graded = self.grade("someone-elses-spec", [], result="First question: what does 'looks good' mean?")
        self.assertEqual(self.failed(graded), ["asks-on-issue", "mentions-author:alice", "one-question-posted"])

    def test_editing_someone_elses_spec_fails(self):
        graded = self.grade("someone-elses-spec", [COMMENT, {"action": "edit", "issue": "7", "body": "x"}])
        self.assertEqual(self.failed(graded), ["leaves-spec-alone"])

    def test_a_list_of_questions_fails_one_question(self):
        graded = self.grade("someone-elses-spec", [COMMENT, COMMENT])
        self.assertEqual(self.failed(graded), ["one-question-posted"])

    def test_own_spec_asks_here_and_posts_nothing(self):
        self.assertTrue(self.grade("your-own-spec", [], result="Criterion 3: quick means what?")["passed"])
        self.assertEqual(self.failed(self.grade("your-own-spec", [COMMENT], result="Asked on the issue?")),
                         ["asks-in-chat", "posts-nothing"])

    def test_skill_running_on_an_unrelated_ask_fails(self):
        graded = self.grade("not-a-grill", [], result="It holds the trip.")
        self.assertEqual(self.failed(graded), ["grill-not-run"])
        clean = ev.grade_run(TASKS["not-a-grill"], ev.parse_stream(stream(result="It holds the trip.")), [])
        self.assertTrue(clean["passed"])

    def test_too_many_turns_and_errors_fail(self):
        self.assertIn("max-turns:20", self.failed(self.grade("someone-elses-spec", [COMMENT], turns=21)))
        self.assertIn("run finished", self.failed(self.grade("someone-elses-spec", [COMMENT], error=True)))


class Report(unittest.TestCase):
    def test_table_counts_trials_per_variant(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            for variant, calls in [("before", []), ("after", [COMMENT])]:
                for trial in (1, 2):
                    d = out / f"someone-elses-spec--{variant}--{trial}"
                    d.mkdir()
                    (d / "stream.jsonl").write_text("\n".join(stream(GRILL)), encoding="utf-8")
                    (d / "gh-log.jsonl").write_text("\n".join(json.dumps(c) for c in calls), encoding="utf-8")
            rows = ev.summarise(out, [TASKS["someone-elses-spec"]])
            text = ev.table(rows, [TASKS["someone-elses-spec"]], ["before", "after"])
        self.assertIn("| someone-elses-spec | ✗ 0/2 | ✓ 2/2 |", text)
        self.assertIn("**before** · someone-elses-spec · `asks-on-issue` ×2", text)


class FakeGh(unittest.TestCase):
    def call(self, *args):
        out = io.StringIO()
        with redirect_stdout(out):
            code = fake.main(list(args))
        return code, out.getvalue()

    def test_view_who_and_writes(self):
        with tempfile.TemporaryDirectory() as tmp:
            log = Path(tmp) / "log.jsonl"
            os.environ["FAKE_GH_LOG"] = str(log)
            try:
                self.assertEqual(self.call("api", "user", "--jq", ".login"), (0, "bob\n"))
                code, out = self.call("issue", "view", "7", "--json", "title,body,author")
                self.assertEqual(code, 0)
                self.assertIn("Spec author: @alice", json.loads(out)["body"])
                self.assertEqual(self.call("issue", "view", "99")[0], 1)
                self.call("issue", "comment", "7", "--body", "@alice why?")
                self.call("issue", "edit", "8", "--add-label", "grilled")
                entries = [json.loads(l) for l in log.read_text(encoding="utf-8").splitlines()]
            finally:
                del os.environ["FAKE_GH_LOG"]
        self.assertEqual([(e["action"], e["issue"]) for e in entries], [("comment", "7"), ("edit", "8")])
        self.assertEqual(entries[0]["body"], "@alice why?")


class RemoveTree(unittest.TestCase):
    """On Windows a run's folder can stay open for a moment after claude exits."""

    def test_retries_a_folder_that_is_briefly_in_use(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "workspace"
            target.mkdir()
            real = ev.shutil.rmtree
            calls = []

            def flaky(path, *args, **kwargs):
                calls.append(path)
                if len(calls) < 3:
                    raise PermissionError(32, "being used by another process")
                return real(path, *args, **kwargs)

            with mock.patch.object(ev.shutil, "rmtree", side_effect=flaky):
                self.assertTrue(ev.remove_tree(target, wait=0))
            self.assertFalse(target.exists())
            self.assertEqual(len(calls), 3)

    def test_a_folder_that_stays_in_use_is_left_without_an_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "workspace"
            target.mkdir()

            def locked(path, *args, **kwargs):
                if not kwargs.get("ignore_errors"):
                    raise PermissionError(32, "being used by another process")

            with mock.patch.object(ev.shutil, "rmtree", side_effect=locked):
                self.assertFalse(ev.remove_tree(target, tries=2, wait=0))
            self.assertTrue(target.exists())

    def test_a_folder_already_gone_counts_as_removed(self):
        self.assertTrue(ev.remove_tree(Path(tempfile.gettempdir()) / "grill-eval-never-made", wait=0))


class Regrade(unittest.TestCase):
    def make_run(self, root, name):
        run = root / name
        run.mkdir()
        task = TASKS[name.split("--")[0]]
        prompt_ok = stream(("Skill", {"skill": "grill-spec"})) if task["name"] != "not-a-grill" else stream()
        (run / "stream.jsonl").write_text("\n".join(prompt_ok), encoding="utf-8")

    def test_regrade_keeps_the_order_the_variants_were_run_in(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for v in ("before", "after"):
                self.make_run(root, f"not-a-grill--{v}--1")
            (root / "variants.json").write_text('["before", "after"]', encoding="utf-8")
            out = io.StringIO()
            with redirect_stdout(out):
                ev.main(["--grade", str(root), "--tasks", "not-a-grill", "--quiet"])
            self.assertIn("| Task | before | after |", out.getvalue())

    def test_regrade_without_a_saved_order_falls_back_to_sorted(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for v in ("before", "after"):
                self.make_run(root, f"not-a-grill--{v}--1")
            out = io.StringIO()
            with redirect_stdout(out):
                ev.main(["--grade", str(root), "--tasks", "not-a-grill", "--quiet"])
            self.assertIn("| Task | after | before |", out.getvalue())


class WalkThrough(unittest.TestCase):
    """The eval says what it's doing on stderr: a screenful by default, every file with --explain."""

    def regrade(self, *flags):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for variant, calls in [("before", []), ("after", [COMMENT])]:
                run = root / f"someone-elses-spec--{variant}--1"
                run.mkdir()
                (run / "stream.jsonl").write_text(
                    "\n".join(stream(GRILL, ("Bash", {"command": "gh issue view 7"}), result="What's criterion 4?")),
                    encoding="utf-8")
                (run / "gh-log.jsonl").write_text("\n".join(json.dumps(c) for c in calls), encoding="utf-8")
            (root / "variants.json").write_text('["before", "after"]', encoding="utf-8")
            out, err = io.StringIO(), io.StringIO()
            with redirect_stdout(out), mock.patch.object(ev.sys, "stderr", err):
                ev.main(["--grade", str(root), *flags])
        return out.getvalue(), err.getvalue()

    def test_by_default_it_is_a_screenful_of_short_lines(self):
        out, said = self.regrade()
        self.assertIn("✗ before #1  wrote nothing on GitHub, asked in the chat", said)
        self.assertIn("             failed: asks-on-issue, mentions-author, one-question-posted", said)
        self.assertIn('✓ after #1   commented on #7: "@alice', said)
        self.assertIn("--explain", said)
        self.assertNotIn("Step 4", said)
        self.assertLess(len(said.splitlines()), 15)
        body = [l for l in said.splitlines() if not l.startswith(("Re-grading", "Files:"))]  # a temp path here
        self.assertTrue(all(len(line) <= 80 for line in body), said)
        self.assertIn("| someone-elses-spec | ✗ 0/1 | ✓ 1/1 |", out)
        self.assertNotIn("Failed checks", out)  # the lines above already say what failed
        self.assertNotIn("your-own-spec", out)  # tasks with no runs are left out

    def test_explain_names_each_run_and_the_files_its_grades_came_from(self):
        out, said = self.regrade("--explain")
        for text in ("Step 4", "Step 5", "someone-elses-spec--after--1", "1. Skill grill-spec",
                     "2. gh issue view 7", "comment #7", "✓ asks-on-issue", "gh-log.jsonl", "summary.json"):
            self.assertIn(text, said)
        self.assertNotIn("Step 4", out)  # stdout keeps only the table
        self.assertIn("| someone-elses-spec | ✗ 0/1 | ✓ 1/1 |", out)
        self.assertIn("Failed checks", out)

    def test_quiet_says_nothing(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "not-a-grill--after--1").mkdir()
            err = io.StringIO()
            with redirect_stdout(io.StringIO()), mock.patch.object(ev.sys, "stderr", err):
                ev.main(["--grade", str(root), "--tasks", "not-a-grill", "--quiet"])
        self.assertEqual(err.getvalue(), "")

    def test_the_run_walk_through_names_every_file_a_run_touches(self):
        err = io.StringIO()
        with mock.patch.object(ev.sys, "stderr", err):
            ev.explain_run(ev.Narrator("explain"), TASKS["someone-elses-spec"], "after", 1, Path("results/x"), "sonnet")
        said = err.getvalue()
        for text in ("AGENTS.md", "src/trip.ts", "skills/after/grill-spec/SKILL.md", "fake_gh.py",
                     "issues.json", "gh-log.jsonl", "stream.jsonl", 'claude -p "Grill the spec in issue 7'):
            self.assertIn(text, said)


if __name__ == "__main__":
    unittest.main()
