# Improving your pack

`basic-delivery-pack` works, but it's one long set of instructions that trusts itself. This page has three parts:

- **[Your pack and the project's `AGENTS.md`](#your-pack-and-the-projects-agentsmd)**: what belongs in your pack, and what the project tells the agent.
- **[Required](#required-the-evidence-every-pack-must-leave)**: the evidence contract every pack must meet. This is what reviewers look for.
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

## Stretch goals

All optional. Each one is a small addition to your pack, and most are things professional teams do every day.

### Badges and how to prove them

Some goals earn a badge, worth 4 points each in your grade, for up to five. A badge needs proof the grader can open: doing the work isn't enough. The grader reads the delivery branch you ask to have graded, its Reflection issue, and your pack, so leave the proof there. In the table, "evidence folder" means `.verification/issue-<n>/` on that branch.

| Badge | What earns it | Where to leave the proof |
| --- | --- | --- |
| 🧩 Modular | `/deliver-item` uses two or more skills, or a skill and an agent. `/grill-spec` doesn't count | Your pack: each one listed under `includes:` in `apm.yml` |
| 🕵️ Second Opinion | A reviewer agent or skill checked the diff or the report | Evidence folder: the reviewer's findings, for example in `review.md` |
| 🧪 Test First | The new tests failed before the code was written | Git history (tests committed before the code) or a `ledger.md` row with the failing run |
| 🦷 Bite Proof | The tests fail when the feature is removed, or mutation testing shows the same | Evidence folder: the failing output, for example in `bite-proof.log`. Then restore the feature, so `verify` passes again |
| ♿ Accessibility Scout | An automated accessibility scan ran | Evidence folder: the scan's results |
| 🚢 Smooth Sailing | Conventional commit messages, and a drafted pull request description with `Closes #<n>` | Git history, and the draft in the evidence folder |
| 📊 Data Ready | A `report.json` that matches `report.md` | Evidence folder: `report.json` |
| 📈 Eval Runner | You ran your pack on a set of two or more practice issues, at least twice, such as before and after a change | Reflection issue or your pack's README: a table of criteria met, tokens and time for each issue |
| 🎙️ Narrated | A video has a voiceover that goes criterion by criterion, in step with the screen, and claims nothing the video doesn't show | Evidence folder: the video, cited in the criteria table |
| 🧹 Tidy Deckhand | Servers were stopped and the working tree was left clean | `ledger.md`: a row with the check and its result |
| 🎭 Personality | Your pack has a distinct, fun voice, and the evidence stays factual | Your pack's skills, and the run's output |
| 📐 Spec Driven | `plan.md` and `tasks.md` came before the code, and the `[NEEDS CLARIFICATION]` item was raised with the person | Git history or `ledger.md` shows the order, and a `ledger.md` row shows the question |
| ⚙️ Deterministic Guard | Your pack ships a Python check or a hook that enforces a rule, and it ran | Your pack: the check. Evidence folder: its output, or a `ledger.md` row |
| 🪙 Token Wise | Token use is recorded, and either compared with an earlier version or used to explain a model choice for a step | Reflection issue: the numbers and the comparison |
| 🤖 Headless | Your pack delivered an issue without the chat window (`claude -p` or the Agent SDK) | The script in your pack, and the run's output (`run.json`) in the evidence folder |
| 🔌 Tool Maker | Your pack uses an MCP server you wrote | The server's code in your pack, or linked from its README. `ledger.md` or the run's output shows the call |

The grader scores against the [rubric](../.claude/skills/grade-pack/rubric.md#d-stretch-badges-20). If this table and the rubric ever differ, the rubric is right.

### 🧩 Build it better

- **Split it into skills.** Give each stage its own skill (`read-issue`, `plan-tests`, `verify`, `write-evidence`, `reflect`), and have `deliver-item` call them in order. List each new folder under `includes:` in `apm.yml`. It earns 🧩 Modular. `/grill-spec` doesn't count, because it isn't part of the delivery.
- **Add a reviewer agent.** A second agent reads only the diff and the report, and challenges every claim.
- **Try it on another repository.** Write an `AGENTS.md` for another repository you know, such as a small backend or a client project, and see whether your pack delivers an issue there without changes.
- **Add human checkpoints.** Pause for approval after the plan, and again before anything leaves the machine.
- **Set budgets and stop rules.** For example: stop after three failed `verify` runs, or if more than 10 files change. Then report clearly.

### 🧪 Test like a pro

- **Tests first, provably.** The process already says tests first. Make it checkable: commit the failing tests before the code, so git history shows them failing (the 🧪 Test First badge). A test that has never failed might not test anything.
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

- **Python checks.** Move yes-or-no checks (evidence committed, title format, tests not skipped) into scripts. See [Deterministic code vs AI judgement](deterministic-vs-ai.md).
- **Hooks.** Ship a Claude Code hook in `.apm/hooks/` so a rule runs whether or not the agent remembers it. Start from the [evidence hook example](examples/evidence-hook/).
- **Constrain the output.** Ask for a fixed table or JSON shape, then validate it with code.
- **Run it twice.** Deliver the same issue twice and compare. What changed is where you need a rule.

### 🪙 Spend tokens wisely

- **Measure.** Record the token counts from `/usage` (under **Session**) for every run in `NOTES.md`, and compare across versions.
- **Right model, right job.** Use a small model in a subagent for summarising and formatting, and a larger one for planning and tricky code.
- **Read less, print less.** Search instead of opening whole files, and send long command output to a log file.
- **Keep skills lean.** Short `SKILL.md`, with reference material in separate files loaded only when needed.

See [Tokens, cost and choosing models](tokens-and-models.md).

### 🤖 Automate your pack

Bigger improvements, for week 4: ways to run, check and extend your pack with more than a prompt.

- **Run it headless.** Write a small script that runs your pack on your own machine without the chat window, with [`claude -p`](https://code.claude.com/docs/en/headless). Point it at your practice issues, so you can re-run the whole set after every change and compare the results without sitting through each run (the 🤖 Headless badge). Two things to decide: which tools it may use (`--allowedTools`), and what it does with the `[NEEDS CLARIFICATION]` question when there's nobody to ask. Recording it as an open question in the report is better than guessing.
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
