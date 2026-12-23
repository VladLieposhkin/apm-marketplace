# Writing your pack

How to write instructions a coding agent actually follows. Read this before you change your pack in week 1, and come back to it whenever a change doesn't do what you expected.

## Change one thing at a time

Two runs of the same pack on the same issue never come out exactly the same. If you change five things and run once, you can't tell which change did what, or whether anything changed at all. So work like an experiment:

1. **Change one thing** in your `SKILL.md`. After your first change (`0.1.0`), bump the patch version in your pack's `apm.yml`, so each change-log row names the version it ran.
2. **Reinstall** from your folder: `apm install ../apm-marketplace/packages/<github-user>-delivery-pack --target claude`.
3. **Start a new session.** Claude Code loads skills when a session starts, so a running session keeps the old version.
4. **Run it.** Delete or rename the last run's `issue-<n>` branch first.
5. **Write it down** in the change log in your `NOTES.md`: what you changed, what you expected, and what happened.

Check what happened in the session itself, not in the agent's closing summary. The summary is a claim like any other.

## Write steps, not advice

The agent follows numbered steps far more reliably than paragraphs of advice.

| Instead of | Write |
| --- | --- |
| "Plan carefully before coding." | "Write `plan.md` with one row per acceptance criterion. Don't change any code until it exists." |
| "Make sure the tests are good." | "For each criterion, name the test that proves it: its file and its name." |
| "Be careful with failures." | "If `verify` fails three times, stop and report what is failing." |

- **Make each step checkable.** You should be able to look at the run and say whether the step happened: a file exists, a question was asked, a command ran.
- **Say what to do when something goes wrong.** Otherwise the agent improvises.
- **Keep it short.** Every line of your skill is read on every run, and costs tokens. Cut anything the agent already does well without being told.

## Asking means stopping

The hardest instruction to get right is "ask". Agents tend to ask a question and then carry on in the same turn, answering it themselves. To make your pack wait, say so in as many words:

```markdown
## 1. Understand the spec

- Restate the goal of the issue in one sentence.
- List the requirements and the acceptance criteria, numbered as in the issue.
- If the issue has a `[NEEDS CLARIFICATION]` item, or anything you would otherwise have to guess, ask about it and **end your turn**. Don't plan, write files or change code until the user has answered.
```

**Check it worked:** in the run, the agent's message ends with the question, and nothing happens until you answer. If it asked and then carried on, the rule isn't firm enough yet.

## What a good plan contains

The issue asks for `plan.md` and `tasks.md` in `.verification/issue-<n>/`. A good plan is short and specific. It has:

- **Every acceptance criterion**, with how it will be met, the test that will prove it (file and name), and the evidence type from `AGENTS.md`: test, runtime observation or static check.
- **The files that will change**, and why each one.
- **The answer to the clarification question**, and who gave it.
- **The risks and edge cases** the spec mentions, and how each one is covered.

It doesn't restate the spec at length, describe the app, or promise to "follow best practices".

A table works well for the criteria. For example:

| Criterion | How it's met | Proved by | Evidence type |
| --- | --- | --- | --- |
| 2. The postcard text | A function that builds the text from the trip | A unit test that checks the example postcard, line by line | test |
| 6. Usable at 320 px | The postcard wraps long routes | A screenshot at 320 px wide | runtime |

`tasks.md` is a short, ordered checklist, ticked off as the agent goes. Each task should be small enough that you can tell whether it's done.

## Keep the project out of your pack

Your pack says **what** to do and what proof to leave. The project's `AGENTS.md` says **how** to do it there. So your pack says "run the project's verify command", never `npm run verify`, and "put tests where `AGENTS.md` says", never `tests/unit/`.

That's what lets the same pack work on the mystery issue in week 4, and on any other project with an `AGENTS.md`.
