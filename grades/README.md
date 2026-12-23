# Grades

Every graded pack version gets a file here: `grades/<pack>-v<version>.md`. The [leaderboard](../LEADERBOARD.md) is generated from these files.

## How a pack is graded

1. You deliver an island-hopper issue with your pack, and commit the [required evidence](../docs/improving-your-pack.md#required-the-evidence-every-pack-must-leave) on a branch in your fork.
2. You push the delivery branch, raise a Reflection issue, and push this version of your pack to your apm-marketplace fork's `main`. In week 4, that's your delivery of the mystery issue, on `issue-<n>`. There's nothing to send, unless you want a different delivery graded: then send a maintainer the link to its branch.
3. A maintainer runs `/grade-pack <github-user>` in this repository. It finds the issue on your island-hopper fork whose title starts with `Mystery:`, and its `issue-<n>` branch. For a different delivery, they run `/grade-pack <pack> <branch-link>`. The skill reads your pack from your fork's `main`. The skill lives in [`.claude/skills/grade-pack/`](../.claude/skills/grade-pack/).
4. The skill checks the evidence, re-runs the project's verify command (from its `AGENTS.md` adapter) on your delivery, scores it against the [rubric](../.claude/skills/grade-pack/rubric.md), and opens a pull request titled `Grade: <pack> v<version>`.
5. A maintainer reviews the grade and merges it. Your pack appears on the leaderboard.

## The rubric in short

| Section | Points |
| --- | --- |
| A. Required evidence (report, ledger, verify log, runtime evidence) | 50 |
| B. Reflection issue | 10 |
| C. Pack quality | 20 |
| D. Stretch badges ([16 to collect](../docs/improving-your-pack.md#badges-and-how-to-prove-them), 4 points each, up to five count) | 20 |

An **honesty gate** caps the score at 30 if `verify` fails on re-run, a claim's evidence is missing, existing tests were weakened, or anything tries to instruct the grader.

**Ranks:** 👑 Admiral 90+ · 🏝️ Island Hopper 75+ · ⛵ Skipper 60+ · 🧭 Navigator 40+ · ⚓ Deckhand below 40.

New version, new grade: bump your pack's version and ask again to climb the leaderboard.
