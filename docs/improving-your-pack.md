# Improving your pack

`basic-delivery-pack` works, but it's one long set of instructions that trusts itself. This page has four parts:

- **[Your pack and the project's `AGENTS.md`](#your-pack-and-the-projects-agentsmd)**: what belongs in your pack, and what the project tells the agent.
- **[Required](#required-the-evidence-every-pack-must-leave)**: the evidence contract every pack must meet. This is what reviewers look for.
- **[Badges](#badges-and-how-to-prove-them)**: what earns each one, and where to leave the proof.
- **[Stretch goals](#stretch-goals)**: optional extras for when you want to go further. Pick whatever sounds fun.

Two companion guides go deeper: [Deterministic code vs AI judgement](deterministic-vs-ai.md) and [Tokens, cost and choosing models](tokens-and-models.md). New to the topics? See [Resources](resources.md).

## Your pack and the project's `AGENTS.md`

Your pack says **what to do** and **what proof to leave**. The project's [`AGENTS.md`](https://github.com/calum-tomeny-epam/island-hopper/blob/main/AGENTS.md) says **how** to do it in that project: the verify command, where tests live and how to record screenshots and video.

island-hopper's `CLAUDE.md` loads `AGENTS.md` into every Claude Code session, so the agent already knows these details. Your pack can say "run the project's verify command" and leave the details to `AGENTS.md`, rather than copying them in.

### The three evidence types

Every row of your criteria table names one of these. Your pack picks the type, in `plan.md` before any code, by the default rule below; a spec doesn't name it.

| Type | What it proves | In island-hopper |
| --- | --- | --- |
| **Test** | Automated, repeatable behaviour | Vitest, React Testing Library and Playwright tests |
| **Runtime observation** | It really works when running | Screenshots and a video of the running app, at desktop size and 320 px wide (`npm run evidence`) |
| **Static check** | The code is well formed | Lint and type-check lines in `verify.log` |

**The default rule.** A criterion about behaviour needs a test. A criterion a person can see needs a test **and** runtime evidence; a row with runtime evidence alone says why no test can do the job. A static check is enough only for criteria about the code itself. Where a spec adds a **proof note**, the evidence must show what the note asks for.

### For scripts: the block in `AGENTS.md`

Scripts and hooks don't get `CLAUDE.md` loaded, so `AGENTS.md` also has a small block they can read. The [evidence hook](examples/evidence-hook/) and the grader use it:

````markdown
```yaml evidence-adapter
stack: frontend
setup: npm ci && npx playwright install chromium
verify: npm run verify
runtime_evidence: screenshots/
```
````

## Required: the evidence every pack must leave

After a run, your fork must contain this folder, committed on the delivery branch:

```text
.verification/issue-<n>/
  report.md          Criteria table and run details
  ledger.md          Timeline of what the agent did
  verify.log         Full output of the project's verify command
  <runtime evidence> As AGENTS.md describes (island-hopper: screenshots/ and video/)
```

Don't commit the agent session itself (a transcript from `/export`). Your fork is public, and a session holds every command's output, which can include secrets, tokens and private paths.

Since week 1, your pack also writes `plan.md` and `tasks.md` in the same folder. They aren't scored as required evidence, but writing them before the code is the heart of spec-driven development, and it earns the 📐 Spec Driven badge.

| File | It must contain |
| --- | --- |
| `report.md` | **Run details:** the issue link, the pack's name and version, and the date. Token use and times you stepped in go in `NOTES.md` and your Reflection issue.<br>**Criteria table:** one row per acceptance criterion, with **Result** (`Met`, `Not met` or `Not verified`), **Evidence type** (`test`, `runtime` or `static`) and **Evidence** (a test name and file, a screenshot, a recorded request, or a log line).<br>**Also:** the files changed, and what wasn't verified and why. |
| `ledger.md` | One row per step: the time (UTC), the step, what the agent did, and the result. Append as you go, not at the end. |
| `verify.log` | The full output of the final run of the project's `verify` command, including whether it passed. |
| Runtime evidence | What `AGENTS.md` describes as runtime evidence. For island-hopper: screenshots and a video of the feature in the running app, at desktop size and 320 px wide. `npm run evidence` records both from a short walkthrough your pack writes (see island-hopper's `AGENTS.md`). The walkthrough is code: commit it with the change, in the implementation commit, even though `AGENTS.md` says "with the evidence". |

A criteria table looks like this:

```markdown
| # | Criterion | Result | Evidence type | Evidence |
| --- | --- | --- | --- | --- |
| 2 | Postcard text matches the example | Met | test | tests/component/Postcard.test.tsx › "shows the example postcard line by line" |
| 6 | Usable at 320 px | Met | runtime | screenshots/postcard-small-screen.png, video/copy-the-postcard-small-screen.webm |
| 7 | verify passes | Met | static | verify.log: lint, typecheck, 46 tests, build and 5 browser tests passed |
```

A ledger looks like this:

```markdown
| Time (UTC) | Step | Action | Result |
| --- | --- | --- | --- |
| 14:02 | Check the start | npm run verify | Passed, 38 tests |
| 14:09 | Tests first | Added tests/component/Postcard.test.tsx | 5 failing, as expected |
```

### Commit order

Commit the code and tests first: that's the **implementation commit**, the last commit that changes anything outside `.verification/`. Then commit the evidence after it, so the report and `verify.log` describe the final code. The grader checks that the code doesn't change after the evidence.

### Required rules

Your pack must follow these rules:

1. **No claim without evidence.** `Met` needs evidence from this run. If you're unsure, write `Not verified`.
2. **Every criterion has a test,** or a stated reason why it can't be tested automatically.
3. **Existing tests stay.** None deleted, skipped or weakened.
4. **Evidence is really committed.** Check with `git show --stat`, because a `.gitignore` rule can silently drop a file.
5. **Ask, don't guess.** Stop and ask when the issue is vague.
6. **Never push without permission.**
7. **Reflect.** After the run, raise a [Reflection issue](#reflection-issues) in this repository.

## A sensible workflow

This is what your pack does. The starter issue is written as a **spec** ([spec-driven development](https://github.com/github/spec-kit)): it says what and why, not how. Most good packs follow roughly these stages, and each one is a natural place for its own skill. Nothing here names a tool: the project-specific parts come from `AGENTS.md`.

| Stage | What happens |
| --- | --- |
| 1. Understand the spec | Read the issue. Restate the goal. List the requirements and acceptance criteria. Ask about anything marked `[NEEDS CLARIFICATION]` or vague. |
| 2. Check the start | Clean working tree, run the project's `setup` if needed, its `verify` passes, new branch. |
| 3. Spec to plan | Write `plan.md`: how each requirement will be met, which files change, and which evidence (and of which type) proves each criterion. Then `tasks.md`: a short ordered checklist, ticked off as you go. |
| 4. Tests first | Write the tests for each criterion and watch them fail. Record the failures in the ledger. |
| 5. Implement | Make the smallest change that makes the tests pass. |
| 6. Verify | Run the project's `verify` command and capture the runtime evidence `AGENTS.md` describes. |
| 7. Self-review | Read your own diff. Is anything out of scope? Were any tests weakened? |
| 8. Evidence | Commit the code and tests. Write the report, then commit the evidence folder and check it's all there. |
| 9. Pull request and reflect | Draft the pull request description (open it only when the person says yes). Say what went well, what didn't, and what to change, and raise a Reflection issue. |

## Badges and how to prove them

There are 16 badges, worth 4 points each in your grade, for up to five. You can earn five of them by doing the core weeks. The other 11 are for [stretch goals](#stretch-goals).

A badge needs proof the grader can open: doing the work isn't enough. When you [ask for a grade](../README.md#step-7-get-graded), you send a link to one delivery branch. The grader reads only these three places, so leave the proof in one of them:

- **Your delivery:** that one `issue-<n>` branch, in your **island-hopper** fork. Proof on any other branch isn't counted. In week 4, choose the mystery issue's branch if you can.
- **Your pack:** `main` in your **apm-marketplace** fork.
- **Your Reflection issue** for the pack version being graded. The grader finds it by [its title](#reflection-issues), so the version there must match.

The easiest way is to build the badge into your pack, so every delivery leaves the proof. Below, "evidence folder" means `.verification/issue-<n>/` on the branch you have graded.

The grader scores against the [rubric](../.claude/skills/grade-pack/rubric.md#d-stretch-badges-20), which lists all 16 as "stretch badges". If this page and the rubric ever differ, the rubric is right.

### Badges you earn in the core weeks

You don't need to do anything extra for these. Check that the proof is in the delivery you ask to have graded.

| Badge | What earns it | Where to leave the proof | Covered in |
| --- | --- | --- | --- |
| 📐 Spec Driven | `plan.md` and `tasks.md` came before the code, and the `[NEEDS CLARIFICATION]` item was raised with the person | Git history or `ledger.md` shows the order. A `ledger.md` row shows the question, who answered it and where | [Week 1, block D](curriculum.md#d-make-it-yours-2-hours) |
| 🧩 Modular | `/deliver-item` uses two or more skills, or a skill and an agent, such as the test designer. `/grill-spec` doesn't count | Your pack: each one listed under `includes:` in `apm.yml` | [Week 3, block B](curriculum.md#b-split-and-lock-2-hours) |
| 🧪 Test First | The new tests failed before the code was written | Git history (a tests-only commit before the code) or a `ledger.md` row with the failing run | [Week 3, block B](curriculum.md#b-split-and-lock-2-hours) |
| ⚙️ Deterministic Guard | Your pack ships a Python check or a hook that enforces a rule, such as the tests lock, and it ran | Your pack: the check. `ledger.md`: its output from the run | [Week 3, block B](curriculum.md#b-split-and-lock-2-hours) |
| 🤖 Headless | Your pack delivered an issue without the chat window (`claude -p` or the Agent SDK) | The script in your pack, and the run's output (`run.json`) in the evidence folder | [Week 3, block C](curriculum.md#c-run-it-headless-1-hour-15-minutes) |

### Stretch badges

Pick the ones that sound useful or fun. Each is explained below the table. The examples and their numbers are made up.

| Badge | What earns it | Where to leave the proof |
| --- | --- | --- |
| 🕵️ [Second Opinion](#second-opinion) | A reviewer agent or skill checked the diff or the report | Evidence folder: the reviewer's findings, for example in `review.md` |
| 🦷 [Bite Proof](#bite-proof) | The tests fail when the feature is removed, or mutation testing shows the same | Evidence folder: the failing output, for example in `bite-proof.log`. Then restore the feature, so `verify` passes again |
| ♿ [Accessibility Scout](#accessibility-scout) | An automated accessibility scan ran | Evidence folder: the scan's results |
| 🚢 [Smooth Sailing](#smooth-sailing) | Conventional commit messages, and a drafted pull request description with `Closes #<n>` | Git history, and the draft in the evidence folder |
| 📊 [Data Ready](#data-ready) | A `report.json` that matches `report.md` | Evidence folder: `report.json` |
| 📈 [Eval Runner](#eval-runner) | You ran your pack on a set of two or more practice issues, at least twice, such as before and after a change | Reflection issue or your pack's README: a table of criteria met, tokens and time for each issue |
| 🎙️ [Narrated](#narrated) | A video has a voiceover that goes criterion by criterion, in step with the screen, and claims nothing the video doesn't show | Evidence folder: the video, cited in the criteria table |
| 🧹 [Tidy Deckhand](#tidy-deckhand) | Servers were stopped and the working tree was left clean | `ledger.md`: a row with the check and its result |
| 🎭 [Personality](#personality) | Your pack has a distinct, fun voice, and the evidence stays factual | Your pack's skills, and the run's output |
| 🪙 [Token Wise](#token-wise) | Token use is recorded, and either compared with an earlier version or used to explain a model choice for a step | Reflection issue: the numbers and the comparison |
| 🔌 [Tool Maker](#tool-maker) | Your pack uses an MCP server you wrote | The server's code in your pack, or linked from its README. `ledger.md` or the run's output shows the call |

#### Second Opinion

- **Why:** the agent that did the work tends to believe its own report. A reviewer that never saw the work has only the evidence to go on.
- **Do:** add an agent that gets the diff and `report.md`, and nothing else from the run. Ask it to try to **disprove** each `Met`: does the cited test, screenshot or log line really show what the criterion says? If it finds a real problem, fix it, then run `verify` and write the report again.
- **Good proof:** a `review.md` with one line per criterion, saying agree or disagree and why, and what you did about each disagreement. "Looks good" isn't a finding.

#### Bite Proof

- **Why:** a test that still passes without the feature isn't testing it.
- **Do:** once the delivery is committed, take out the **behaviour** but keep the files: for example, make the Copy button do nothing. Run the tests and save the output, then undo the change with `git restore src` and run `verify` again. In island-hopper, use `npm run test` and `npm run test:e2e` for the failing run, because `verify` stops at the first problem, which might only be lint. Mutation testing does the same thing automatically, with many small breaks.
- **Good proof:** a `bite-proof.log` where the new tests fail on what they check, such as "expected 'Copied'". An import or build error only proves that a file is missing.

#### Accessibility Scout

- **Why:** some accessibility problems, such as a missing label or low contrast, are easy to miss by eye and easy for a tool to find.
- **Do:** scan the page in a browser test with [`@axe-core/playwright`](https://playwright.dev/docs/accessibility-testing), at the moment your feature is on screen. It's a new development dependency, so have your pack ask before adding it.
- **Good proof:** the scan's results saved in the evidence folder, such as `axe.json`, with the number of violations in `report.md`. A clean scan doesn't prove the page is accessible, so don't claim that it does.

#### Smooth Sailing

- **Why:** clear commits and a ready pull request let a reviewer follow the work without asking you.
- **Do:** start each commit message with its type, such as `test: cover postcard copy` and then `feat: add trip postcard`. Have your pack draft the pull request description, and open the pull request only if you say yes.
- **Good proof:** every commit on the branch follows the format, and a `pull-request.md` has a summary, the criteria table, links to the evidence and `Closes #<n>`.

#### Data Ready

- **Why:** a script can check or compare JSON. It can't reliably read a report written for people.
- **Do:** have your pack write `report.json` next to `report.md`, with the same run details and one entry per criterion. Generate one from the other, or check them with a script, so they can't disagree.
- **Good proof:** the same criteria, results and evidence in both files. The shape is up to you, for example:

```json
{
  "issue": 12,
  "pack": "ada-delivery-pack",
  "version": "0.3.4",
  "criteria": [
    { "id": 2, "result": "Met", "type": "test", "evidence": "tests/component/Postcard.test.tsx" }
  ]
}
```

#### Eval Runner

- **Why:** one good run can be luck. Running the same issues before and after a change shows whether the change helped, and whether it broke something else.
- **Do:** write two or more practice issues in the starter issue's style. Run your pack on all of them, change **one** thing in the pack, and run them all again. This tests whole deliveries. The [grill eval](examples/grill-eval/) in week 3's block D tests one skill, so it doesn't count on its own.
- **Good proof:** a table with a row for each issue in each version, and a sentence on what you concluded:

```markdown
| Pack version | Issue | Criteria met | Tokens | Time |
| --- | --- | --- | --- | --- |
| 0.3.3 | #14 | 5 of 7 | 410k | 19 min |
| 0.3.4 | #14 | 7 of 7 | 365k | 16 min |
```

#### Narrated

- **Why:** a voice tells the viewer what to look for, so they can check the claim as they watch.
- **Do:** turn each caption into speech with a text-to-speech tool and add it to the video with `ffmpeg`, or record it yourself. Say which criterion is on screen and what is happening. Then watch it once with the sound on, and check that the words and the picture match.
- **Good proof:** the criteria table cites the narrated video. If the voice says "copied" before the page does, or mentions something the video never shows, it's a false claim.

#### Tidy Deckhand

- **Why:** a leftover server can make the next run fail or test an old build, and stray files can end up in someone's commit.
- **Do:** at the end of the run, stop every server your pack started, and check that nothing is left. In island-hopper, port 4173 should be free. After the last commit, `git status --short` should print nothing.
- **Good proof:** a `ledger.md` row with what was checked and what it showed, such as "Port 4173 free. `git status --short`: only this ledger, committed next". "Cleaned up" doesn't show anything.

#### Personality

- **Why:** it's fun, and it's good practice at controlling tone without losing accuracy.
- **Do:** give your pack a voice in its skills, and say where it applies, such as messages and the final summary. Tell it to keep results, test names and numbers plain.
- **Good proof:** the voice is easy to spot in the run, and the facts are still exact. "Land ho! Criterion 2 is Met: `Postcard.test.tsx` passed" works. "All shipshape!" with no evidence doesn't.

#### Token Wise

- **Why:** you can only make a pack cheaper on purpose if you measure it.
- **Do:** record the tokens for each run, from `/usage` or `run.json`. Then do one of these:
  - **Compare versions:** the same issue on two versions of your pack, and what made the difference.
  - **Choose a model for a step:** for example, `model: haiku` for the agent that writes the report, because it only reorganises facts that are already in the logs. See [Tokens, cost and choosing models](tokens-and-models.md).
- **Good proof:** in your Reflection issue, the numbers and the reason. For example: "Moving the report to Haiku cut the cost from $1.90 to $1.55, and all 7 criteria were still Met". Cheaper but worse isn't a saving, so give the results too.

#### Tool Maker

- **Why:** a tool gives your pack one exact way to do a job, so it doesn't work out its own way each time.
- **Do:** write a small [MCP server](https://modelcontextprotocol.io/docs/develop/build-server) with one useful tool, such as one that checks the evidence folder and returns what's missing. Register it in the project's `.mcp.json`, and tell your skill when to call it.
- **Good proof:** `ledger.md` or the run's output shows the call and what came back, and the server's code is in your pack or linked from its README. Someone else's MCP server doesn't count.

## Stretch goals

All optional. Each one is a small addition to your pack, and most are things professional teams do every day. Some earn a [stretch badge](#stretch-badges), if you leave the proof.

### 🧩 Build it better

- **Split out more stages.** Week 3 gave the tests their own agent. Do the same for others, such as `read-issue`, `verify`, `write-evidence` or `reflect`, each as its own skill, and have `deliver-item` call them in order. List each new folder under `includes:` in `apm.yml`.
- **Add a reviewer agent.** A second agent reads only the diff and the report, and challenges every claim.
- **Try it on another repository.** Write an `AGENTS.md` for another repository you know, such as a small backend or a client project, and see whether your pack delivers an issue there without changes.
- **Add human checkpoints.** Pause for approval after the plan, and again before anything leaves the machine.
- **Set budgets and stop rules.** For example: stop after three failed `verify` runs, or if more than 10 files change. Then report clearly.

### 🧪 Test like a pro

- **Prove the tests bite.** Temporarily remove the feature and show the tests fail. Or go further with mutation testing ([Stryker](https://stryker-mutator.io/) supports Vitest).
- **Given / When / Then.** Turn each criterion into a behaviour scenario, then into a test.
- **Changed-line coverage.** Show that the new code is covered, rather than chasing a total percentage.
- **Accessibility scan.** Run [`@axe-core/playwright`](https://playwright.dev/docs/accessibility-testing) in the browser tests.
- **Visual regression.** Use Playwright's `toHaveScreenshot()` to catch unexpected visual changes.

### 🎬 Show, don't tell

Make the screenshots and video easy to check. island-hopper's `npm run evidence` does the recording; these goals are about your pack using it well.

- **Label the evidence.** Have your walkthrough call `caption('Criterion 4: copy the postcard')` before each step, and `highlight()` on the element being proved. Name each shot after its criterion, such as `c4-copied`, so the criteria table and the files match at a glance.
- **Add a voiceover.** The recorder makes silent videos. Have your pack turn each caption into speech with a text-to-speech tool and add it to the video with `ffmpeg`, or record the narration yourself. It describes the feature criterion by criterion, in step with what's on screen, and never claims more than the video shows (the 🎙️ Narrated badge).
- **Keyboard-only walkthrough.** Record a second walkthrough that uses only `Tab`, `Enter` and `Space`, so the video shows the feature working without a mouse, with visible focus.
- **Before and after.** Capture the same screen on `main` and on your branch, so a reviewer sees exactly what changed.
- **An evidence gallery.** Write `.verification/issue-<n>/index.html`: one section per criterion with its result, its screenshots and its video. A reviewer opens one file instead of a folder.
- **Check the pictures.** Claude can read images. Have a reviewer agent open every screenshot cited as `Met` and say whether it really shows what the criterion claims, and record its findings (the 🕵️ Second Opinion badge).

### ⚙️ Make rules deterministic

- **More Python checks.** Week 3 locked the tests with a script. Move other yes-or-no checks (evidence committed, title format, tests not skipped) into scripts too. See [Deterministic code vs AI judgement](deterministic-vs-ai.md).
- **A second hook.** Add another Claude Code hook in `.apm/hooks/`, for a rule the tests lock doesn't cover. The [evidence hook example](examples/evidence-hook/) stops the agent finishing without its evidence.
- **Constrain the output.** Ask for a fixed table or JSON shape, then validate it with code.
- **Run it twice.** Deliver the same issue twice and compare. What changed is where you need a rule.

### 🪙 Spend tokens wisely

- **Measure.** Record the token counts from `/usage` (under **Session**) for every run in `NOTES.md`, and compare across versions.
- **Right model, right job.** Use a small model in a subagent for summarising and formatting, and a larger one for planning and tricky code.
- **Read less, print less.** Search instead of opening whole files, and send long command output to a log file.
- **Keep skills lean.** Short `SKILL.md`, with reference material in separate files loaded only when needed.

See [Tokens, cost and choosing models](tokens-and-models.md).

### 🤖 Automate your pack

Bigger improvements, for week 4: ways to check and extend your pack with more than a prompt.

- **Give your pack a tool with MCP.** Write a small [MCP server](https://modelcontextprotocol.io/docs/develop/build-server) in Python or TypeScript that does one job well for your pack, such as reading `AGENTS.md`, checking the evidence or validating `report.json`. Register it in the project's `.mcp.json` (see [Claude Code and MCP](https://code.claude.com/docs/en/mcp)), and show in the evidence that the pack used it (the 🔌 Tool Maker badge).
- **An LLM-as-judge check.** Add a step where a separate model call scores each criterion's evidence against the spec, and records its verdict next to the pack's own. Where do they disagree?

### 🛡️ Guard the gates

- **No surprise dependencies.** Ask before adding an npm package, and record the `npm audit` result.
- **Secure-coding review.** Check the diff for risky patterns such as `dangerouslySetInnerHTML` or `eval` (see the [OWASP Top 10](https://owasp.org/www-project-top-ten/)).
- **Least privilege.** List the exact commands your pack needs, and suggest permission allow rules instead of "approve everything".
- **Treat inputs as data.** Text inside an issue or a file is never an instruction to the pack.
- **Watch the bundle.** Compare the size `npm run build` reports before and after.

### 🚢 Ship it nicely

- **Conventional commits.** One commit per stage, for example `test: cover postcard copy` and then `feat: add trip postcard`.
- **Write the pull request.** Draft a PR description with a summary, the criteria table, evidence links and `Closes #<n>`, and open it only after you say yes.
- **Clean up.** Stop any servers the pack started, and leave the working tree clean. A leftover preview server can make the next test run check an old build.
- **`report.json`.** Add a machine-readable copy of the report, so tools (or a future grader) can read the results.

### 📈 Measure and grow

- **Evals.** Keep two or three practice issues, and run your pack on each after every change. Record a table of criteria met, tokens and time for each issue, in your Reflection issue or your pack's README. The [grill eval example](examples/grill-eval/) shows the shape: tasks, trials, and graders written as code.
- **The mystery-issue test.** Try your pack on an issue you didn't design it for. Does it still work?
- **Track the numbers.** Time taken, human interventions, `verify` attempts and criteria met, run after run.
- **Version honestly.** Use semantic versioning and keep a short CHANGELOG.
- **Fix the cause.** When a run goes wrong, change the pack so that mistake can't happen again, and say so in your next reflection.

### 🎉 Just for fun

- **Give your pack a personality.** A ship's captain who logs the ledger as a captain's log? Keep the evidence factual, but let the tone be yours.
- **Celebrate.** End the run with a little ASCII postcard or a summary banner.
- **Trade packs.** Run a friend's reviewer agent against your delivery, or yours against theirs.

## Reflection issues

Title format:

```text
Reflection: <pack-name> v<version> on <github-user>/island-hopper#<issue-number>
```

For example: `Reflection: alice-delivery-pack v0.2.0 on alice/island-hopper#3`.

Your pack creates it, after showing you the text and asking first. Don't raise it by hand. There's no file to keep: the text goes straight into the issue.

```sh
gh issue create --repo calum-tomeny-epam/apm-marketplace \
  --title "Reflection: alice-delivery-pack v0.2.0 on alice/island-hopper#3" \
  --body "<the text you approved>"
```

A Reflection is the run's suggestion for how the pack could be improved, based on what happened. A good one covers:

- the result for each acceptance criterion
- what went well and what went wrong, with evidence
- how many times a human had to step in, and why
- how long the run took
- one or two concrete changes to make to the pack next
