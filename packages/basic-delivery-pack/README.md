# basic-delivery-pack

A deliberately simple `/deliver-item` skill for the Cyprus AI Upskilling Program - Agentic Software Delivery. Use it to see how a pack works, then copy it and make it better.

## What it does

`/deliver-item <issue-number>` asks the agent to:

1. Read the GitHub issue and list its acceptance criteria.
2. Read the project's stack adapter (`AGENTS.md`), and check that the repository is clean and its verify command passes before changing anything.
3. Implement the issue on a new branch, with tests.
4. Run the verify command and save the output.
5. Write `.verification/issue-<number>/report.md`, with one row per acceptance criterion, its evidence type (test, runtime or static) and the evidence.
6. Commit everything. It doesn't push.

All of it is in one file: [`.apm/skills/deliver-item/SKILL.md`](.apm/skills/deliver-item/SKILL.md).

## Install

In your island-hopper fork:

```sh
apm marketplace add calum-tomeny-epam/apm-marketplace --name apm-marketplace
apm install basic-delivery-pack@apm-marketplace --target claude
```

Then start Claude Code and run `/deliver-item <issue-number>`.

## What it needs

- The `gh` CLI, signed in, so it can read the issue. Without it, the skill asks you to paste the issue text.
- A repository with an `AGENTS.md` stack adapter, such as island-hopper, and the toolchain it names (for island-hopper, Node.js and the Playwright browser).
- Permission to run `git`, `gh` and the project's commands (`npm` for island-hopper), and to edit files in the repository.

## Known limits

It's basic on purpose, and it does **not** meet all the [required evidence](../../docs/improving-your-pack.md#required-the-evidence-every-pack-must-leave). It writes `report.md` and `verify.log`, but:

- the report has no run details beyond the issue link (pack name and version, date)
- there's no ledger or runtime evidence (screenshots and video)
- it doesn't check that the evidence was committed
- it doesn't raise a Reflection issue

Adding those is the first step for your own pack. After that, try the [stretch goals](../../docs/improving-your-pack.md#stretch-goals).
