"""Tests for the pure parts of .claude/skills/bottle-draw/draw.py.

Run with: python -m unittest discover -s tests
"""
import importlib.util
import os
import unittest

SCRIPT = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "..", ".claude", "skills", "bottle-draw", "draw.py",
)
spec = importlib.util.spec_from_file_location("bottle_draw", SCRIPT)
bd = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bd)


def issue(number, title="Spec: Reset confirmation", labels=("grilled",), body="## Why\nBecause."):
    return {"number": number, "title": title, "labels": list(labels), "body": body}


class Eligibility(unittest.TestCase):
    def test_grilled_spec_with_its_branch_is_in(self):
        got = bd.eligibility("alice", [issue(7)], {"main", "issue-7"})
        self.assertEqual(got["spec"], 7)
        self.assertEqual(got["title"], "Spec: Reset confirmation")

    def test_no_branch_is_left_out(self):
        got = bd.eligibility("alice", [issue(7)], {"main", "issue-1"})
        self.assertIn("issue-7", got["reason"])

    def test_ungrilled_spec_is_left_out(self):
        got = bd.eligibility("alice", [issue(7, labels=())], {"issue-7"})
        self.assertIn("grilled", got["reason"])

    def test_starter_copy_is_not_a_spec(self):
        got = bd.eligibility("alice", [issue(1, title="Spec: Trip postcard")], {"issue-1"})
        self.assertIn("reason", got)

    def test_newest_grilled_spec_wins(self):
        got = bd.eligibility("alice", [issue(4), issue(9), issue(12, labels=())], {"issue-4", "issue-9"})
        self.assertEqual(got["spec"], 9)


class Draw(unittest.TestCase):
    PEOPLE = ["dan", "Alice", "bob", "carol", "erin"]

    def test_one_chain_through_everyone(self):
        pairs = bd.draw(self.PEOPLE, "reef")
        senders = [s for s, _ in pairs]
        recipients = [r for _, r in pairs]
        self.assertEqual(sorted(senders), sorted(self.PEOPLE))
        self.assertEqual(sorted(recipients), sorted(self.PEOPLE))
        self.assertTrue(all(s != r for s, r in pairs))
        # Follow the chain from the first sender: it visits everyone before it comes back.
        nxt = dict(pairs)
        seen, at = [], senders[0]
        while at not in seen:
            seen.append(at)
            at = nxt[at]
        self.assertEqual(len(seen), len(self.PEOPLE))

    def test_no_pair_swaps_with_each_other(self):
        for seed in range(50):
            pairs = set(bd.draw(self.PEOPLE, seed))
            self.assertFalse(any((r, s) in pairs for s, r in pairs), seed)

    def test_same_seed_same_draw_whatever_the_order(self):
        self.assertEqual(bd.draw(self.PEOPLE, "reef"), bd.draw(list(reversed(self.PEOPLE)), "reef"))

    def test_seeds_differ(self):
        draws = {tuple(bd.draw(self.PEOPLE, seed)) for seed in range(20)}
        self.assertGreater(len(draws), 1)

    def test_two_people_swap(self):
        self.assertEqual(sorted(bd.draw(["a", "b"], 1)), [("a", "b"), ("b", "a")])

    def test_one_person_is_not_a_draw(self):
        with self.assertRaises(ValueError):
            bd.draw(["alice"], 1)


class Body(unittest.TestCase):
    def test_author_line_marker_and_spec(self):
        body = bd.bottle_body("alice", 7, "## Why\nBecause.\n\n")
        lines = body.splitlines()
        self.assertTrue(lines[0].startswith("> **Spec author: @alice**"))
        self.assertIn("alice/island-hopper#7", lines[0])
        self.assertIn("<!-- bottle-draw: from alice/island-hopper#7 -->", body)
        self.assertTrue(body.endswith("## Why\nBecause.\n"))

    def test_already_posted_finds_its_own_copy_only(self):
        issues = [
            {"number": 3, "body": bd.bottle_body("alice", 7, "x")},
            {"number": 4, "body": bd.bottle_body("bob", 7, "x")},
            {"number": 5, "body": None},
        ]
        self.assertEqual(bd.already_posted(issues, "Alice", 7), 3)
        self.assertIsNone(bd.already_posted(issues, "alice", 8))
        self.assertIsNone(bd.already_posted(issues, "carol", 7))


if __name__ == "__main__":
    unittest.main()
