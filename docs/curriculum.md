# Four-week curriculum

![The four-week voyage: set sail from Setup Harbour, then hop from First Landing to Proof Point, Guardrail Reef and Demo Day Cove](images/voyage.svg)

The Cyprus AI Upskilling Program - Agentic Software Delivery runs over four weeks. There's no separate foundation phase: **you deliver a real issue in week 1**, and learn agents, skills and APM by using them. The [skills list](#skills-to-pick-up-along-the-way) at the end tells you what to read, and when.

| Week | Theme | You finish with |
| --- | --- | --- |
| ⚓ Before week 1 | Ready to start | Every box on the [checklist](#before-week-1-ready-to-start) ticked |
| 🏝️ 1 | First delivery | The basic pack delivering your issue, and your own pack following the process stages |
| 📜 2 | Spec to proof | Your own spec, delivered by your pack with all the required evidence, and your first Reflection |
| 🛡️ 3 | Guards and efficiency | A Python check, a token comparison, evals, someone else's spec delivered and yours audited, and the mystery-issue test |
| 🎉 4 | Level up and show off | A bigger pack improvement, stretch goals, a grade and a demo |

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

🎙️ **Stretch: add a voiceover.** Optional, for extra points. Have your pack turn each caption into speech with a text-to-speech tool and add it to the video with `ffmpeg`, or record it yourself. It goes criterion by criterion, in step with what's on screen, and never says more than the video shows: narration ahead of the frame is a false `Met`. It earns the [🎙️ Narrated](improving-your-pack.md#stretch-goals) badge.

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

**Goal:** move rules out of the prompt and into code, spend fewer tokens, and find out how your pack does on issues it wasn't built for: a spec from someone else, and the mystery issue.

**Do**
1. Add at least one Python check to your pack. The [evidence hook example](examples/evidence-hook/) is a good start: it reads `AGENTS.md` and checks the evidence was committed.
2. Make one efficiency or independence change, such as a smaller model for simple steps, quieter command output, or a subagent for running tests. Or split test design into its own subagent that sees only the issue and `AGENTS.md`, never the code, and add a check that fails if the implementer changes its tests after they're committed. Run the issue again and compare tokens, time and interventions with your week 2 baseline. Token use varies between runs, so run each version at least twice before you trust a difference.
3. **Build a small eval set.** Your week 2 spec is already in your fork, and the bottle below adds another: write one more small practice issue in the same style. Run your pack on each, and record in a table which criteria it met, its tokens and its time. Put the table in your Reflection issue or your pack's README, so the grader can find it. Re-run the set after each change to the pack and add the new results: the 📈 Eval Runner badge needs at least two runs.
4. **Message in a bottle.** On Monday, your facilitator posts the **draw**: one chain through everyone (A's spec goes to B, B's to C, and so on), so nobody delivers the spec of the person delivering theirs.
   1. **Send yours:** post your week 2 spec, as you fixed it, as a new issue in your recipient's fork, titled `Spec: <feature>`. You can use `gh issue create --repo <recipient>/island-hopper`, with the spec saved outside your island-hopper folder.
   2. **Deliver the one that lands on yours.** Call its number `<b>`, and don't edit it. Run `/deliver-item <b>`. When your pack asks about its `[NEEDS CLARIFICATION]` item and ends the run, post its question as a comment on the issue yourself, mentioning its author. When they answer, carry on in a new session, as in week 2's block B. No answer by Wednesday's drop-in? Ask your facilitator, or let your pack go on with its assumption, marked `assumption-bound`.
   3. 📤 **Push it** (branch `issue-<b>`) **by the end of Thursday,** and comment on the issue with a link to the branch.
   4. **Answer your own spec's question** when the person delivering it asks: you're its product owner this week.
   5. **Audit the delivery of yours** by Friday. In your island-hopper folder, on a clean `main`, fetch it: `git fetch https://github.com/<recipient>/island-hopper issue-<their number>:audit`, then `git switch audit`. Run `npm run verify`. Follow every `Met` into the test, the log and the video: does it prove what **your** criterion says? Check that the code doesn't change after the evidence. Then try to break one criterion, as in week 1's block B, and put it back with `git restore .`. Comment on your spec's issue with one line per criterion, and the break you tried. Then `git switch main` and `git branch -D audit`.
   6. **Fix what your auditor found** in your pack.
5. Take the **mystery-issue test**: your facilitator posts a new spec in island-hopper at the start of the week. Copy it into your fork, and see if your pack delivers it without changes. Note what broke.

**Checkpoint:** a Reflection issue comparing your week 2 and week 3 versions with numbers, your eval results, what the bottle and the mystery issue showed, and your bottle delivery (`issue-<b>`) pushed and audited by its author.

## Week 4: Level up and show off

**Goal:** fix what the mystery issue found, build something new, get graded, and share what you learned.

**Do**
1. Fix in the pack whatever went wrong on the mystery issue, run it again, and re-run your eval set.
2. **Make one bigger improvement** from [Automate your pack](improving-your-pack.md#-automate-your-pack): run your pack headless from a script (🤖 Headless), or give it a tool through an MCP server you write (🔌 Tool Maker).
3. Pick at least three more [stretch goals](improving-your-pack.md#stretch-goals): for example splitting the pack into skills, a reviewer agent, labelled screenshots and video, an evidence gallery, `report.json`, an accessibility scan, or trying it on another repository you know.
4. Bump your pack's version and push it to your fork's `main`, push the delivery branch, and ask for a grade ([README, step 7](../README.md#step-7-get-graded)): the grader reads your pack from your fork. Grade it on the mystery issue's delivery if you can: it shows your pack works on something it wasn't built for.
5. **Demo day:** 10 to 15 minutes each. Show one run, one thing that went wrong and how you fixed it in the pack, your eval results, your bigger improvement, and your grade.

**Checkpoint:** your final version is on your fork's `main` and you've asked for a grade. Once the grade is merged, your pack's newest score shows on the [leaderboard](../LEADERBOARD.md).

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
| A rule keeps getting skipped | Scripts and hooks | ⭐ [Deterministic code vs AI judgement](deterministic-vs-ai.md), [Claude Code hooks](https://code.claude.com/docs/en/hooks) |
| Runs get slow or expensive | Tokens, models and subagents | ⭐ [Tokens, cost and choosing models](tokens-and-models.md), [costs](https://code.claude.com/docs/en/costs), [subagents](https://code.claude.com/docs/en/sub-agents) |
| Building your eval set | Evaluating agents | ⭐ [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents), [Stretch goals: Measure and grow](improving-your-pack.md#-measure-and-grow) |
| Running your pack from a script | Headless runs | ⭐ [Run Claude Code programmatically](https://code.claude.com/docs/en/headless) |
| Giving your pack a tool | MCP servers | ⭐ [Claude Code and MCP](https://code.claude.com/docs/en/mcp), [build an MCP server](https://modelcontextprotocol.io/docs/develop/build-server) |
| Choosing stretch goals | Reviewer agents, accessibility, mutation testing | [Stretch goals](improving-your-pack.md#stretch-goals) |
| Before asking for a grade | How you'll be scored | [How grading works](../grades/README.md), [rubric](../.claude/skills/grade-pack/rubric.md) |

## For facilitators

- **Setup:** send the ready-to-start checklist a few days before week 1, and offer a drop-in session for anyone who gets stuck. Installing tools can take a whole session for some people.
- **Weekly rhythm:** Monday's session sets the week's theme and goal. Wednesday is an open drop-in for anyone stuck or with questions. At 4pm on Friday, run the automated check on everyone's forks against the week's checkpoint, and send each person feedback on anything that doesn't look right, so they can align before the next week.
- **The bottle draw:** before week 3's Monday, check that every island-hopper fork has Issues turned on, then draw one chain through everyone (A's spec goes to B, B's to C, and the last to A), never pairs swapping with each other. Post it at the start of Monday's session. On Wednesday, answer any clarification still waiting for its author. In week 2, look over the specs at Friday's check: a spec that can't be proven is easier to fix before it's swapped.
- **Runtime evidence:** leave island-hopper's evidence recorder unpaced upstream: fixing it is part of week 2's block C. Have a fixed copy ready to show on Monday, and check at Friday's check that each fork's `main` has the fix and still passes `verify`.
- **Pairing:** pair people at the start of week 4 for swapping reviewer agents. Week 3's bottle chain already has everyone checking someone else's work.
- **Mystery issue:** post a small new spec at the start of week 3. Keep it the same size and style as the starter issue, and keep it out of sight until then, so packs can't be tuned to it.
- **Grading:** grade at the end of week 4. `/grade-pack` reads the pack from the participant's fork's `main`: participants never open a pull request. Until then, Friday's automated checks give the feedback.
- **Staffed mid-course?** Bench engineers may join a project before the end. Whatever they've finished stays useful: their pack, its notes and their reflections show what they can do. Grade their latest version before they go, if you can.
- **End of the course:** copy each finished pack in from its fork, and list them all in the marketplace in one commit ([README, step 6](../README.md#step-6-share-your-pack)), so they can be installed by name afterwards.
- **Prizes, if you like:** top of the leaderboard, Thriftiest (best result with the fewest tokens), Best Reflection and Best Bottle (the spec whose criteria were clearest to prove).
