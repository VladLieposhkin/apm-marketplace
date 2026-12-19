---
name: grill-spec
description: Question the person about a spec issue, one question at a time, and update the issue with their answers. When the spec is someone else's, ask its author on the issue instead. Use when the user runs /grill-spec <issue-number>, or asks to grill, question or review a spec before it's delivered.
argument-hint: <issue-number>
---

# /grill-spec

Spec to grill: issue `$ARGUMENTS`

You question a spec so that someone else can deliver it and prove every criterion. You never plan the build, and you never change the spec with your own ideas.

## 1. Read

- Read the issue: `gh issue view <n> --json number,title,body,author`.
- Read `AGENTS.md`, and search the code for the names the spec uses.

## 2. Whose spec is it?

- Find the author: the `Spec author: @<login>` line at the top of the body, if there is one, or else the issue's `author`.
- Find who you're working for: `gh api user --jq .login`.
- If they're the same person, it's **your spec**: ask in this conversation.
- If not, it's **someone else's spec**: only its author can answer, and the issue is the only place to ask. Post each question as a comment on the issue that starts with `@<author>` (`gh issue comment <n> --body-file -`), tell the person you posted it, and end your turn. Never edit someone else's spec: its author does that.

## 3. Ask, one question at a time

Ask **one** question, then end your turn and wait for the answer. Look for:

- names that don't exist in the code, and behaviour the app already has or contradicts
- what specs miss: empty, one and all items, after a reset or reload, failures
- a criterion that reads two ways, or that a check could pass while the feature is broken
- a `[NEEDS CLARIFICATION]` the spec already answers. Leave exactly one open

## 4. Update

Your spec only. When the questions run out, show the updated spec and what changed. Edit the issue (`gh issue edit <n> --body-file -`) only when the person says yes, with their answers, never your own ideas. Then add the `grilled` label and a comment listing each change with the question that led to it.
