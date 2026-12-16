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
| 0.2.0 | Added a second skill, `/grill-spec` (v1), and listed it in `includes:`. Its rules for how it works are complete: one question, then end the turn; show the updated spec; edit the issue, add the `grilled` label and a comment only on my yes. Its "what to look for" part is short on purpose (3 lines), to see what it finds by itself. | On spec #2 it asks one question at a time, never about how to build it, and edits the issue only after my yes. It finds some of the gaps I left on purpose (counts, order, My Trip and the map, the status message, criterion 4, proof notes for criteria 2 and 4, Reset trip), but not all. | Partly. The rules for how it works all worked: one question per turn, it showed the whole spec and what changed, then asked and stopped. It asked 3 questions and found and covered 3 gaps in the spec (the status message, how the chosen option looks, My Trip and the map). But it never checked the criteria that were already written (for example, criterion 4 "can use" stayed the same, and there are no proof notes). Before asking, it read only `App.tsx` and part of the data file. It also added two things I didn't say: `role="status"` and "The counts are the real numbers". Tokens: 236,506. Time: 5.5 minutes. Times I stepped in: 0 (3 answers). |
| 0.2.1 | `/grill-spec`: read every file the spec talks about, in full, and their tests. Check every acceptance criterion one by one: words that can be read two ways ("all", "only", "can use"), empty, one and all items, reset and reload, and a check that could pass while the feature is broken (then suggest a proof note). Don't stop until every criterion is checked. Use only my words, with no technical names I didn't use. | More questions, including about the criteria that were already written: criterion 4 gets clearer, criteria 2 and 4 get proof notes, and "all" or "only" get exact numbers or names. No words in the spec that I didn't say. | Mostly. It asked 7 questions (before: 3) and read the list, card and data files in full, but not the tests. New: criterion 4 now says what "use" means, criterion 2 covers all four categories with exact destinations and a proof note, Reset trip keeps the filter, and two things I hadn't thought of: choosing the same option again announces nothing, and the page announces nothing on opening. It used my words (no `role="status"` this time), but added "add or remove stops" to criterion 6, and criterion 5's Given is odd. Missed: a proof note for criterion 4 (a real Tab key), and how a screen reader says which option is chosen. Tokens: 413,353. Time: 7 minutes. Times I stepped in: 0 (7 answers). |
| 0.2.2 | `/grill-spec`: decide for **each** criterion if a check could pass while the feature is broken (for example, a test that never presses a real key, or never looks at the page), and if so suggest a proof note. | A proof note for criterion 4 (real Tab, Enter and Space), as well as for criterion 2. This is the final grill run: I say yes, and it edits issue #2, adds the `grilled` label and the comment. | It worked. It read the tests this time, asked 7 questions, and suggested proof notes by itself at the end, including real Tab, Enter and Space for criterion 4. I changed its proof notes in my answer (no "screenshot", and "in a real browser, not a filter function alone"). It missed two things it found in the 0.2.1 run (Reset trip, and All chosen on opening), so the same skill finds different gaps in different runs. I added them, and one more category check, before I said yes. Then it updated issue #2, added the `grilled` label and the comment. Small mistake: the comment says every question changed the spec, but the reload question didn't. Tokens: 567,916. Time: 6.5 minutes. Times I stepped in: 1 (the three fixes before yes). |

## E. Run it twice

- What differed between the two plans, and what rule would stop it?
  - Both runs used version 0.1.6 and got the same answer ("read them out"). Both plans have the same answer to the emoji question.
  - **The biggest difference:** run 1 gave criterion 6 the evidence type `test + runtime`, and recorded 12 screenshots and 2 videos. Run 2 gave it only `test`, and recorded no screenshots or video. Runtime evidence is required, but my pack doesn't ask for it, so it appears only by chance.
  - **Second difference:** run 2 names the test file and the test name in every "Proved by" cell. Run 1 often doesn't (for example `component "copies…"`). In the 0.1.4 run, some test names in the plan were also different from the real tests.
  - Small differences: they re-announce the copy message in different ways (a no-break space vs. clear and set again), and run 2 adds a separate `Postcard.tsx` component.
  - **Rule 1 (0.1.7):** "In `plan.md`, give runtime evidence (as `AGENTS.md` describes) to every criterion about what the user sees or does in the running app. Record it before you write the report."
  - **Rule 2 (0.1.8):** "In every **Proved by** cell, write the test file path and the exact test name, as it will be in the code. After you write the tests, check that every test named in `plan.md` exists with that exact name. If one doesn't, fix the plan or the test before you go on."
  - Numbers: run 1 used 640,719 tokens, run 2 used 889,017 tokens (both about 2–2.5 minutes, 1 time I stepped in). So the same version can use about 40% more tokens. A smaller difference between two versions may mean nothing.

## 2A. My spec

- Spec: https://github.com/VladLieposhkin/island-hopper/issues/2
- The grill's best question, and what it changed: "Criterion 4 says 'I can use the filter'… which of these do you mean?" It turned a vague criterion into exact keys (Tab, then Enter or Space), what a screen reader says, and 320 px with no sideways scrolling, and later it got a proof note: real keys in a real browser, not `focus()`.
- What I fixed in `/grill-spec` after the first try: v1 asked only 3 questions, read only `App.tsx`, never checked the criteria already written, and added words I didn't say (`role="status"`). In 0.2.1 I told it to read every file in full, check every criterion one by one, not stop early, and use only my words. In 0.2.2 I told it to decide for each criterion if a check could pass while the feature is broken.
- The criterion that was hardest to make provable, and how I rewrote it: criterion 2, "only coast destinations are shown". A test of a filter function could pass while the page shows every card, and "only" doesn't say which ones. Now it lists the exact names for every category, and the proof note says: check the list on the page, in a real browser, not a filter function alone.

## 2B. The gap

- What my week 1 run was missing, or had wrong, against the Required table:
- What my pack asked and guessed on its first run of my spec:
- What happened when it resumed in a new session, and anything it redid or lost:

*(Add a change-log row in section D for each change.)*

## 2C. Runtime evidence

- The example video's length before my fix: · after:
- What I changed in the recorder:
- One thing my feature's video showed that the tests didn't, or the other way round:

## 2D. Baseline and ship

Version:

| Tokens (`/usage`, both sessions) | Time | Times I stepped in |
| --- | --- | --- |
|  |  |  |

- What did the proof cost, compared with `own-pack-run-1`? Is the gap bigger than the drift between your two week 1 runs?
- What I changed in my spec after the run, and why:
