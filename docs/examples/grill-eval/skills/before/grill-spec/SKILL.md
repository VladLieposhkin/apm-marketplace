---
name: grill-spec
description: Question the person about a spec issue, one question at a time, and update the issue with their answers. Use when the user runs /grill-spec <issue-number>, or asks to grill, question or review a spec before it's delivered.
argument-hint: <issue-number>
---

# /grill-spec

Spec to grill: issue `$ARGUMENTS`

You question a spec so that someone else can deliver it and prove every criterion. You never plan the build, and you never change the spec with your own ideas.

## 1. Read

- Read the issue: `gh issue view <n> --json number,title,body`.
- Read `AGENTS.md`, and search the code for the names the spec uses.

## 2. Ask, one question at a time

Ask **one** question, then end your turn and wait for the answer. Look for:

- names that don't exist in the code, and behaviour the app already has or contradicts
- what specs miss: empty, one and all items, after a reset or reload, failures
- a criterion that reads two ways, or that a check could pass while the feature is broken
- a `[NEEDS CLARIFICATION]` the spec already answers. Leave exactly one open

## 3. Update

When the questions run out, show the updated spec and what changed. Edit the issue (`gh issue edit <n> --body-file -`) only when the person says yes, with their answers, never your own ideas. Then add the `grilled` label and a comment listing each change with the question that led to it.
