# Report: #<number> <issue title>

## Run details

- Issue: <issue title>, <issue link>
- Pack: <pack name> v<version>
- Date: <YYYY-MM-DD>

## Acceptance criteria

| # | Criterion | Result | Evidence type | Evidence |
| --- | --- | --- | --- | --- |
| 1 | <short criterion> | Met | test, runtime | `tests/e2e/filter.spec.ts` "<exact test name>"; `screenshots/<name>-desktop.png`, `screenshots/<name>-small-screen.png` |
| 2 | <short criterion> | Met | test | `tests/component/App.test.tsx` "<exact test name>". assumption-bound: <the assumption> |
| 3 | <short criterion> | Met | runtime | `video/<name>-desktop.webm`. No test: <why no test can do the job> |
| 4 | <short criterion> | Not verified | test | `tests/e2e/filter.spec.ts` "<exact test name>" proves <the part it proves>. Not verified: <the part that isn't, and why> |
| 5 | <verify criterion> | Met | static | `verify.log`: "<the line that shows it passed>" |

## Clarifications

- <the question>: answered by <who> in <comment link, or "the chat">: <the answer>.
- <the question>: assumed: <the assumption> (the user said to go on without an answer).

## Edge cases

- <the edge case>: <test file and exact test name>

## Files changed

## Commands run

## Not verified

- <what, and why>
