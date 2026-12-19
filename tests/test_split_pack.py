"""Tests for the split-pack example: the tests lock (check and hook) and deliver.py's helpers.

They make throwaway git repositories, and never run an agent. Run with: python -m unittest discover -s tests
"""
import importlib.util
import io
import json
import subprocess
import tempfile
import unittest
from contextlib import redirect_stderr
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent / "docs" / "examples" / "split-pack"


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, HERE / file)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


lock = load("check_tests_unchanged", "check_tests_unchanged.py")
deliver = load("deliver", "deliver.py")


def sh(repo, *args):
    subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True)


class TestsLock(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.repo = repo = Path(self.tmp.name)
        sh(repo, "init", "-q", "-b", "main")
        sh(repo, "config", "user.email", "t@example.com")
        sh(repo, "config", "user.name", "t")
        (repo / "src").mkdir()
        (repo / "src" / "app.ts").write_text("export {}\n")
        sh(repo, "add", ".")
        sh(repo, "commit", "-qm", "start")
        sh(repo, "switch", "-qc", "issue-7")
        (repo / "tests").mkdir()
        (repo / "tests" / "reset.test.ts").write_text("test('criterion 1', () => {})\n")
        sh(repo, "add", ".")
        sh(repo, "commit", "-qm", "test: tests for #7")
        sha = subprocess.run(["git", "-C", str(repo), "rev-parse", "HEAD"], capture_output=True, text=True).stdout
        folder = repo / ".verification" / "issue-7"
        folder.mkdir(parents=True)
        (folder / "tests-commit").write_text(sha)

    def tearDown(self):
        self.tmp.cleanup()

    def check(self):
        with redirect_stderr(io.StringIO()):
            return lock.check(self.repo, "7")

    def hook(self, path):
        event = {"tool_name": "Edit", "tool_input": {"file_path": str(path)}, "cwd": str(self.repo)}
        with redirect_stderr(io.StringIO()) as err:
            return lock.hook(event), err.getvalue()

    def test_unchanged_tests_pass(self):
        (self.repo / "src" / "app.ts").write_text("export const reset = () => []\n")
        self.assertEqual(self.check(), 0)

    def test_an_uncommitted_edit_fails(self):
        (self.repo / "tests" / "reset.test.ts").write_text("test.skip('criterion 1', () => {})\n")
        self.assertEqual(self.check(), 1)

    def test_a_committed_edit_fails(self):
        (self.repo / "tests" / "reset.test.ts").write_text("test('criterion 1', () => { expect(1).toBe(1) })\n")
        sh(self.repo, "commit", "-qam", "weaken")
        self.assertEqual(self.check(), 1)

    def test_a_deleted_test_fails(self):
        (self.repo / "tests" / "reset.test.ts").unlink()
        self.assertEqual(self.check(), 1)

    def test_no_lock_yet_fails_the_check(self):
        (self.repo / ".verification" / "issue-7" / "tests-commit").unlink()
        self.assertEqual(self.check(), 1)

    def test_hook_blocks_a_locked_test_by_absolute_or_relative_path(self):
        code, err = self.hook(self.repo / "tests" / "reset.test.ts")
        self.assertEqual(code, 2)
        self.assertIn("locked test", err)
        self.assertEqual(self.hook("tests/reset.test.ts")[0], 2)

    def test_hook_allows_code_and_new_tests(self):
        self.assertEqual(self.hook(self.repo / "src" / "app.ts")[0], 0)
        self.assertEqual(self.hook(self.repo / "tests" / "extra.test.ts")[0], 0)

    def test_hook_does_nothing_off_an_issue_branch(self):
        sh(self.repo, "switch", "-q", "main")
        self.assertEqual(self.hook(self.repo / "tests" / "reset.test.ts")[0], 0)


class DeliverHelpers(unittest.TestCase):
    def test_adapter_reads_island_hoppers_block(self):
        md = "x\n\n```yaml evidence-adapter\nstack: frontend\nsetup: npm ci\nverify: npm run verify\n```\n"
        self.assertEqual(deliver.adapter(md)["verify"], "npm run verify")
        self.assertEqual(deliver.adapter("```evidence-adapter\nverify: make check\n```")["verify"], "make check")
        self.assertEqual(deliver.adapter("no block"), {})

    def test_every_agent_names_a_model_and_its_tools(self):
        models = {}
        for name in ("test-designer", "implementer", "reporter"):
            front, body = deliver.agent(name)
            self.assertTrue(body.startswith("#"), name)
            self.assertIn("Read", front["tools"], name)
            models[name] = front["model"]
        self.assertEqual(models, {"test-designer": "sonnet", "implementer": "opus", "reporter": "haiku"})
        self.assertNotIn("Bash", deliver.agent("test-designer")[0]["tools"])

    def test_usage_line(self):
        data = {"num_turns": 9, "total_cost_usd": 0.4, "usage": {"input_tokens": 1000, "output_tokens": 2000,
                                                                 "cache_read_input_tokens": 40000}}
        self.assertEqual(deliver.usage(data), "9 turns, 43k tokens, $0.40")


if __name__ == "__main__":
    unittest.main()
