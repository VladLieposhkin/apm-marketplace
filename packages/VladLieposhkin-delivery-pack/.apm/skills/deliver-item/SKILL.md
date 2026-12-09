---
name: deliver-item
description: Deliver a GitHub issue in this repository from start to finish. Reads the issue, implements it with tests, runs the project's verify command, and saves evidence for each acceptance criterion. Use when the user runs /deliver-item <issue-number>.
argument-hint: <issue-number>
---

# /deliver-item

Issue to deliver: `$ARGUMENTS`

You are delivering one GitHub issue in the current repository. Work through the steps in order. Be honest: never say something passed unless you saw it pass in this session.

## 1. Read the issue

- If no issue number was given, ask for one and stop.
- Read it with `gh issue view <number> --json number,title,body,url`. If `gh` is missing or not signed in, ask the user to paste the issue text.
- After you read the issue, send the user a message with these three parts, as visible text in the chat (not only in your thinking). Send it before your next tool call:
  - **Goal:** the goal of the issue in one sentence.
  - **Requirements:** the requirements, numbered as in the issue.
  - **Acceptance criteria:** the acceptance criteria, numbered as in the issue.
- If the issue has a `[NEEDS CLARIFICATION]` item, or anything you would otherwise have to guess, put your questions at the end of that message and **end your turn**. Don't plan, write files or change code until the user has answered.
- If there are no acceptance criteria, or some can't be checked, say so and ask the user how to proceed before changing anything.

## 2. Check the starting point

- Run `git status`. If there are uncommitted changes, stop and ask the user what to do with them.
- Read the project's stack adapter: the `evidence-adapter` block in `AGENTS.md`. Note its `setup` and `verify` commands. If there's no adapter, ask the user which command verifies the project.
- Run `setup` if the project isn't set up yet (for example, `node_modules` is missing), then `verify`. If it fails before you have changed anything, stop and report it. Don't fix unrelated problems.
- Create a branch: `git switch -c issue-<number>`.

## 3. Implement

- Before you change any code, write `.verification/issue-<number>/plan.md` with:
  - a table with one row per acceptance criterion and the columns **Criterion**, **How it's met**, **Proved by** (the test file and test name, or the runtime evidence) and **Evidence type** (`test`, `runtime` or `static`, as `AGENTS.md` describes)
  - the files you will change, and why
  - the answer to each clarification question, and who gave it
  - the edge cases from the issue, and how each one is covered
- Don't change any code until `plan.md` exists.
- Then write `.verification/issue-<number>/tasks.md`: a short, ordered checklist (`- [ ] …`) of the work in `plan.md`, one small task per line.
- Work through `tasks.md` one task at a time. When a task is done, tick only that task (`- [x] …`), then start the next one.
- Never tick more than one task in a single edit, and never tick a task before it's done. For example, don't tick "write the report" until the report file exists.
- Make the smallest change that meets the acceptance criteria. Follow the existing code style.
- Add tests for every criterion that can be tested automatically, where and how `AGENTS.md` says tests live.
- Don't delete, skip or weaken existing tests.

## 4. Verify

- Create `.verification/issue-<number>/`.
- Run the adapter's `verify` command with its output saved: `<verify> > .verification/issue-<number>/verify.log 2>&1`. Read the result.
- If it fails, fix the problem and run it again. If it still fails after three attempts, stop and report what is failing.

## 5. Write the evidence

Write `.verification/issue-<number>/report.md` with:

- the issue title and link
- a table with one row per acceptance criterion and the columns **Criterion**, **Result**, **Evidence type** and **Evidence**
  - **Result** is `Met`, `Not met` or `Not verified`
  - **Evidence type** is `test`, `runtime` or `static`, as described in `AGENTS.md`
  - `Met` needs evidence from this session, such as a test name and file, or a line from `verify.log`; otherwise use `Not verified`
- the files you changed
- the commands you ran
- anything you couldn't verify, and why

## 6. Commit and report

- Commit the change, the tests and the evidence on the branch with the message `Deliver #<number>: <issue title>`.
- Don't push or open a pull request unless the user asks you to.
- Reply with a short summary, the acceptance-criteria table, and the path to the report.
