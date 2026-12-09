# Notes: `VladLieposhkin-delivery-pack`

<!-- Your notes: one section per week 1 block. It comes with the basic pack, so your copy has it too. It isn't published with your pack. -->

## A. The basic pack's run

Tokens (`/usage`): 539,742 in total (output: 9,523). I counted them from the session log, because `/usage` in VS Code doesn't show a Session section. · Time: 11:30 → 11:32 (about 2 minutes) · Times I stepped in: 0 · Model: claude-sonnet-5-5

- What did it read? *(the tool calls in the session)*
  - The issue and `git status`.
  - Short parts of `App.tsx`, `destinations.ts`, `TripPanel.tsx`, `trip.ts`, `index.css`, and the first 50 lines of the old tests.
  - It tried to open `MyTrip.tsx`. This file doesn't exist: the agent guessed the name.
  - It didn't open `AGENTS.md` itself (Claude Code loads it anyway) or `storage.ts`.
- What did it decide without asking? *(the diff, next to the spec)*
  - Where the postcard is: between the list of stops and the Reset button.
  - The HTML: a section with an `<h3>` heading and three paragraphs.
  - "Write my postcard" can only open the postcard. You can't close it.
  - What text goes to the clipboard: all four lines.
  - How to announce the second copy: clear the message, then set it again.
  - When the trip is empty and you add a stop again, the postcard stays closed.
  - The design (colours, border) and some extra tests.
- Where did it guess? *(its messages, and the `[NEEDS CLARIFICATION]` item)*
  - The emoji question. It chose "read the emojis out" and didn't ask me. It only wrote about it in the report.
  - Criterion 5 (reload). It didn't reload a real page. It only re-rendered the app in the test, but it still marked the criterion `Met`. Its own report says this wasn't checked in a browser.
- Where would I have stepped in?
  - Before it wrote any code: I could answer the emoji question (should screen readers read the emojis out?).
- What did its own list of decisions leave out?
  - It didn't run `npm run verify` before it started, but its SKILL.md says to do this. It created the branch straight away.
  - It wrote the tests together with the code, so they never failed first. It added the browser tests after `verify` had already passed.
  - It committed with `git add -A` and didn't check what was in the commit.
  - It didn't say in its list that the first `verify` failed. It only said that lint rejected the effect.

## B. Audit

| Criterion marked `Met` | Does its test check what the criterion says? | What I broke, and did a test fail? |
| --- | --- | --- |
| 5. After a reload, the postcard is closed and the trip is still there | Partly. The test (`App.test.tsx` › "starts closed after a reload and keeps the trip") doesn't reload a real page. It removes the app and renders it again in jsdom. | I saved the "postcard open" state in `localStorage`, so the postcard opened again after a reload. Yes, this test failed. So the test catches this bug, but it still isn't a real reload. |
| 6. With a keyboard only, or at 320 px, I can open and copy the postcard | No, not the keyboard part. The keyboard test (`journey.spec.ts`) never presses Tab. It moves focus with `.focus()` and then presses Enter. The 320 px test only checks that "Copy postcard" is visible. It doesn't press it. | I added `tabIndex={-1}` to "Copy postcard", so you can't reach it with Tab. No test failed: `verify` passed (50 + 6 tests). This `Met` was never proven. |

## C. Plain prompt

Tokens: 313,069 in total (output: 5,829), counted from the session log · Time: 14:13 → 14:15 (about 1.5 minutes) · Times I stepped in: 0 · Model: claude-sonnet-5-5

- What did the basic pack add, and what did it cost?
  - Both runs didn't ask the emoji question. They guessed, and they guessed differently: the basic pack reads the emojis out, the plain prompt hides them (`aria-hidden`).
  - Both runs didn't run `verify` before they started.
  - The basic pack added proof: `report.md` with a row for every criterion, and `verify.log`, both committed. The plain prompt left no proof, only a message in the chat. It put `verify.log` in the project root, where git ignores it.
  - The basic pack added more tests: 2 browser tests (keyboard and 320 px). The plain prompt wrote no browser tests, so criterion 6 isn't tested. It says itself that it didn't look at the postcard at 320 px.
  - The plain prompt didn't commit and didn't make a branch (I made the branch before the run).
  - Cost: the basic pack used about 70% more tokens (539,742 vs 313,069) and a little more time (2 vs 1.5 minutes).
  - In short: the basic pack doesn't make the agent smarter, but it gives the work a structure and leaves proof that I can check.

## D. Change log

| Version | What I changed | What I expected | What happened |
| --- | --- | --- | --- |
| 0.1.0 | Step 1: restate the goal of the issue in one sentence, then list the requirements and the acceptance criteria (before: only the criteria). | The agent writes one sentence about the goal, then FR-1…FR-5 and criteria 1–7, before it does anything else. The rest stays the same. | It didn't work. There is no goal sentence and no list of requirements, in the chat or in the report. The rule doesn't say where to write them, so the agent skipped this step or did it only "in its head". Other things changed by chance (this time it ran `verify` first, and wrote a real reload test), not because of my change. Tokens: 447,135. Times I stepped in: 0. |
| 0.1.1 | Reworded the 0.1.0 change: "After you read the issue, and before you run any other command, write in your reply to the user: **Goal**, **Requirements**, **Acceptance criteria**." | The agent's first message after `gh issue view` shows the three labelled parts, before any other command. | It didn't work again. Right after `gh issue view`, its thinking says "I've drafted the postcard requirements and acceptance criteria for the issue; I'm going to the next step now". So it did the step only in its thinking, which I can't see, and went on. "In your reply" wasn't clear enough. Tokens: 566,546. Times I stepped in: 0. |
| 0.1.2 | Reworded again: "send the user a message with these three parts, as visible text in the chat (not only in your thinking). Send it before your next tool call." | Right after `gh issue view`, I see a message in the chat with **Goal**, **Requirements** and **Acceptance criteria**. Only then the next command. | It didn't work a third time. Its thinking says "I've written the postcard issue spec… I'm going ahead with reading it [the emoji line] and will flag that in the report". So again it did the step only in its thinking. It also chose not to ask about the emojis. I think the agent doesn't write visible text in the middle of its work. It only writes it when it ends its turn. Tokens: 494,661. Times I stepped in: 0. |
| 0.1.3 | Added: if the issue has a `[NEEDS CLARIFICATION]` item, or anything it would have to guess, put the questions at the end of that message and **end the turn**. Don't plan, write files or change code until I answer. | The agent stops after reading the issue. Its message shows **Goal**, **Requirements**, **Acceptance criteria** and the emoji question, and nothing happens until I answer. | It worked. Right after `gh issue view`, the agent wrote **Goal**, **Requirements** (FR-1…FR-5), **Acceptance criteria** (1–7) and the emoji question, then said "I haven't planned or changed any code" and stopped. It did nothing until I answered "read them out". So the restatement from 0.1.0–0.1.2 also works now: the agent writes visible text when it ends its turn. It also marked criterion 6 as "Not verified (partly)", because it didn't check 320 px. Tokens: 407,322. Times I stepped in: 1 (my answer). |
| 0.1.4 | Added to step 3: before any code, write `plan.md` with a table (criterion, how it's met, the test that proves it, evidence type), the files to change, the answer to the clarification question, and the edge cases. Don't change code until `plan.md` exists. | After my answer, the agent writes `.verification/issue-1/plan.md` with 7 rows, and only then changes `src/`. Each row names a test file and test name. | It worked. `plan.md` was written at 12:58:00, before the first change to `src/` at 12:58:12. It has 7 rows with test files and names, the files to change, my answer to the emoji question, and the edge cases. Bonus: because the plan has an evidence type column, it marked criterion 6 as `test + runtime` and recorded 12 screenshots and 2 videos with `npm run evidence`. Not so good: the names of the tests for criteria 4 and 5 are different from the plan, and the keyboard test still uses `.focus()`, not Tab. Tokens: 721,823 (the most so far, because of the screenshots and video). Times I stepped in: 1 (my answer). |
| 0.1.5 | Added to step 3: after `plan.md`, write `tasks.md` as a short ordered checklist (`- [ ]`), and tick each task (`- [x]`) when it's done, before starting the next one. | `tasks.md` appears right after `plan.md`. The agent edits it several times during the run, ticking tasks one by one, not all at the end. | Partly. `plan.md` and `tasks.md` were written together at 13:05:39, before any code (code from 13:05:46). It ticked task 1 straight away, then tasks 2–4 together, then all the rest with one command. It ticked "Run verify and write report" before it wrote the report. This run meets block D's "Done when": it asked and waited, wrote the plan and tasks before code, and delivered (`verify` passes). No screenshots this time (0.1.4 had them). Tokens: 693,506. Times I stepped in: 1 (my answer). |
| 0.1.6 | Reworded the ticking rule: work through `tasks.md` one task at a time and tick only that task when it's done. Never tick more than one task in a single edit, and never tick a task before it's done (e.g. "write the report" only after the report file exists). | Each tick is a separate edit, right after its task. No edit ticks several tasks, and "write the report" is ticked after `report.md` exists. | It didn't work, and it was worse than 0.1.5. No ticks while it wrote the code and tests. Then it used a trick: tick all tasks with one command, then untick tasks 9–10. So 8 tasks were ticked in one edit. Then it ticked "Write report.md and commit" before it wrote the report. Two wordings didn't work, so I think words can't make the agent tick one task at a time. I'll try a hook for this in week 3. The rest was fine: it asked and waited, wrote `plan.md` and `tasks.md` before code, recorded screenshots and video, and `verify` passes. Tokens: 640,719. Times I stepped in: 1 (my answer). |
| 0.1.7 (planned, from block E) | Rule 1 from section E: give runtime evidence (as `AGENTS.md` describes) to every criterion about what the user sees or does in the running app, and record it before the report. | Every run has screenshots and video, not only some runs. | Not run yet. |

## E. Run it twice

- What differed between the two plans, and what rule would stop it?
  - Both runs used version 0.1.6 and got the same answer ("read them out"). Both plans have the same answer to the emoji question.
  - **The biggest difference:** run 1 gave criterion 6 the evidence type `test + runtime`, and recorded 12 screenshots and 2 videos. Run 2 gave it only `test`, and recorded no screenshots or video. Runtime evidence is required, but my pack doesn't ask for it, so it appears only by chance.
  - **Second difference:** run 2 names the test file and the test name in every "Proved by" cell. Run 1 often doesn't (for example `component "copies…"`). In the 0.1.4 run, some test names in the plan were also different from the real tests.
  - Small differences: they re-announce the copy message in different ways (a no-break space vs. clear and set again), and run 2 adds a separate `Postcard.tsx` component.
  - **Rule 1 (0.1.7):** "In `plan.md`, give runtime evidence (as `AGENTS.md` describes) to every criterion about what the user sees or does in the running app. Record it before you write the report."
  - **Rule 2 (0.1.8):** "In every **Proved by** cell, write the test file path and the exact test name, as it will be in the code. After you write the tests, check that every test named in `plan.md` exists with that exact name. If one doesn't, fix the plan or the test before you go on."
  - Numbers: run 1 used 640,719 tokens, run 2 used 889,017 tokens (both about 2–2.5 minutes, 1 time I stepped in). So the same version can use about 40% more tokens. A smaller difference between two versions may mean nothing.
