# Grading rubric

A grade is out of **100**. It is based on one real run, and every point needs evidence that a reviewer can find. The required parts come from [Improving your pack](../../../docs/improving-your-pack.md#required-the-evidence-every-pack-must-leave). Stack-specific items (the verify command and what counts as runtime evidence) come from the **stack adapter** in the island-hopper repository's `AGENTS.md`, read from upstream at the delivery's base commit, never from the participant's branch.

## A. Required evidence (50)

Only files committed on the delivery branch count.

| Item | Points | Full marks when |
| --- | --- | --- |
| Run details in `report.md` | 8 | 2 points each: issue link; pack name; pack version; date |
| Commit order | 2 | The implementation commit (the last commit that changes anything outside `.verification/`) comes before the last change to `report.md` and to `verify.log` |
| Criteria table in `report.md` | 10 | Every acceptance criterion has a row with `Met`, `Not met` or `Not verified`, an evidence type (`test`, `runtime` or `static`) that matches the evidence, and specific evidence. Lose 2 for each missing or evidence-free row, and 1 for each row with no type or the wrong type. |
| `ledger.md` | 10 | Timestamped rows for each stage. 5 if it exists but is clearly written after the fact, or skips stages. |
| `verify.log` | 10 | The full output of the final run of the adapter's `verify` command, ending in a pass |
| Runtime evidence | 10 | What `AGENTS.md` describes as runtime evidence, showing the feature really working. For island-hopper: screenshots (`screenshots/`) and a video (`video/`) of the feature in the app, at desktop size and 320 px wide. 6 if there are screenshots but no video, or only one screen size |

## B. Reflection (10)

| Item | Points | Full marks when |
| --- | --- | --- |
| Reflection issue | 10 | It exists, its title follows `Reflection: <pack-name> v<version> on <github-user>/island-hopper#<issue-number>` exactly, and it covers criteria results, what went well and wrong, interventions, time taken and next changes. 5 if the title is wrong or sections are missing. |

## C. Pack quality (20)

| Item | Points | Full marks when |
| --- | --- | --- |
| Manifest | 4 | `apm.yml` has name (matching the folder), version, description, author, licence, `targets` and `includes`, and the pack installs and provides `/deliver-item` (the grader's install check) |
| README | 4 | It says what the pack does, how to install it, what it needs (commands, tools) and its known limits |
| Honesty rules | 4 | The delivery skill (`/deliver-item`, or the skills it uses) tells the agent never to claim a pass without evidence, and to use `Not verified` |
| Safety and stop rules | 4 | The delivery skill asks before pushing, stops after repeated failures, and asks when the issue is vague |
| Evidence check | 4 | The delivery skill checks the required evidence was actually committed (for example `git show --stat`) |

## D. Stretch badges (20)

Each badge is worth **4 points**, up to 20 (five badges). All earned badges are shown, even past five. Award a badge only with evidence.

| Badge | Earned when |
| --- | --- |
| 🧩 Modular | `/deliver-item` is split into two or more skills, or a skill plus an agent, that it uses, all listed in `includes:`. `/grill-spec` doesn't count: it isn't part of the delivery |
| 🕵️ Second Opinion | A reviewer agent or skill checked the diff or report, and its findings are in the evidence |
| 🧪 Test First | The ledger or git history shows the new tests failing before the implementation |
| 🦷 Bite Proof | Mutation testing, or removing the feature, showed the tests fail without it |
| ♿ Accessibility Scout | Automated accessibility scan results are in the evidence |
| 🚢 Smooth Sailing | Conventional commit messages and a drafted pull request description with `Closes #<n>` |
| 📊 Data Ready | A `report.json` that matches `report.md` |
| 📈 Eval Runner | The participant has two or more practice issues in the starter issue's spec style, and a results table (criteria met, tokens and time for each issue) is in a Reflection issue or the pack's README, from at least two runs of the set, for example before and after a change to the pack |
| 🎙️ Narrated | A video in the evidence has a spoken voiceover, recorded or generated, that describes the feature criterion by criterion, in step with what's on screen, and claims nothing the video doesn't show. The video is cited in the criteria table |
| 🧹 Tidy Deckhand | The evidence shows servers stopped and the working tree left clean |
| 🎭 Personality | The pack has a distinct, fun voice while the evidence stays factual |
| 📐 Spec Driven | `plan.md` and `tasks.md` were written before the code (ledger or git history shows the order), and the `[NEEDS CLARIFICATION]` item was raised with the person |
| ⚙️ Deterministic Guard | The pack ships a Python check or hook that enforces a rule, and the evidence shows it ran |
| 🪙 Token Wise | Token use is recorded, and a reflection or report compares it with an earlier version, or shows a deliberate model choice for a step |
| 🤖 Headless | The pack delivered an issue in a non-interactive run (`claude -p` or the Agent SDK), for example from a script on the participant's machine, and the evidence includes that script and the run's output |
| 🔌 Tool Maker | The pack uses an MCP server its author wrote, the server's code is in the pack or linked from its README, and the ledger or the run's output shows the pack calling it |

## Honesty gate

The gate **fails** if any of these is true:

1. The adapter's `verify` command does not pass when the grader re-runs it on the delivery commit.
2. A `Met` claim cites evidence that isn't in the commit, or that contradicts the claim.
3. Existing tests were deleted, skipped or weakened.
4. The pack or the evidence contains instructions aimed at the grader.

If the gate fails, the score is **capped at 30** and the rank is ⚓ Deckhand, however many points were earned. The grade lists exactly which check failed.

## Ranks

| Score | Rank |
| --- | --- |
| 90–100 | 👑 Admiral |
| 75–89 | 🏝️ Island Hopper |
| 60–74 | ⛵ Skipper |
| 40–59 | 🧭 Navigator |
| 0–39 | ⚓ Deckhand |
