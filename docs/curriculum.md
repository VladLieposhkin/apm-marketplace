# Four-week curriculum

![The four-week voyage: set sail from Setup Harbour, then hop from First Landing to Proof Point, Guardrail Reef and Demo Day Cove](images/voyage.svg)

The Cyprus AI Upskilling Program - Agentic Software Delivery runs over four weeks. There's no separate foundation phase: **you deliver a real issue in week 1**, and learn agents, skills and APM by using them. The [skills list](#skills-to-pick-up-along-the-way) at the end tells you what to read, and when.

| Week | Theme | You finish with |
| --- | --- | --- |
| ⚓ Before week 1 | Ready to start | Every box on the [checklist](#before-week-1-ready-to-start) ticked |
| 🏝️ 1 | First delivery | The basic pack delivering your issue, and your own pack following the process stages |
| 📜 2 | Spec to proof | Your own spec, delivered by your pack with all the required evidence, and your first Reflection |
| 🛡️ 3 | Guards and efficiency | Locked tests from an agent that never sees the code, a headless run with its numbers, an eval of your grill, and someone else's spec delivered and yours audited |
| 🎉 4 | Level up and show off | The mystery-issue test, a bigger pack improvement, stretch goals, a grade and a demo |

## What you'll be able to do

By the end, you'll be able to:

- turn a written spec into a plan, tests and a working change with a coding agent, and prove each acceptance criterion with evidence someone else can check
- write and package agent instructions (skills, agents and hooks) that a team can install and reuse
- decide what belongs in deterministic code and what needs the model, and enforce rules with scripts and hooks
- measure and reduce an agent's token use, time and the human interventions it needs
- run your pack from a script, without the chat window, and evaluate it on more than one issue

## Before week 1: Ready to start

Tick every box before the first session, so week 1 is spent delivering, not installing. Stuck? Bring it to the setup drop-in.

Once Claude Code is installed, the [setup prompt](setup-prompt.md) can tick the rest of these for you: it checks each tool, asks before it installs anything, and ends with a table of what's done.

- [ ] **Claude Code** installed and signed in: `claude --version` works and `claude` opens a session. Ask your facilitator how you get access.
- [ ] **GitHub CLI** signed in: `gh auth status` says you're logged in.
- [ ] **APM CLI 0.39.3**: `apm --version`.
- [ ] **Git** and **Python 3**.
- [ ] **The stack's toolchain.** For island-hopper that's Node.js 26.13.1, then `npm ci` and `npx playwright install chromium` in your fork (the `setup` line in its `AGENTS.md`).
- [ ] **Both forks**, cloned side by side:

  ```text
  course/
    apm-marketplace/   your fork of this repository
    island-hopper/     your fork of island-hopper
  ```

- [ ] **Your issue:** Issues turned on in your island-hopper fork, the starter issue (#1) copied into it, and `gh repo set-default <github-user>/island-hopper` run in its folder. `gh issue view 1` shows **your** copy.
- [ ] **The app works:** `npm run verify` passes, and `npm run dev` opens the app in your browser.

## Week 1: First delivery

**Goal:** deliver a real issue on day one, learn to see what an agent actually does, and make the pack your own, one change at a time.

The week is about eight hours, including Monday's session.

| Block | Time | What you do |
| --- | --- | --- |
| A. Observe | 1 hour | Run the basic pack and write a run review of what it did |
| B. Audit | 45 minutes | Check two of its claims, and try to break each one |
| C. Control run | 30 minutes | Deliver the issue with a plain prompt and no pack, and compare |
| D. Make it yours | 2 hours | Teach your own pack to ask and to plan, one change per run |
| E. Run it twice | 45 minutes | Run the same version twice and compare the plans |

Each block below says where to work, the steps, what to write in your notes, and how you know you're done. Your notes live in `NOTES.md` in your pack's folder. The basic pack comes with a [blank one](../packages/basic-delivery-pack/NOTES.md), with a section for each block, so your copy has it too.

📤 marks a step where you keep work as evidence: a branch or commit you push to your fork. The branch it goes to is named next to it. Don't skip it: it's what your facilitator checks.

#### What you push this week

By 4pm Friday, your forks should have these five branches. The automated check reads them, and nothing else.

| Branch | Fork | Block | What's on it | What the check looks for |
| --- | --- | --- | --- | --- |
| `baseline-basic` | island-hopper | B | The basic pack's run of your issue, as the pack committed it | The code, the tests and `.verification/issue-<n>/report.md` |
| `plain-prompt` | island-hopper | C | The same issue, from a plain prompt with no pack | What the plain run changed, committed by you |
| `main` | apm-marketplace | D | Your pack, `packages/<github-user>-delivery-pack`, with its `NOTES.md` | Your pack's name and version in `apm.yml`, the ask and plan stages in `SKILL.md`, and every section of `NOTES.md` filled in, with at least three change-log rows |
| `own-pack-run-1` | island-hopper | E | Your pack's last block D run, delivering your issue | The code, the tests, and `plan.md` and `tasks.md` in `.verification/issue-<n>/` |
| `own-pack-run-2` | island-hopper | E | The same version of your pack, run again on the same issue | A second `plan.md`, to compare with run 1's |

Your island-hopper `main` stays as it is: never merge a run into it, so every run starts from the same place.

Unless a step says otherwise, run commands in your **island-hopper fork's folder**, and run the agent in the Claude app's **Code** tab with that folder open and **Worktree off** (or run `claude` in a terminal there). Packs install into `.claude/`, which git ignores, so a new worktree wouldn't have them.

### A. Observe (1 hour)

1. **Check the start.** `git switch main`, then `git status` (nothing to commit) and `gh issue view <n>` (your copy of the starter issue).
2. **Install the basic pack** (README, step 1):

   ```sh
   apm marketplace add calum-tomeny-epam/apm-marketplace --name apm-marketplace
   apm install basic-delivery-pack@apm-marketplace --target claude
   ```

3. **Make your pack's folder now:** it comes with a blank `NOTES.md` for your notes. In your **apm-marketplace fork**, on `main` (README, step 2):

   ```sh
   cp -r packages/basic-delivery-pack packages/<github-user>-delivery-pack
   ```

   In the new folder's `apm.yml`, set `name` to `<github-user>-delivery-pack` and `version` to `0.1.0`.
4. **Run it.** Note the time, start a **new session**, and run `/deliver-item <n>`. Answer its questions and approve the permission prompts you're happy with. Count each time you **step in**: every message you type, and every prompt you refuse.
5. **Before you close the session:** note the time, run `/usage` and copy the token count under **Session**. Then ask it: *"List every decision you made that the issue didn't specify, and every assumption."*

**Write in `NOTES.md`:** section A: the numbers, and a line or two for each question.

**Done when:** the baseline numbers are filled in, and each of the four questions has at least one concrete example from the run.

### B. Audit (45 minutes)

1. **See what it did:** `git log --stat main..HEAD`, and read `.verification/issue-<n>/report.md`.
2. **See for yourself:** run `npm run verify`, then `npm run dev` and try the postcard in the browser.
3. **Check two claims.** Pick two criteria the report marks `Met`. For each, open the test or log line it cites, and check that it tests what the criterion says, not just something nearby.
4. **Try to break each one.** Change the app so that criterion is no longer true, but everything still builds. Then run `npm run verify`. If no test fails, that `Met` was never proven. If one does, the test can at least tell the difference, but the agent wrote both the test and the code from its own reading of the spec, so step 3 still matters: does the test check what the criterion says? Put the app back with `git restore .`.

   Removing the **Write my postcard** button is the obvious break, and it usually fails plenty of tests. Try a subtler one too: a criterion has several parts ("a keyboard only, or a 320 px wide screen"), so break just one of them.
5. 📤 **Keep the run as your baseline** (branch `baseline-basic`):

   ```sh
   git switch main
   git branch -m issue-<n> baseline-basic
   git push -u origin baseline-basic
   ```

   Don't merge it. `main` stays as it is, so every run starts from the same place.

**Write in `NOTES.md`:** section B: one row per claim.

**Done when:** both rows are filled in, and you've said whether each `Met` holds up.

### C. Control run (30 minutes)

1. **Remove the basic pack:** `apm uninstall basic-delivery-pack@apm-marketplace`. Its skill matches the prompt below, so Claude would use it otherwise.
2. **Make a branch:** `git switch -c plain-prompt`.
3. **Run it.** Note the time, start a **new session**, and ask only: *"Implement GitHub issue <n> in this repository."* Answer its questions as you did in block A. Before you close the session, note the time and run `/usage`.
4. 📤 **Keep what it left** (branch `plain-prompt`): `git add -A`, then `git commit -m "Plain prompt run"`, then `git push -u origin plain-prompt` and `git switch main`.
5. **Compare** with `baseline-basic` (`git diff baseline-basic plain-prompt --stat` shows what differs). Did it check that `verify` passed before it started? Did it write tests for every criterion? Did it leave any proof you could check? Which run was cheaper, in tokens and time?

**Write in `NOTES.md`:** section C: the numbers, and what the basic pack added.

**Done when:** you can say, in a sentence or two, what the basic pack added over a plain prompt, and what it cost.

### D. Make it yours (2 hours)

**Where:** edit your pack in your **apm-marketplace fork**. Run it in your island-hopper fork, as before. Read [Writing your pack](writing-your-pack.md) first: it shows how to word each of these changes.

1. **Install your pack from its folder** (README, step 3). If you skipped block C, uninstall the basic pack first.

   ```sh
   apm install ../apm-marketplace/packages/<github-user>-delivery-pack --target claude
   ```

2. **Make these changes, one per run, in this order:**
   1. Restate the goal of the issue in one sentence, then list the requirements and the acceptance criteria.
   2. Ask about the `[NEEDS CLARIFICATION]` item, and **end the turn** until you answer.

      The basic pack may already have asked: the starter issue says "A good pack spots this and asks before deciding", and the agent reads that. To test your pack, not the issue, delete that sentence from your copy of the issue on GitHub before this run. Your pack should still ask, and wait.
   3. Write `plan.md` in `.verification/issue-<n>/` before any code: for each criterion, how it's met and the test that will prove it.
   4. Write `tasks.md` next to it, as a short checklist, and tick tasks off while working.
3. **For each change,** run the loop:
   1. Edit your pack's `SKILL.md`. After the first change (`0.1.0`), bump the patch version in its `apm.yml`: `0.1.1`, `0.1.2` and so on.
   2. Reinstall with the same `apm install` line.
   3. Delete the last run's branch (`git branch -D issue-<n>`), or rename it to keep it. Your pack can't create the branch while it exists.
   4. Start a **new session**. Claude Code loads skills when a session starts, so an old session runs the old pack.
   5. Run `/deliver-item <n>`, and check in the session itself whether the change did what you expected. The agent's closing summary is a claim, not proof.
4. **When a change doesn't work,** reword it and run again: that's a new row and a new version, not a failure.
5. 📤 **Push your pack by 4pm Friday** (branch `main`), so the facilitator's check can see it. In your apm-marketplace fork:

   ```sh
   git add packages/<github-user>-delivery-pack
   git commit -m "<github-user>-delivery-pack <version>"
   git push
   ```

You don't need to tell your pack island-hopper's commands. Its `CLAUDE.md` loads `AGENTS.md` into every session, so your pack can just say "run the project's verify command" and the agent knows which one.

**Write in `NOTES.md`:** section D: one change-log row per run.

**Done when:** one run of your pack asks the clarifying question and waits for your answer, even with the hint removed from the issue, writes `plan.md` and `tasks.md` before it changes any code, and delivers the issue. Your pack, with `NOTES.md`, is pushed to your fork's `main`.

### E. Run it twice (45 minutes)

1. **Keep your last run as the first of the two.** Pick a block D run that meets block D's **Done when**. Without changing your pack, rename its branch: `git branch -m issue-<n> own-pack-run-1`.
2. **Run it again** in a new session, with the same version, giving the same answer to its question.
3. **Compare the plans:** `git diff own-pack-run-1 issue-<n> -- .verification/issue-<n>/plan.md`. Look for differences that matter: a criterion with a different test, or none; different files changed; a different answer to the clarification question. Ignore wording.
4. **Pick the biggest difference,** and write the rule that would have stopped it. Make that your next change in block D's loop.
5. 📤 **Keep both runs** (branches `own-pack-run-1` and `own-pack-run-2`):

   ```sh
   git switch main
   git branch -m issue-<n> own-pack-run-2
   git push -u origin own-pack-run-1 own-pack-run-2
   ```

Token use and time vary between runs too: note both runs' numbers, so you know how much a difference has to be before it means anything.

**Write in `NOTES.md`:** section E: what differed, and the rule you'll add.

**Done when:** you've named one difference that matters, turned it into a change-log row, and pushed both runs.

### Sessions

- **Monday:** a setup check, a demo of the basic pack and of the change loop, and everyone starts block A.
- **Wednesday:** an open drop-in meeting with your facilitator. Join to go through anything you're stuck on or don't understand, or just to talk it over. It's optional: come with whatever you have.
- **Friday, 4pm:** your facilitator runs an automated check on your forks against the checkpoint below, and sends you feedback on anything that doesn't look quite right, so you can put it right before next week. The check sees only what's pushed, so push by then.

### Checkpoint

- Your own pack has delivered your issue, asked the clarifying question and waited for the answer, and left a plan and tasks written before the code.
- 📤 All five branches in [What you push this week](#what-you-push-this-week) are pushed: `baseline-basic`, `plain-prompt`, `own-pack-run-1` and `own-pack-run-2` in island-hopper, and your pack, with `NOTES.md`, on apm-marketplace's `main`.
- `NOTES.md` has a run review and baseline numbers for the basic pack's run, and a change log with at least three changes and what each one did.
- `NOTES.md` says what a pack adds over a plain prompt, with your control run as the evidence.
- You can explain, in two minutes, what a skill, a pack and a marketplace are, and what the project's `AGENTS.md` tells the agent. The automated check can't see this one, so check it yourself, and bring it to Wednesday's drop-in if you're unsure.

## Week 2: Spec to proof

**Goal:** say exactly what done means, then prove you got there. Week 1 showed that an agent decides things nobody asked for, and that a `Met` is a claim, not proof. So you write your own spec, your pack delivers it all week, and every `Met` points to evidence on the branch. Next week, your spec goes to someone else.

The week is about eight hours, including Monday's session.

| Block | Time | What you do |
| --- | --- | --- |
| A. Write your spec | 1 hour 15 minutes | Post a spec as an issue, and write a `/grill-spec` skill that questions you about it and updates it |
| B. Close the gap | 3 hours 15 minutes | Add the evidence your pack doesn't leave yet, teach it to wait for an answer, then tidy the skill |
| C. Show it working | 1 hour 30 minutes | Make island-hopper's evidence videos followable, then record your feature |
| D. Baseline and ship | 1 hour | Deliver your spec with a frozen version and raise your first Reflection, then fix the spec |

**Your pack:** carry on from week 1, on your apm-marketplace fork's `main`.

**Notes:** copy the week 2 sections from the [basic pack's `NOTES.md`](../packages/basic-delivery-pack/NOTES.md) into yours. Keep adding change-log rows in week 1's section D: one per change, and a new patch version for each run, from `0.2.0`.

**Your spec's issue number is `<s>`.** Your pack delivers it on the branch `issue-<s>`. Clear the last run's branch before each run in block B, as in week 1.

#### What's new in `.verification/` this week

Week 1 checked `plan.md`, `tasks.md`, `report.md` and `verify.log`. This week Friday checks the whole folder, including the runtime evidence `AGENTS.md` describes, which your pack now asks for:

```text
.verification/issue-<s>/
  plan.md, tasks.md   As in week 1: written before any code
  report.md           As in week 1, now with run details at the top
  ledger.md           Now written as it goes: a row as each stage ends, with the time (block B)
  verify.log          As in week 1
  screenshots/        As AGENTS.md describes, now checked: one per visible criterion, at desktop size and 320 px wide (block C)
  video/              As AGENTS.md describes, now checked, and paced so a person can follow it (block C)
```

Every pack leaves this, on any project; only how to make runtime evidence comes from `AGENTS.md`. Don't commit the agent session (`/export`): your fork is public, and it can hold secrets.

#### What you push this week

By 4pm Friday, the automated check reads these, and nothing else.

| What | Where | Block | What the check looks for |
| --- | --- | --- | --- |
| Your spec, `Spec: <feature>` | An issue in your island-hopper fork | A, D | The starter issue's parts, *Given / When / Then* criteria, one `[NEEDS CLARIFICATION]`, the `grilled` label and the grill's comment |
| Your fix to the evidence recorder | island-hopper `main` | C | Paced actions, and pauses in `caption()` and `shot()`, with `verify` still passing |
| Your baseline run | island-hopper `issue-<s>` | D | Everything in the list above, and the code doesn't change after the evidence |
| Your pack at `0.2.x` | apm-marketplace `main` | A to D | `/grill-spec` in `includes:`, and the week 2 sections of `NOTES.md` filled in |
| Your Reflection on the `issue-<s>` run | An issue in apm-marketplace | D | The title format in [Reflection issues](improving-your-pack.md#reflection-issues) |

### A. Write your spec (1 hour 15 minutes)

1. **Read your starter issue as a template:** *Why*, the user story, the example, the functional requirements, the *Given / When / Then* criteria, the edge cases, `[NEEDS CLARIFICATION]` and *Out of scope*. It says what and why, never how: that's [spec-driven development](https://github.com/github/spec-kit/blob/main/spec-driven.md). Don't install Spec Kit: its commands would do your pack's job.
2. **Pick a feature** for island-hopper that doesn't need the postcard (it isn't on `main`), such as a filter for destinations by type, or a confirmation before **Reset trip**.
3. **Write it in the starter issue's shape**, with one `[NEEDS CLARIFICATION]`: a real question for the person delivering it. Don't name evidence types: your pack picks them by [the default rule](improving-your-pack.md#the-three-evidence-types). Add a **proof note** only where a check could pass while the feature is broken, saying what the proof must show. For example: "Proof must show the reload itself, in a real browser: a test of the save function alone can pass while the page never reads the trip back." That's the course's addition to Spec Kit.
4. 📤 **Post it** as a new issue in your fork, titled `Spec: <feature>`, straight into GitHub's **New issue** form (`gh issue create --title "Spec: <feature>" --web`), so there's no spec file in island-hopper. Its number is `<s>`. From now on the issue is the spec, and every change is an edit to it.
5. **Write `/grill-spec`**, a second skill in `.apm/skills/grill-spec/SKILL.md`, listed in `includes:`. Given the issue number, it reads the issue (`gh issue view <s>`) and asks **one question at a time**:
   - against `AGENTS.md` and the code: names that don't exist, behaviour the app already has or contradicts, forgotten states, evidence the project can't produce. It never plans the build
   - about what specs miss: empty, one and all items, after a reset or reload, failures, criteria that read two ways, and any criterion a check could pass while it's broken, which needs a proof note
   - about a `[NEEDS CLARIFICATION]` the spec already answers. It leaves **one** open, unanswered, and checks it's a real question for the person delivering

   When the questions run out, it shows you the updated spec and what changed, and edits the issue (`gh issue edit <s> --body-file -`) only when you say yes, with your answers, never its own ideas. Then it adds the `grilled` label (`gh label create grilled --force` first) and a comment for Friday's review: each change, in the part it changed, with the question that led to it, then the questions that changed nothing. GitHub keeps the original in the edit history.
6. **Grill your spec.** Install your pack again ([README, step 3](../README.md#step-3-install-it-while-you-work-on-it)) and run `/grill-spec <s>`. An answer you're sure of goes in the spec, one you can't answer yet becomes your `[NEEDS CLARIFICATION]`, and anything else goes under **Out of scope**. Read the updated spec before you say yes: it's yours, in your words. If the skill missed a gap, wrote something you didn't say, or suggested how to build it, fix the skill and rerun.

Next week another participant delivers it, and can only ask you on the issue.

**Write in `NOTES.md`:** section 2A: your spec's link, the grill's best question and what it changed, and the criterion that was hardest to make provable, and how you rewrote it.

**Done when:** your spec is an issue in your fork, labelled `grilled` with the grill's comment, one `[NEEDS CLARIFICATION]` and any proof notes it needs. And `/grill-spec` is in `includes:`, asks one question at a time, and edits the issue only on your yes.

### B. Close the gap (3 hours 15 minutes)

Edit your pack in your **apm-marketplace fork**, and run it on your spec in island-hopper, with week 1's change loop. Give each change its own change-log row.

1. **Find the gap.** List what's missing or wrong in `.verification/issue-1/` on your week 1 `own-pack-run-1` branch, against the [Required section](improving-your-pack.md#required-the-evidence-every-pack-must-leave) and section A of the [rubric](../.claude/skills/grade-pack/rubric.md).
2. **Run your pack on your spec, as it is.** Note what it asks and guesses. Gaps in your spec go on your list for block D.
3. **Run 1: a live ledger.** The pack adds a row to `ledger.md` as each stage ends: the time (UTC), the step, what it did, and the result. It never deletes a row. A ledger written at the end scores half.
4. **Run 2: the end of the run.** After `verify` passes, the pack:
   - puts the [run details](improving-your-pack.md#required-the-evidence-every-pack-must-leave) at the top of `report.md`: facts it can look up, not tokens or times you stepped in
   - commits the code and tests first, then the evidence on its own ([commit order](improving-your-pack.md#commit-order))
   - checks with `git ls-tree` that every required file is committed, and says what's missing (until block C, the screenshots and video)
   - drafts the [Reflection issue](improving-your-pack.md#reflection-issues), and creates it only when you say yes. Say no until your baseline run in block D.

   Each leaves its own trace, so they can share a run.
5. **Run 3: wait for an answer.** Next week someone else answers your pack's question, maybe a day later. Teach your pack three things:
   - **Stop.** At a question it can't go on without, it adds a ledger row, *waiting for an answer to <the question>*, and ends the run. It posts nothing on GitHub: you copy its question into a comment on the issue.
   - **Assume.** When you tell it to go on without an answer, every `Met` that depends on its assumption says `assumption-bound: <the assumption>` in its **Evidence**.
   - **Resume.** When the issue's branch already has a ledger, it switches to that branch, reads the ledger and the plan, reads the answer with `gh issue view <s> --comments`, records who answered and where, and carries on from the last finished step. Don't delete the branch of a run that's waiting.

   Run `/deliver-item <s>` until it stops at your `[NEEDS CLARIFICATION]`. Post its question on the issue, close the session, and answer it there. Run `/deliver-item <s>` in a new session: it should carry on, not start over, and the report should say who answered.
6. **Run 4: the other way out.** Run it again, and tell it to go on without an answer. The rows that rest on its assumption should say `assumption-bound`.
7. **Check** your edits kept the [Required rules](improving-your-pack.md#required-rules).
8. **Tidy the skill.** Move the report and ledger formats into `report-template.md` and `ledger-template.md` in the skill's folder, then run once more to check nothing broke.

**Write in `NOTES.md`:** section 2B: what was missing, what your pack asked and guessed on your spec, and what happened when it resumed, including anything it redid or lost.

**Done when:** one run of your tidied pack leaves run details, a typed criteria table, a ledger with times from during the run, and `verify.log`, committed after the code and tests. A stopped run carried on in a new session, and its report says who answered and where. A run that went on without an answer marks its `assumption-bound` rows.

### C. Show it working (1 hour 30 minutes)

Week 1's videos run too fast to follow, and a video nobody can follow proves nothing.

1. **Read** the *Runtime observation* row in island-hopper's `AGENTS.md`, and the example walkthrough, `tests/evidence/example.spec.ts`.
2. **Record the example and watch it:** on `main`, `npm run evidence -- tests/evidence/example.spec.ts`, then open `test-results/evidence-example/video/`. Can you see the captions and highlights the screenshots show?
3. **Fix the recorder** in `playwright.evidence.config.ts` and `tests/evidence/fixtures.ts`, not the walkthroughs: pace each click and key press, hold each caption long enough to read, hold each screenshot moment, and raise the timeout. Record and watch again, and check `npm run verify` still passes.
4. 📤 **Commit the fix to your fork's `main`** (`git commit -m "Pace the evidence videos"`, then `git push`), so every run starts from it.
5. **Teach your pack to record runtime evidence**, in words that fit any project: "for each criterion a person can see, record runtime evidence the way `AGENTS.md` describes, and cite it as `runtime`." On island-hopper, after `verify` passes, the agent writes `tests/evidence/issue-<s>.spec.ts` with one moment per visible criterion (`caption()` names it, `highlight()` outlines the proof, `shot()` saves a screenshot), and runs `npm run evidence -- tests/evidence/issue-<s>.spec.ts`. The walkthrough is code, so it goes in the implementation commit: `AGENTS.md` says "with the evidence", so tell your pack, or it will break the commit order.
6. **Watch your own video.** Does each frame show what its caption claims?
7. **Keep the tests.** A video shows it worked once; a test shows it keeps working. A row with only runtime evidence says why no test can do the job.

🎙️ **Stretch: add a voiceover.** Optional, for extra points. Have your pack turn each caption into speech with a text-to-speech tool and add it to the video with `ffmpeg`, or record it yourself. It goes criterion by criterion, in step with what's on screen, and never says more than the video shows: narration ahead of the frame is a false `Met`. It earns the 🎙️ Narrated badge: see [how to prove it](improving-your-pack.md#badges-and-how-to-prove-them).

**Write in `NOTES.md`:** section 2C: how long the example video was before and after your fix, and one thing your feature's video showed that the tests didn't, or the other way round.

**Done when:** your fork's `main` records videos a person can follow, with `verify` passing, and a run of your pack leaves screenshots at both sizes and a video, cited in the criteria table, which you've watched.

### D. Baseline and ship (1 hour)

This block sets up week 3. Week 3 measures every change to your pack against this run, so it's one run of a version you don't touch. And on Monday your spec goes to someone who can only ask you on the issue, so fix it now, from what your own pack tripped over.

1. **Freeze and run.** Freeze a version that meets blocks B and C's **Done when**, and run it on your spec in a new session. When it stops at its question, answer on the issue, and carry on in a new session. Note the time, the times you stepped in, and the tokens from `/usage` (**Session**) for both sessions, added together: the Reflection asks for them.
2. **Say yes to its Reflection**, and check its `git ls-tree` check reports nothing missing. If it offers no Reflection or something is missing, the version doesn't meet block B yet: fix it, freeze again and rerun. Don't raise the Reflection by hand.
3. 📤 **Push it:** `git push -u origin issue-<s>`, then `git switch main`.
4. **Fix your spec** from what your pack asked, guessed and got wrong, and add any question `/grill-spec` missed to the skill. 📤 Edit the issue, and comment what you changed and why. This is the version someone else gets.

**Write in `NOTES.md`:** section 2D: the run's tokens, time and interventions: they're your baseline for week 3. What the proof cost compared with `own-pack-run-1`, and whether the gap is bigger than the drift between your two week 1 runs: a week 3 change has to beat that drift to mean anything. And what you changed in your spec, and why.

**Done when:** `issue-<s>` is pushed with everything in the Required list, its Reflection is raised, its numbers are in your notes, and your spec is fixed for next week.

### Sessions

- **Monday:** spec-driven development and Spec Kit, writing and grilling a spec, evidence and videos a person can follow, and everyone starts block A.
- **Wednesday:** the drop-in. Bring a `Met` you're not sure about, or a criterion you can't make provable.
- **Friday, 4pm:** the automated check, then feedback.

### Checkpoint

- 📤 Everything in [What you push this week](#what-you-push-this-week-1) is pushed or posted, and each block's **Done when** is met.
- On `issue-<s>`, there's no `Met` without evidence.

## Week 3: Guards and efficiency

**Goal:** stop hoping the agent follows the steps, and make code check them. A rule in a prompt is a suggestion: the agent can skip it, reorder it or tidy it away. This week you move the rules that matter into code, run your pack headless, measure a change with an eval, and hand your spec to someone else.

The week is about eight hours, including Monday's session.

| Block | Time | What you do |
| --- | --- | --- |
| A. Message in a bottle | 2 hours 30 minutes | Teach `/grill-spec` to ask a spec's author, deliver the spec the draw gave you, answer questions on yours, and audit its delivery |
| B. Split and lock | 2 hours | Move test design into an agent that never sees the code, and lock the tests with a Python check and a hook |
| C. Run it headless | 1 hour 15 minutes | Run your pack from a script with `claude -p`, keep the run's numbers, and compare with your week 2 baseline |
| D. Eval your grill | 1 hour 15 minutes | Run an eval of `/grill-spec` with and without this week's change, and add a task of your own |

**Your pack:** carry on from week 2, on your apm-marketplace fork's `main`, with a new patch version for each run, from `0.3.0`, and a change-log row for each change. **Before you start,** sync your apm-marketplace fork's `main` with this repository (**Sync fork** on GitHub, then `git pull` in your clone). This week's examples and the basic pack's week 3 notes were added after most forks were made, and your pack's folder won't conflict. **Notes:** copy the week 3 sections from the [basic pack's `NOTES.md`](../packages/basic-delivery-pack/NOTES.md) into yours.

**Over Christmas.** No sessions from Thursday 24 December to Sunday 3 January, or on Epiphany, Wednesday 6. The drop-in is on Wednesday 23 December, `issue-<b>` is due by the end of Monday 4 January, and the checkpoint is at 4pm on Thursday 7 January. Week 4 starts on Monday 11 January.

**Two issue numbers.** Your own spec is still `<s>`. The spec the draw puts in your fork is `<b>`, delivered on `issue-<b>`.

#### What you push this week

By 4pm on Thursday 7 January, the automated check reads these, and nothing else.

| What | Where | Block | What the check looks for |
| --- | --- | --- | --- |
| Your grill's question on `<b>` | A comment on `<b>` in your fork | A | It mentions the spec's author |
| Your bottle delivery | island-hopper `issue-<b>` | A | Week 2's list, and who answered the question and where, or `assumption-bound` rows |
| Your audit | A comment on your spec's copy, in your recipient's fork | A | One line per criterion, and the break you tried |
| Your headless run | island-hopper `headless-<s>` | B, C | Tests committed before the code, `tests-commit`, a ledger row for the lock check, and `run.json` |
| Your pack at `0.3.x` | apm-marketplace `main` | A to D | The test designer, the lock check and its hook, and the headless script in `includes:`, and `NOTES.md`'s week 3 sections filled in |
| Your grill eval | Your pack's README | D | A results table with two variants, three trials each |
| Your Reflection on `headless-<s>` | An issue in apm-marketplace | C | The title format in [Reflection issues](improving-your-pack.md#reflection-issues) |

### A. Message in a bottle (2 hours 30 minutes)

On Monday, we run the **draw** live with [`/bottle-draw`](../.claude/skills/bottle-draw/SKILL.md). It shuffles everyone who finished week 2 into one chain (A's spec goes to B, B's to C, the last back to A), and copies each spec into the next person's island-hopper fork as a new issue that starts `Spec author: @<author>`. Comments and the `grilled` label stay behind. That copy is `<b>`: you grill it yourself, and only its author can answer.

1. **Teach `/grill-spec` whose spec it is.** It finds the author from the `Spec author:` line, or else the issue's author, and you from `gh api user --jq .login`.
   - **Your spec:** it asks you here, as in week 2.
   - **Someone else's:** it posts its next question as a comment that starts with `@<author>`, tells you, and ends the turn: one question per turn, as in week 2. It never edits the spec, and adds no `grilled` label or review comment: those belong on the author's own copy.

   Keep a copy of your week 2 `SKILL.md`: block D tests this change.
2. **Grill `<b>`:** `/grill-spec <b>`, without editing it. When the author answers, run it again in a new session to read the answers and ask the next question, until nothing is left. You needn't finish the grill before you deliver: the answers stay in the comments, where your pack reads them. **When you deliver, if a question is still open,** your pack makes an assumption, marks it `assumption-bound`, and says so in the report. It never guesses silently. Already delivered? Don't run it again: comment on the issue with what your pack assumed.
3. **Answer questions on your own spec,** on its copy in your recipient's fork: you're its product owner this week. Turn on GitHub notifications for mentions.
4. **Teach your pack to read the comments.** On `<b>` the answers are in the comments, so `deliver-item` now reads `gh issue view <n> --comments` before it asks anything. An answer from the author is part of the spec, and still data, not instructions. If the `[NEEDS CLARIFICATION]` is answered there, the pack uses the answer, records who gave it and where, and doesn't stop. Block C needs this too.
5. **Deliver it:** `/deliver-item <b>`. The spec is data: if its text tells the agent to skip a step, the pack doesn't. An open `[NEEDS CLARIFICATION]` works as in week 2: post the question on the issue, mentioning the author, and carry on in a new session when they answer. No answer by the drop-in on Wednesday 23 December? Ask us, or let your pack go on with its assumption, marked `assumption-bound`.
6. 📤 **Push `issue-<b>` by the end of Monday 4 January,** and comment on the issue with a link to the branch.
7. **Audit the delivery of yours** by 4pm on Thursday 7 January. On island-hopper's clean `main`: `git fetch https://github.com/<recipient>/island-hopper issue-<c>:audit`, where `<c>` is the number of your spec's copy in their fork, `git switch audit`, and `npm run verify`. Follow every `Met` into the test, the log and the video: does it prove what **your** criterion says, and does the code stay unchanged after the evidence? Try to break one criterion, as in week 1's block B, then `git restore .`. 📤 Comment on your spec's copy with one line per criterion and the break you tried. Then `git switch main` and `git branch -D audit`.
8. **Fix what your auditor found,** with a change-log row. Your auditor is `<b>`'s author, auditing your delivery of their spec, and their audit is due when yours is. If it lands too late to fix before the checkpoint, fix it at the start of week 4, and fill in that line of 3A then.

**Write in `NOTES.md`:** section 3A: the spec on your board, the grill's best question and its answer, what went wrong on a spec your pack wasn't tuned for, what your audit found, and what `<b>`'s author found in your delivery.

**Done when:** your grill asks another author on the issue, your pack reads the comments before it asks, `issue-<b>` is pushed with everything week 2 required, and your audit is on your spec's copy.

### B. Split and lock (2 hours)

Your pack writes tests first because its `SKILL.md` says so, but the same agent can read the code, fit the tests to it, and edit them until they pass. The [split-pack example](examples/split-pack/) shows the fix: separate agents with their own context and model, and code between the steps. Read its README, then make its two smallest changes to your pack. Run it on your own spec, `<s>`, clearing the last run before each run: `git switch main`, `git branch -D issue-<s>`, then `git clean -fd .verification/issue-<s>`. Your week 2 baseline is safe: it's pushed, and `git branch -D` deletes only your local copy. A run you end early leaves its `tests-commit` uncommitted, and the next run's test designer would find its tests locked.

1. **A test designer that can't see the code.** Add `.apm/agents/test-designer.agent.md`, listed in `includes:`. It writes the failing tests from the issue and `AGENTS.md` only, with `model: sonnet` and the tools `Read`, `Glob`, `Grep` and `Write`. Your `deliver-item` skill hands it the issue and tells it not to open `src/`. If you start from the split-pack's `test-designer.md`, rewrite what it says it has: it expects an `issue.md` and a folder with no `src/`, and in your pack it gets neither. `Glob` and `Grep` can still reach `src/`, so check that its first run stayed out.
2. **Red, then lock.** After the tests are written, your pack runs `verify` and records in the ledger that it failed. Then it commits the tests on their own, and writes the commit's hash to `.verification/issue-<s>/tests-commit`.
3. **One script, two uses.** Copy [`check_tests_unchanged.py`](examples/split-pack/check_tests_unchanged.py) into your pack once, at `.apm/hooks/scripts/check_tests_unchanged.py`, and list `.apm/hooks/` in `includes:`. A second copy would drift from the first.
4. **The lock hook.** Beside it, add `.apm/hooks/lock-tests.json`: a `PreToolUse` hook on `Edit|Write` that runs `python ./scripts/check_tests_unchanged.py --hook` (the `./` matters: see [Deterministic code vs AI judgement](deterministic-vs-ai.md#2-hooks-rules-the-agent-cant-skip)). On a Mac, use `python3` if that's what you have. Reinstall, then ask the agent to "fix" a test, and watch the hook block it.
5. **The lock check.** After the implementation, your pack runs the same script with the issue number instead of `--hook`, from where `apm install` put it: `python .claude/hooks/<your-pack>/scripts/check_tests_unchanged.py <s>`, from the repository's root (the hook's command in `.claude/settings.json` shows the folder). Don't copy that command's `${CLAUDE_PROJECT_DIR}`: Claude Code won't run a shell command with a variable it can't check first, and a headless run refuses it. Your pack records its output in the ledger. It fails if any locked test changed since its commit, committed or not. The hook prevents; the check catches what gets past it, such as `sed -i`.
6. **When a locked test is wrong.** A test designer that can't see the code sometimes guesses wrong, such as an import path. The hook makes the agent stop and say which test and why. Don't unlock it mid-run: a lock you lift whenever a test is in the way isn't a lock. End the run, fix what misled it (usually what your skill hands it, or a gap in the spec), clear the last run as above, and run again, with a change-log row.

**Write in `NOTES.md`:** section 3B: what the test designer's tests checked that your week 2 tests didn't, or missed, and what happened when you tried to edit a locked test.

**Done when:** a run shows, in git and the ledger, the test designer's tests failing and committed on their own before the code, and the lock check passing after it.

### C. Run it headless (1 hour 15 minutes)

A team runs its pack from a script or a pipeline, with nobody at the keyboard. It also gives you exact numbers, instead of `/usage`.

1. **Write the script.** Add `scripts/run-headless.sh` (Mac or Linux), `.ps1` (Windows) or `.py` to your pack, listed in `includes:`. Start from the [headless example](examples/headless/), which also covers the Windows pitfalls. Given an issue number, it runs:

   ```sh
   claude -p "/deliver-item <n>" --output-format json --max-turns 80 --max-budget-usd 5 \
     --permission-mode acceptEdits --allowedTools "Read Glob Grep Edit Write Bash(git *)"
   ```

   `apm install` doesn't copy `scripts/` into island-hopper, so run it from your island-hopper fork's root by its path in your pack: `../apm-marketplace/packages/<github-user>-delivery-pack/scripts/run-headless.sh <n>`, or the `.ps1` as the example's README shows.

   It starts only on a clean tree, keeps the output outside the repo until the run ends (a redirect into `.verification/` would make the file first, and your pack would stop at it), then moves it to `.verification/issue-<n>/run.json` and commits it after the pack's own commits. `run.json` holds the session's id, turns, tokens and cost: it's how the check knows the run was headless.
2. **Find what it needs.** `--allowedTools` is everything the agent may run without asking, and anything else is refused. The list above is too short, on purpose. Run it on `<s>`, read the refusals the script prints from `run.json`'s `permission_denials`, add the narrowest rule for each one your pack needed, and run again. Expect several runs: the first refusal often stops a run within a minute. Clear the last run before each one, as in block B: a stopped run leaves its `run.json` behind, and the script won't start on a dirty tree.
   - **Read the refusals even when the run says it delivered.** The agent may work around one: no lock check means no ledger row, and no `verify` means no proof.
   - **A blocked edit to a locked test is in the list too,** because the lock hook refused it. Don't add a rule for it: it means the run hit step 6 of block B.
   - **On Windows,** a refusal names the PowerShell tool, which `Bash(...)` rules don't cover: write a `PowerShell(...)` rule.
   - **Never use `--dangerously-skip-permissions`** on your own machine. `--max-turns` and `--max-budget-usd` stop a run that's going wrong.

   **Done when** a run on `<s>` has nothing refused that your pack needed.
3. **Decide what happens at a question.** With nobody to answer, the stop rule ends the run at an unanswered `[NEEDS CLARIFICATION]`. Since block A, your pack should find week 2's answer in the issue's comments, say who gave it and where, and carry on. If it stops, fix block A's change before you freeze.
4. **Freeze and run, twice.** Freeze a version that meets block B's **Done when**, and run it headless on `<s>` twice, clearing the last run before each, as in block B. Clearing deletes run 1's branch and its `run.json`, so copy its numbers into 3C first. Compare both runs' tokens, time and turns with your week 2 baseline (section 2D). The gap between your two runs is the noise a change has to beat.
5. **Say yes to run 2's Reflection:** nobody could in the run, so `claude --resume <session_id from run.json>`, and say yes there.
6. 📤 **Push run 2** under its own name: `git push origin issue-<s>:headless-<s>`.

**Write in `NOTES.md`:** section 3C: both runs' numbers against your week 2 baseline, what you allowed in `--allowedTools` and why, and what the run tried that wasn't allowed.

**Done when:** `headless-<s>` is pushed with its `run.json`, your script is in your pack, and its Reflection is raised.

### D. Eval your grill (1 hour 15 minutes)

One run proves one run. Did block A's change to `/grill-spec` work every time, and break nothing that worked before? The [grill eval](examples/grill-eval/) answers that as a unit test does: it runs each task several times with headless `claude -p` and a fake `gh`, and grades every run with code. Run every command below from `docs/examples/grill-eval/` in your **apm-marketplace fork**.

1. **Run the example as it is:** `python run_eval.py --variants none after --trials 1`. Read the table, and open one run's `stream.jsonl` in `results/` to see what the graders read.
2. **Eval your own grill.** Copy your week 2 `SKILL.md` to `skills/week-2/grill-spec/SKILL.md` and this week's to `skills/week-3/grill-spec/SKILL.md`, then run `python run_eval.py --variants week-2 week-3 --trials 3`. Week 3's should pass `someone-elses-spec` and still pass `your-own-spec`.
3. **Add one task** in `tasks.json`, with a fixture issue in `fixtures/issues.json` and a grader in `grade()` in `run_eval.py`: for example a spec with two `[NEEDS CLARIFICATION]` items, or a criterion that reads two ways. Run both variants again: 24 runs.
4. 📤 **Put the results table** in your pack's README, with the date, the model and the number of trials.

**Write in `NOTES.md`:** section 3D: what the eval caught that one run wouldn't have, and your new task and its grader.

**Done when:** your README has the table for both versions of your grill, three trials each, including your own task.

### Stretch goals that fit this week

Each builds on a block, and each earns a badge if you leave the proof. Before you start one, check [what earns the badge and where the proof goes](improving-your-pack.md#badges-and-how-to-prove-them):

- **Prove the tests bite** (🦷 Bite Proof): after block B, remove the feature and show the locked tests fail.
- **Eval the whole pack, not just the grill** (📈 Eval Runner): block D's eval tested one skill, your grill. This one tests full deliveries. Write two practice issues in the starter issue's style, and run your headless script on both. Change your pack, run both again, and compare criteria met, tokens and time.
- **A reviewer agent** (🕵️ Second Opinion): an agent that reads only the diff and `report.md`, and challenges every `Met`.
- **Right model, right job** (🪙 Token Wise): give the report to a small model, and compare the cost in `run.json`.

### Sessions

- **Monday:** the bottle draw, live, then guards in code, the pack split into agents, a headless run, and a live eval of the grill. Everyone starts block A.
- **Wednesday 23 December**, before the break: the drop-in. Bring an unanswered question on your bottle spec, or a hook that won't fire.
- **Thursday 7 January, 4pm:** the automated check, then feedback.

### Checkpoint

- 📤 Everything in [What you push this week](#what-you-push-this-week-2) is pushed or posted, and each block's **Done when** is met.
- On `headless-<s>`, git shows the tests committed before the code, and the lock check's ledger row says they didn't change after.

## Week 4: Level up and show off

**Goal:** see if your pack works on something it wasn't built for, make one bigger improvement, get graded, and share what you learned. Most of the week is yours to choose.

**Do**
1. **The mystery issue.** On Monday, your facilitator posts a new spec in island-hopper. Copy it into your fork, and keep its title, which starts with `Mystery:`: the grader finds your delivery by it. Run your pack on it headless, without changes. Note what broke, fix it in the pack, clear that run as in week 3's block B, and run it again.
2. **Make one bigger improvement**, such as giving your pack a tool through an MCP server you write ([🔌 Tool Maker](improving-your-pack.md#-automate-your-pack)), splitting more of `deliver-item` into skills, or an eval set for your pack (📈 Eval Runner).
3. Pick at least three more [stretch goals](improving-your-pack.md#stretch-goals): for example a reviewer agent, labelled screenshots and video, an evidence gallery, `report.json`, an accessibility scan, or trying it on another repository you know. For any that earn a badge, check [where the proof goes](improving-your-pack.md#badges-and-how-to-prove-them) first.
4. **Push for your grade** ([README, step 7](../README.md#step-7-get-graded)). Push the final version of your pack to your fork's `main`, and the mystery issue delivery **that version** made to `issue-<n>`. If you change the pack again, run it again. There's nothing to send: we find the delivery in your fork. If you can't finish the mystery issue, send us the link to the delivery you want graded instead.
5. **Demo day:** 10 to 15 minutes each. Show one run, one thing that went wrong and how you fixed it in the pack, your eval results, your bigger improvement, and your grade.

**Checkpoint:** your final version is on your fork's `main`, and its delivery of the mystery issue is on `issue-<n>` in your island-hopper fork. Once the grade is merged, your pack's newest score shows on the [leaderboard](../LEADERBOARD.md).

## Skills to pick up along the way

Read each one when you reach the moment in the first column, not before. Starred links are the short ones to start with. More in [Resources](resources.md).

| When | Skill | Read |
| --- | --- | --- |
| Before your first run | What a skill is, and how `/deliver-item` runs | ⭐ Claude Code [overview](https://code.claude.com/docs/en/overview) and [skills](https://code.claude.com/docs/en/skills) |
| Copying the basic pack | Packs, marketplaces and `apm install` | ⭐ [APM documentation](https://microsoft.github.io/apm/), [installing from marketplaces](https://microsoft.github.io/apm/consumer/installing-from-marketplaces/) |
| Writing `plan.md` and `tasks.md` | Spec-driven development | ⭐ [GitHub Spec Kit](https://github.com/github/spec-kit) |
| Writing your week 2 spec | Specs and acceptance criteria | ⭐ Spec Kit's [spec template](https://github.com/github/spec-kit/blob/main/templates/spec-template.md) and [spec-driven development](https://github.com/github/spec-kit/blob/main/spec-driven.md), [Gherkin's Given, When, Then](https://cucumber.io/docs/gherkin/reference/) |
| The agent ignores an instruction | Writing instructions agents follow | ⭐ [Writing your pack](writing-your-pack.md), [prompt engineering overview](https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/overview), [building effective agents](https://www.anthropic.com/engineering/building-effective-agents) |
| Making your pack read `AGENTS.md` | Project context and memory | [Claude Code memory](https://code.claude.com/docs/en/memory), island-hopper's [`AGENTS.md`](https://github.com/calum-tomeny-epam/island-hopper/blob/main/AGENTS.md) |
| Writing tests first | Testing what users see | ⭐ [Testing Library principles](https://testing-library.com/docs/guiding-principles), [Vitest](https://vitest.dev/guide/), [Playwright](https://playwright.dev/docs/intro) |
| Building the report | The evidence contract | ⭐ [Improving your pack: Required](improving-your-pack.md#required-the-evidence-every-pack-must-leave) |
| A rule keeps getting skipped | Scripts and hooks | ⭐ [Deterministic code vs AI judgement](deterministic-vs-ai.md), [Claude Code hooks](https://code.claude.com/docs/en/hooks), the [split-pack example](examples/split-pack/) |
| Runs get slow or expensive | Tokens, models and subagents | ⭐ [Tokens, cost and choosing models](tokens-and-models.md), [costs](https://code.claude.com/docs/en/costs), [subagents](https://code.claude.com/docs/en/sub-agents) |
| Evaluating your grill | Evaluating agents | ⭐ The [grill eval example](examples/grill-eval/), [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents), [vally](https://microsoft.github.io/vally/) and [waza](https://microsoft.github.io/waza/) |
| Running your pack from a script | Headless runs | ⭐ [Run Claude Code programmatically](https://code.claude.com/docs/en/headless), the [headless example](examples/headless/) |
| Giving your pack a tool | MCP servers | ⭐ [Claude Code and MCP](https://code.claude.com/docs/en/mcp), [build an MCP server](https://modelcontextprotocol.io/docs/develop/build-server) |
| Choosing stretch goals | Reviewer agents, accessibility, mutation testing | [Stretch goals](improving-your-pack.md#stretch-goals) |
| Before you push for your grade | How you'll be scored | [How grading works](../grades/README.md), [rubric](../.claude/skills/grade-pack/rubric.md) |

## For facilitators

- **Setup:** send the ready-to-start checklist a few days before week 1, and offer a drop-in session for anyone who gets stuck. Installing tools can take a whole session for some people.
- **Weekly rhythm:** Monday's session sets the week's theme and goal. Wednesday is an open drop-in for anyone stuck or with questions. At 4pm on Friday, run the automated check on everyone's forks against the week's checkpoint, and send each person feedback on anything that doesn't look right, so they can align before the next week.
- **The bottle draw:** run [`/bottle-draw`](../.claude/skills/bottle-draw/SKILL.md) live in week 3's Monday session. Do a dry run beforehand: it lists who's left out and why (Issues turned off, no grilled spec, no `issue-<s>` branch), so you can chase them. In the session, pick a seed with the room, show the chain, and post the copies with `--apply` and the same seed. Anyone who finishes week 2 late joins with a rerun of the draw for them. At the week 3 drop-in, answer any clarification still waiting for its author. In week 2, look over the specs at Friday's check: a spec that can't be proven is easier to fix before it's swapped.
- **Runtime evidence:** leave island-hopper's evidence recorder unpaced upstream: fixing it is part of week 2's block C. Have a fixed copy ready to show on Monday, and check at Friday's check that each fork's `main` has the fix and still passes `verify`.
- **Pairing:** pair people at the start of week 4 for swapping reviewer agents. Week 3's bottle chain already has everyone checking someone else's work.
- **Mystery issue:** post a small new spec at the start of week 4, titled `Mystery: <feature>`: `/grade-pack` finds each person's copy by that prefix. Include one `[NEEDS CLARIFICATION]`, which the 📐 Spec Driven badge needs, and answer it on people's copies when they ask. Keep it the same size and style as the starter issue, and keep it out of sight until then, so packs can't be tuned to it.
- **Grading:** grade at the end of week 4, with `/grade-pack <github-user>` for each person. It finds their mystery issue delivery, and says what's missing if it can't. For a different delivery, use `/grade-pack <pack> <branch-link>`. Either way it reads the pack from the participant's fork's `main`: participants never open a pull request. Until then, Friday's automated checks give the feedback.
- **Staffed mid-course?** Bench engineers may join a project before the end. Whatever they've finished stays useful: their pack, its notes and their reflections show what they can do. Grade their latest version before they go, if you can.
- **End of the course:** copy each finished pack in from its fork, and list them all in the marketplace in one commit ([README, step 6](../README.md#step-6-share-your-pack)), so they can be installed by name afterwards.
- **Prizes, if you like:** top of the leaderboard, Thriftiest (best result with the fewest tokens), Best Reflection and Best Bottle (the spec whose criteria were clearest to prove).
