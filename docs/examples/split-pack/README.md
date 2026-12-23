# Example: a pack split into agents, with code between the steps

The basic pack is one `SKILL.md`. Every step is prose: read the issue, write tests first, implement, verify, report. One agent does them all in one context, and we hope it follows them in order. Nothing stops it writing the code first, or editing a test until it passes.

This example splits the delivery into agents that each do one job, with their own context and model. A script runs them in order, and code checks each step before the next starts. It's deliberately small, a starting point for your own pack. A production pack takes the same idea further, with more agents and a hook on every stage.

```text
 deliver.py (code)          agents (judgement)                   gates (code)
 ──────────────────         ──────────────────────────────────   ─────────────────────────────────
 1 start             ───►                                         clean tree, verify passes, branch
 2 test design       ───►   test-designer · sonnet                verify now FAILS (red)
                            sees issue.md, AGENTS.md, tests/
                            no src/: the code isn't there
 3 lock              ───►                                         tests committed, sha recorded
 4 implement         ───►   implementer · opus                    tests unchanged, verify passes
                            a hook blocks edits to locked tests   (up to 3 rounds)
 5 report            ───►   reporter · haiku                      report.md exists
                            reads the evidence files only
 6 evidence          ───►                                         every file committed
```

## What's deterministic, and why

| Rule | In the basic pack | Here |
| --- | --- | --- |
| Tests before code | "Write the tests first" in the prompt | The script runs the test designer first. There's no other order |
| Tests check the issue, not the code | Hope | The test designer runs in a folder with no `src/`. It can't copy the code's assumptions because it can't read them |
| The tests fail before the change | Hope | `verify` must fail after the tests are added, or the run stops: a test that passes already tests nothing new |
| Nobody weakens a test | "Don't weaken tests" | The tests are committed alone, and `check_tests_unchanged.py` fails the run if any of them changes. A hook blocks the edit before it happens |
| `verify` passed | The agent says so | The script runs `verify` and reads the exit code |
| The ledger is written as it goes | "Append a row per step" | The script writes each row when its stage ends |
| Every evidence file is committed | "Check with `git ls-tree`" | The script checks `git ls-tree`, and stops if a file is missing |

The agents still do what needs judgement: which tests the issue needs, how to build it, and how to describe the result.

## Different models for different jobs

Each agent file names its model. Choose by how hard the job is:

- **test-designer** (`sonnet`): reads a spec carefully, and writes tests from it.
- **implementer** (`opus`): the hardest job: design, code and debugging.
- **reporter** (`haiku`): copies facts from files into a table. A small model is enough, and costs a fraction.

Override them with `--models sonnet sonnet haiku`. Each agent's tokens and cost are saved in `.verification/issue-<n>/runs/`, so you can compare.

## Files

| File | What it is |
| --- | --- |
| `deliver.py` | The stages and the gates. Each agent runs headless: `claude -p --output-format json` |
| `agents/*.md` | One file per agent: its model, its tools, and its instructions |
| `check_tests_unchanged.py` | The tests lock: a check (`<n>`) and a Claude Code PreToolUse hook (`--hook`) |

## Try it

From your island-hopper fork's root, on a clean `main`, with `claude` and `gh` signed in:

```sh
python ../apm-marketplace/docs/examples/split-pack/deliver.py <n>
```

Then read the ledger and `runs/`. The run stops at the first gate that fails, and says why.

## Make it yours

- **Use the lock without the script.** Add the hook to your pack (`.apm/hooks/`), and have your `deliver-item` skill write `tests-commit` after it commits the tests. The hook stops the agent's edit tools, and the check catches what the hook can't, such as a `sed -i` in a shell command.
- **Add a reviewer.** An agent that reads only the diff and `report.md`, and challenges every `Met`.
- **Ask about `[NEEDS CLARIFICATION]`.** This example doesn't stop to ask. Add a stage before test design that stops the run when the issue has an open question, as your pack does.
