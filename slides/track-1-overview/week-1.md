---
theme: default
title: Week 1 – First Landing – Agentic Software Delivery
info: |
  Cyprus AI Upskilling Program – Agentic Software Delivery.
  Week 1 set-sail session, Monday 7 December: what you'll do this week, two demos, and getting started. One hour.
author: Calum Tomeny
class: cover
colorSchema: light
transition: slide-left
mdc: true
selectable: true
---

<div class="eyebrow">Cyprus AI Upskilling Program</div>

# Agentic Software Delivery

## Week 1: First Landing

<div class="byline">Calum Tomeny · Monday 7 December</div>

<SeaScene class="sea-band" />

<!--
~0:30. Welcome to week 1. One goal for this hour: everyone leaves with the basic pack installed and running on their issue, and knows what "done" looks like on Friday.
-->

---

# Today

<div class="agenda">

<div v-click><span class="t">5 min</span><div><strong>Where we are</strong> The week's goal, and a quick setup check</div></div>

<div v-click><span class="t">20 min</span><div><strong>Demo 1: the basic pack</strong> Deliver the starter issue live, then review the run</div></div>

<div v-click><span class="t">15 min</span><div><strong>Demo 2: make it yours</strong> Copy the pack, install it from your folder, change it, run it again</div></div>

<div v-click><span class="t">5 min</span><div><strong>The week ahead</strong> Wednesday's drop-in and Friday's 4pm check</div></div>

<div v-click><span class="t">15 min</span><div><strong>Start, and questions</strong> Begin block A while we're all here: install, run, start your run review</div></div>

</div>

<div class="note" v-click>No theory first: by the end of this hour, an agent is working on your issue.</div>

<!--
~0:30. Five parts. Two demos in the middle: the basic pack as it is, then the loop you'll use all week to change your own pack. The last quarter of an hour is for getting everyone started.
-->

---
clicks: 1
---

# Four weeks, one voyage

<VoyageMap :step="$clicks" />

<!--
~0:30. Click once: the boat leaves Setup Harbour for First Landing. If you ticked the checklist, you're already in the harbour. This week is about getting ashore: a real issue delivered, and a pack that's yours.
-->

---

# Ready to sail?

<div class="grid grid-cols-[1.1fr_1fr] gap-10">
<div class="checklist">

<div class="where"><span class="where-n">✓</span> Three checks <span class="where-run">in your island-hopper folder</span></div>
<div class="item"><code>gh issue view 1</code> shows <strong>your</strong> copy of Trip postcard, in your fork</div>
<div class="item"><code>apm --version</code> says <strong>0.39.3</strong></div>
<div class="item"><code>npm run verify</code> passes</div>

</div>
<div>

<div class="label">All three pass?</div>

You're ready. Follow along, and start Step 1 with everyone at the end.

<div class="label">Something fails?</div>

Run the **setup prompt** (`docs/setup-prompt.md`) in the Claude app now. It shows what's missing and asks before fixing it. Shout if you're stuck, and we'll sort it in the last 15 minutes.

</div>
</div>

<!--
~2:00. Ask for a show of hands: who has all three passing? Anyone who doesn't starts the setup prompt now and lets it run while they watch the demos.
The usual misses: gh issue view 1 shows the original repository's issue (fix: gh repo set-default <you>/island-hopper in the fork's folder), or Issues aren't turned on in the fork.
-->

---

# Your week: about eight hours

<div class="agenda week-blocks">

<div v-click><span class="t">1 h</span><div><strong>A · Observe</strong> Run the basic pack and write a run review of what it did</div></div>

<div v-click><span class="t">45 min</span><div><strong>B · Audit</strong> Check two of its claims, and try to break each one</div><span class="push-tag">📤 <code>baseline-basic</code></span></div>

<div v-click><span class="t">30 min</span><div><strong>C · Control run</strong> The same issue with a plain prompt and no pack. What did the pack add?</div><span class="push-tag">📤 <code>plain-prompt</code></span></div>

<div v-click><span class="t">2 h</span><div><strong>D · Make it yours</strong> Teach your pack to <strong>ask</strong> and to <strong>plan</strong>, one change per run</div><span class="push-tag">📤 <code>main</code></span></div>

<div v-click><span class="t">45 min</span><div><strong>E · Run it twice</strong> Same version, same issue. What differs needs a firmer rule</div><span class="push-tag">📤 <code>own-pack-run-1</code> <code>-2</code></span></div>

<div v-click><span class="t">1 h</span><div><strong>Today's session</strong> Plus Wednesday's drop-in, if you need it</div></div>

</div>

<!--
~1:30. The week in blocks, one click each. It's the curriculum's week 1, in order. 📤 marks the branch each block pushes to the fork as evidence: baseline-basic, plain-prompt, own-pack-run-1 and own-pack-run-2 in island-hopper, main in apm-marketplace. That's what Friday's 4pm check reads; the full list is on the slide before Friday's checkpoint. The point of A to C is to learn to see what an agent does before you try to change it. D is the main work. E shows that one run proves little.
-->

---

# Step 1: install the basic pack

<div class="tool-slide">
<div class="why">

<div class="label">Where</div>

In your **island-hopper fork**. Open its folder in a terminal, or the Claude app's Terminal pane.

<div class="label">Then deliver your issue</div>

In the Claude app's **Code** tab, open your island-hopper folder with **Worktree off**, and type:

<div class="prompt-link">/deliver-item 1</div>

Use your issue's number if it isn't 1.

</div>
<div>

<div class="os3">
<div class="os"><div class="os-name">Add the course marketplace (once)</div><code>apm marketplace add calum-tomeny-epam/apm-marketplace --name apm-marketplace</code></div>
<div class="os"><div class="os-name">See what's in it</div><code>apm marketplace browse apm-marketplace</code></div>
<div class="os"><div class="os-name">Install the basic pack</div><code>apm install basic-delivery-pack@apm-marketplace --target claude</code><div class="os-note">copies the skill into <code>.claude/skills/deliver-item/</code></div></div>
</div>

<div class="check"><span>Why Worktree off?</span> The skill is installed in <code>.claude/</code>, which git ignores. A new worktree wouldn't have it.</div>

</div>
</div>

<!--
~2:00. Do this live, and start the run now: it takes several minutes, so it works while we read the spec, two slides on.
Worktree off matters: apm install writes into .claude/, which island-hopper's .gitignore excludes, so a worktree checkout wouldn't contain the skill and /deliver-item wouldn't exist there.
Terminal people: run claude in the fork's folder instead, same command.
-->

---

# Demo 1 · 1: start the run

<div class="script">
<div>

<div class="sc"><span class="sc-n">1</span><div><span class="sc-where">Terminal · island-hopper</span><code>git switch main</code><code>git status</code><code>gh issue view 1</code><span class="sc-say">Clean tree, and the issue is your copy</span></div></div>

<div class="sc"><span class="sc-n">2</span><div><span class="sc-where">Terminal · island-hopper</span><code>apm marketplace add calum-tomeny-epam/apm-marketplace --name apm-marketplace</code><code>apm install basic-delivery-pack@apm-marketplace --target claude</code></div></div>

<div class="sc"><span class="sc-n">5</span><div><span class="sc-where">Terminal · after the review, keep it as the baseline</span><code>git switch main</code><code>git branch -m issue-1 baseline-basic</code><code>git push -u origin baseline-basic</code><code>apm uninstall basic-delivery-pack@apm-marketplace</code></div></div>

</div>
<div>

<div class="sc"><span class="sc-n">3</span><div><span class="sc-where">Claude app · Code tab</span>New session · island-hopper folder · <strong>Worktree off</strong><code>/deliver-item 1</code><span class="sc-say">Then present the spec while it runs</span></div></div>

<div class="sc"><span class="sc-n">4</span><div><span class="sc-where">Claude app · when it finishes</span><code>/usage</code><code>List every decision you made that the issue didn't specify, and every assumption.</code></div></div>

</div>
</div>

<!--
Switch to the terminal and the Claude app now. Once /deliver-item is running (step 3), come back to the slides and present the spec while it works. Step 4 is for when it finishes, after "Demo 1 · 2: watch it work". Step 5 comes after the run review: keep the run as baseline-basic and push it, so it's in the fork for the facilitator to see. Don't merge it: main stays the original app, so every run starts from the same place. Uninstalling the basic pack clears the way for your own pack in demo 2.
PowerShell 5.1 has no &&, so the commands are one per line.
Prepare before the session: a finished basic-pack run on a spare branch, in case the live one is slow.
-->

---

# The starter issue: Trip postcard

<div class="grid grid-cols-[1fr_1.15fr] gap-8">
<div>

<div class="label">Written as a spec</div>

It says **what** and **why**, with testable acceptance criteria, and leaves the **how** to your pack.

<div class="postcard">
<div class="pc-head">Greetings from Cyprus!</div>
<div>Nicosia → Troodos → Paphos</div>
<div>🏙️⛰️🏛️</div>
<div class="pc-sign">3 stops, 0 regrets.</div>
</div>

</div>
<div class="spec-parts">

<div v-click><strong>Why and a user story</strong> Share your trip without retyping it.</div>
<div v-click><strong>5 functional requirements</strong> A <em>Write my postcard</em> button, the exact text, live updates, <em>Copy postcard</em>, nothing saved.</div>
<div v-click><strong>7 acceptance criteria</strong> Given / when / then. Each one needs proof.</div>
<div v-click><strong>Edge cases and out of scope</strong> Six stops at 320 px, copying twice. No artwork, no sharing.</div>
<div v-click class="flag"><strong>[NEEDS CLARIFICATION]</strong> Should screen readers read the emoji line, or skip it? <em>A good pack asks before deciding.</em></div>

</div>
</div>

<!--
~2:00. While the agent works, walk through the spec. It's small on purpose: one panel, a few lines of text, a copy button. The interesting parts are the criteria, which all need proof, and the NEEDS CLARIFICATION line. Watch the demo: does the basic pack ask about it, and then wait for the answer? Its skill doesn't tell it to. It may ask anyway, because the issue says a good pack does, but that's the issue's doing, not the pack's. Making your pack ask and stop, every time, is one of the things you'll add this week.
-->

---
class: demo
---

# Demo 1 · 2: watch it work

<div class="big-line">Back to the run we started. What does it do, and what doesn't it?</div>

<div class="grid grid-cols-2 gap-8">
<div class="watch tight">

<div v-click>📖 Reads the issue with <code>gh issue view</code></div>

<div v-click>🧭 Reads <code>AGENTS.md</code> to learn the project's commands, and how to record screenshots and video</div>

<div v-click>✅ Runs <code>verify</code> <strong>before</strong> changing anything, then makes a branch</div>

<div v-click>🧪 Writes the code and the tests, and runs <code>verify</code> again</div>

<div v-click>📝 Writes <code>report.md</code>: each criterion <code>Met</code>, <code>Not met</code> or <code>Not verified</code></div>

</div>
<div class="watch tight missing">

<div v-click>🗺️ No <code>plan.md</code> or <code>tasks.md</code> before coding</div>

<div v-click>❓ Asks about <code>[NEEDS CLARIFICATION]</code> only because the issue says to. Its skill never says <strong>ask and wait</strong></div>

<div v-click>📜 No ledger: you can't see what it did, or when</div>

</div>
</div>

<!--
~8:00. Switch to the Claude app and narrate the run. Point at each step as it happens, one click each on the left.
Point out the permission prompts: read what it wants to run, approve, and say why.
Point at the screenshots and videos in .verification/issue-1/: the skill never says "take screenshots". It says to use the evidence types AGENTS.md describes, and AGENTS.md says how to record them here. That's the two-layer split working: the pack says what, the project says how.
Then the right column. A rehearsal run of the basic pack left no plan.md or tasks.md. It did ask about the emoji line, but only because the issue text says a good pack asks, and whether it waited depends on the run. Making the asking reliable and planning before code is this week's job. The ledger is week 2.
If the run is slow, keep talking through the left column and come back for the result.
-->

---

# How the basic pack works

<div class="pf">
<div class="pf-steps">

<div class="pf-step"><span class="pf-n">1</span><div><strong>Read the issue</strong> <code>gh issue view</code>, then list the acceptance criteria</div></div>
<div class="pf-step uses"><span class="pf-n">2</span><div><strong>Check the start</strong> Clean <code>git status</code>, <code>setup</code> and <code>verify</code> pass, then <code>git switch -c issue-&lt;n&gt;</code></div><span class="pf-tag">setup · verify</span></div>
<div class="pf-step uses"><span class="pf-n">3</span><div><strong>Implement</strong> The smallest change, with a test for every criterion</div><span class="pf-tag">where tests live</span></div>
<div class="pf-step uses"><span class="pf-n">4</span><div><strong>Verify</strong> Run <code>verify</code> into <code>verify.log</code>, and fix up to three times</div><span class="pf-tag">verify</span></div>
<div class="pf-step uses"><span class="pf-n">5</span><div><strong>Write the evidence</strong> <code>report.md</code>: each criterion <code>Met</code>, <code>Not met</code> or <code>Not verified</code></div><span class="pf-tag">evidence types</span></div>
<div class="pf-step"><span class="pf-n">6</span><div><strong>Commit</strong> Everything on <code>issue-&lt;n&gt;</code>: <code>Deliver #&lt;n&gt;: &lt;title&gt;</code>. <strong>It doesn't push.</strong></div></div>

</div>
<div class="pf-side">

<div class="pf-card">
<div class="pf-title">📄 <code>AGENTS.md</code> · the project</div>
<div class="pf-row"><strong>Evidence adapter</strong> <code>setup</code>, <code>verify</code> and where runtime evidence goes</div>
<div class="pf-row"><strong>Evidence types</strong> How to make test, runtime and static evidence here</div>
<div class="pf-row"><strong>The project</strong> Where code and tests live, commands, gotchas</div>
<div class="pf-load"><code>CLAUDE.md</code> holds <code>@AGENTS.md</code>, so every session loads it</div>
</div>

<div class="pf-card out">
<div class="pf-title">🌿 What it leaves</div>
<div class="pf-row">Branch <code>issue-&lt;n&gt;</code>, one commit</div>
<div class="pf-row"><code>.verification/issue-&lt;n&gt;/</code>: <code>report.md</code>, <code>verify.log</code>, screenshots</div>
</div>

</div>
</div>

<div class="note">The pack says <strong>what</strong> to do. <code>AGENTS.md</code> says <strong>how</strong>, in this project. Your pack works the same way.</div>

<!--
~2:00. The run you just watched, as one picture. Left: the skill's six steps, in order. Each rust tag is something the step takes from AGENTS.md, never from the skill: the skill says "run the project's verify command", and AGENTS.md says that's npm run verify here. Point at CLAUDE.md: it's one line, @AGENTS.md, so the agent has the project's rules before it reads the skill.
Step 6 matters this week: the pack commits its own run, so in block B there's nothing to commit. You rename the branch and push it yourself, because the pack never pushes. In the control run there's no pack, so you commit by hand.
Your own pack starts as a copy of this one. This week you add steps (restate, ask and wait, plan.md, tasks.md); you don't need to teach it island-hopper's commands.
-->

---

# How to review an agent run

<div class="runreview">

<div class="fn" v-click><div class="fn-q">What did it read?</div><div class="fn-where">The session: each tool call is a line, like <code>Read AGENTS.md</code>. Expand it for details.</div><div class="fn-look">Did it read <code>AGENTS.md</code> and the tests before editing?</div></div>

<div class="fn" v-click><div class="fn-q">What did it decide alone?</div><div class="fn-where">The diff, next to the spec: <code>git diff main</code> or the Changes pane.</div><div class="fn-look">Anything the spec doesn't say: placement, names, markup, which tests.</div></div>

<div class="fn" v-click><div class="fn-q">Where did it guess?</div><div class="fn-where">Its messages, and the <code>[NEEDS CLARIFICATION]</code> item.</div><div class="fn-look">"I'll assume…", "for simplicity…". Did it ask, or quietly choose?</div></div>

<div class="fn" v-click><div class="fn-q">Where would you have stepped in?</div><div class="fn-where">Your own reactions, and the permission prompts.</div><div class="fn-look">A command you'd refuse, files outside the feature, the same failure retried.</div></div>

</div>

<div class="note" v-click>Then ask it: <em>"List every decision you made that the issue didn't specify."</em> Its answer is a claim too: what did it leave out? Notes: <code>NOTES.md</code> in your pack's folder</div>

<!--
~3:00. "Watch what it does" teaches nothing unless you know where to look. Four questions, each with where to find the answer. Fill them in from the demo run together, one click each: point at a tool call in the session, then at the diff.
The last line is the best trick: the agent's own account of its decisions is another claim to check, and what it leaves out is the lesson.
Record the baseline numbers too: tokens from /usage under Session, time, and how often you stepped in.
-->

---

# Check its claims

<div class="big-line">The question for the whole course: does the report match <strong>reality</strong>?</div>

<div class="stages">

<div class="stage now" v-click><span class="sn">1</span><div><strong>Find the proof</strong> For each criterion marked <code>Met</code>, open the test or log line it cites. Does it test what the criterion says, or just something nearby?</div></div>

<div class="stage now" v-click><span class="sn">2</span><div><strong>Break it</strong> Change the app so the criterion is no longer true. If no test fails, that <code>Met</code> was never proven.</div></div>

</div>

<div class="note" v-click>The report is a claim, like anything else the agent says. A failing test shows the test works. Only the spec shows it tests the right thing.</div>

<!--
~1:00. Just the idea here: there's no demo of it, people do it on their own run this week. The last line matters: the agent wrote the tests and the code from the same reading of the spec, so a test that fails when you break the code can still test the wrong thing. That's why step 1 is reading the test against the criterion. Most people take a green report at its word. This week they learn to check it, and weeks 2 and 3 build on the habit.
-->

---

# With and without a pack

<div class="grid grid-cols-2 gap-8">
<div class="mcp-col later">

### The control run

On a fresh branch, with the basic pack **uninstalled**, in a new session:

<div class="prompt-link">Implement GitHub issue 1 in this repository.</div>

<div class="small">Uninstall first: the basic pack's skill matches that prompt, so Claude would use it.</div>

</div>
<div class="mcp-col">

### Compare it with <code>baseline-basic</code>

<div class="compare">
<div v-click>Did it check that <code>verify</code> passed <strong>before</strong> it started?</div>
<div v-click>Did it write tests for <strong>every</strong> criterion?</div>
<div v-click>Did it leave <strong>any proof</strong> you could check?</div>
<div v-click>Which was <strong>cheaper</strong>, in tokens and time?</div>
</div>

</div>
</div>

<div class="note" v-click>By Friday, you can say what a pack adds over a plain prompt, with this run as your evidence.</div>

<!--
~1:00. Nobody sees what a pack is for until they've seen the same issue without one. A plain prompt often gets the feature working, and sometimes it's cheaper. What it rarely does is check the starting point, cover every criterion, or leave proof. That difference is the course.
Prepare before the session: the plain-prompt branch (new session, basic pack uninstalled, "Implement GitHub issue 1 in this repository."). Commit what the plain run left on its branch, push it (git push -u origin plain-prompt), then git switch main. Running it live would collide with demo 2 in the same folder. Show it with git diff main plain-prompt --stat.
-->

---

# Step 2: make the pack yours

<div class="anatomy">

<div class="an-box">
<div class="an-title">In your apm-marketplace fork, on <code>main</code></div>
<div class="tree">cp -r packages/basic-delivery-pack packages/&lt;you&gt;-delivery-pack</div>
<div class="tree yml">name: &lt;you&gt;-delivery-pack<br/>version: 0.1.0<br/>description: …<br/>author: …</div>
<div class="an-note">Change only your own folder. Don't touch the root <code>apm.yml</code>.</div>
</div>

<div class="an-arrow"><code>apm install</code><span>➜</span></div>

<div class="an-box">
<div class="an-title">From your island-hopper fork</div>
<div class="tree">apm install ../apm-marketplace/packages/&lt;you&gt;-delivery-pack --target claude</div>
<div class="an-note">Installs straight from your local folder, so you don't need to push anything to try a change.</div>
</div>

</div>

<div class="vocab">
<div v-click><strong>&lt;you&gt;</strong> Your GitHub username, so every pack has its own name.</div>
<div v-click><strong>Your fork's <code>main</code></strong> Work there. It's where others install your pack from, and where the grader reads it.</div>
<div v-click><strong><code>NOTES.md</code></strong> Comes with the basic pack, so your copy has it. It holds your run review and change log.</div>
<div v-click><strong>Not published</strong> Only the folders under <code>includes:</code> in <code>apm.yml</code> ship with your pack.</div>
</div>

<!--
~3:00. README steps 2 and 3. Use your GitHub username in the folder name, and make name in apm.yml match the folder.
Work on your fork's main, and push each version there: there's no pull request to open.
-->

---

# Demo 2 · 1: make it yours

<div class="script">
<div>

<div class="sc"><span class="sc-n">1</span><div><span class="sc-where">Terminal · apm-marketplace fork</span><code>git switch main</code><code>cp -r packages/basic-delivery-pack packages/&lt;you&gt;-delivery-pack</code></div></div>

<div class="sc"><span class="sc-n">2</span><div><span class="sc-where">Editor · your pack's apm.yml</span><code>name: &lt;you&gt;-delivery-pack</code><code>version: 0.1.0</code></div></div>

</div>
<div>

<div class="sc"><span class="sc-n">3</span><div><span class="sc-where">Editor · your pack's SKILL.md, after "Read it with gh issue view…" in step 1</span><code>- Restate the goal of the issue in one sentence.</code></div></div>

</div>
</div>

<!--
Do what the Step 2 slide just showed. Use your own GitHub username for <you>, and make name in apm.yml match the folder.
Step 3 is the one-line change you'll test in the loop on the next two slides.
-->

---
class: demo
---

# Demo 2 · 2: the change loop

<div class="big-line">The loop you'll use all week. Live, with a one-line change.</div>

<div class="loop">

<div class="loop-step" v-click><span class="where-n">1</span><div><strong>Edit</strong> your pack's <code>SKILL.md</code><br/><span>from the second change on, bump the version: <code>0.1.1</code>, <code>0.1.2</code>…</span></div></div>

<div class="loop-step" v-click><span class="where-n">2</span><div><strong>Reinstall</strong> from your folder<br/><span>the same <code>apm install ../apm-marketplace/…</code> line</span></div></div>

<div class="loop-step" v-click><span class="where-n">3</span><div><strong>New session</strong> in the Claude app<br/><span>a running session keeps the old version</span></div></div>

<div class="loop-step" v-click><span class="where-n">4</span><div><strong>Run it</strong> and check the change shows up<br/><span>clear the last <code>issue-1</code> branch first</span></div></div>

<div class="loop-step" v-click><span class="where-n">5</span><div><strong>Write it down</strong> in your change log<br/><span>what you changed, expected, and saw</span></div></div>

</div>

<div class="note" v-click>One change per run. Change five things at once, and you can't tell which one did anything.</div>

<!--
~8:00, including the live run on the next slide. Copy the pack, rename it in apm.yml, install it from the folder. Add one line in SKILL.md, straight after the step that reads the issue with gh issue view: "Restate the goal of the issue in one sentence." Reinstall, start a new session, run /deliver-item, and show the restated goal appear. Then stop the run: the point is the loop, not the delivery.
The step people miss is 3. Claude Code loads skills when a session starts, so an old session runs the old pack.
Step 4: the pack creates issue-1, and can't if it already exists. Delete it, or rename it to keep it.
Step 1: today's change is the first, so it runs as 0.1.0. Every change after it bumps the patch version, so each change-log row names the version that ran.
Step 5 is what makes this an experiment rather than tinkering. Fill in the first change-log row live.
-->

---

# Demo 2 · 3: run the loop

<div class="script">
<div>

<div class="sc"><span class="sc-n">4</span><div><span class="sc-where">Terminal · island-hopper</span><code>git switch main</code><code>apm install ../apm-marketplace/packages/&lt;you&gt;-delivery-pack --target claude</code></div></div>

<div class="sc"><span class="sc-n">5</span><div><span class="sc-where">Claude app · new session, Worktree off</span><code>/deliver-item 1</code><span class="sc-say">Point at the one-line goal, then press Esc to stop</span></div></div>

</div>
<div>

<div class="sc"><span class="sc-n">6</span><div><span class="sc-where">Editor · NOTES.md, change log</span><code>| 0.1.0 | Restate the goal after reading the issue | One line, before any planning | It did |</code></div></div>

<div class="sc"><span class="sc-n">7</span><div><span class="sc-where">Terminal · island-hopper, clear the run</span><code>git restore .</code><code>git clean -fd</code><code>git switch main</code><code>git branch -D issue-1</code></div></div>

</div>
</div>

<!--
Run the loop you just explained, with the one-line change.
Step 5: you only need the run to reach the restated goal, so stop it as soon as you've shown it. Step 7 clears whatever the stopped run left: restore and clean first, or git switch may refuse to leave issue-1 with changes in it. git clean -fd keeps .claude/, because git ignores it. If the run stopped before it made issue-1, git branch -D just says so.
-->

---

# What to teach your pack this week

<div class="stages">

<div class="stage now" v-click><span class="sn">1</span><div><strong>Understand the spec</strong> Restate the goal. List the requirements and criteria. <strong>Ask</strong> about anything marked <code>[NEEDS CLARIFICATION]</code>, then <strong>end the turn</strong> until you answer.</div></div>

<div class="stage done" v-click><span class="sn">2</span><div><strong>Check the start</strong> Clean tree, <code>verify</code> passes, new branch. <em>The basic pack does this already.</em></div></div>

<div class="stage now" v-click><span class="sn">3</span><div><strong>Spec to plan</strong> Write <code>plan.md</code> in <code>.verification/issue-&lt;n&gt;/</code>: how each requirement is met, which files change, which test proves each criterion. Then <code>tasks.md</code>: a short checklist, ticked off as it goes. <strong>Before any code.</strong></div></div>

<div class="stage later" v-click><span class="sn">4–9</span><div><strong>Tests first, implement, verify, self-review, evidence, reflect</strong> Weeks 2 to 4. The full list is in <em>Improving your pack</em>.</div></div>

</div>

<div class="note" v-click>How to write these so the agent follows them, and what a good plan contains: <code>docs/writing-your-pack.md</code></div>

<!--
~4:00. The stages come from docs/improving-your-pack.md, "A sensible workflow". This week is stages 1 and 3.
Asking is the interesting one. Agents tend to ask and carry on in the same turn, answering themselves. The instruction has to say: ask, then end your turn. Test it: does your pack ask about the emoji line, and wait?
The basic pack may already ask, because the starter issue says "A good pack spots this and asks before deciding". So the curriculum has people delete that sentence from their copy of the issue before testing this change: the pack should still ask, and wait.
Plan before code: the plan maps each acceptance criterion to the test that will prove it. That mapping becomes your evidence in week 2.
Say the two-layer split out loud as you write these: the pack says "run the project's verify command", never npm run verify. island-hopper's AGENTS.md (loaded by its CLAUDE.md into every session) says how. People should be able to explain this by Friday, and the curriculum and Writing your pack both cover it.
-->

---

# The week ahead

<div class="rhythm">

<div class="day">
<div class="dname">Mon 7</div>
<div class="dtitle">Set sail · today</div>

The basic pack running on your issue, and your run review started.

</div>

<div class="day" v-click>
<div class="dname">Wed 9</div>
<div class="dtitle">Drop-in</div>

An open meeting: bring anything you're stuck on or don't understand, or just come to talk.

</div>

<div class="day" v-click>
<div class="dname">Fri 11</div>
<div class="dtitle">Checkpoint · 4pm</div>

An automated check of your forks, then <strong>feedback</strong> on anything to align for next week. Push before 4pm.

</div>

</div>

<div class="note" v-click>In between, you work in your own forks at your own pace. Stuck for more than half an hour? Ask, don't wait for Wednesday.</div>

<!--
~2:00. Wednesday is optional and open: come with whatever you have, including problems, or just to talk. Friday at 4pm I run an automated check on your forks and send feedback; it only sees what's pushed. What it checks is on the next slide.
-->

---

# What you push this week

| Branch | Fork | Block | What's on it |
| --- | --- | --- | --- |
| `baseline-basic` | island-hopper | B | The basic pack's run of your issue, as the pack committed it |
| `plain-prompt` | island-hopper | C | The same issue from a plain prompt, no pack, committed by you |
| `main` | apm-marketplace | D | Your pack, with `NOTES.md` filled in and 3+ change-log rows |
| `own-pack-run-1` | island-hopper | E | Your pack delivering your issue, with `plan.md` and `tasks.md` |
| `own-pack-run-2` | island-hopper | E | The same version, run again, for a second plan to compare |

<div class="note">All five by <strong>4pm Friday</strong>: the check reads only what's pushed. Never merge a run into island-hopper's <code>main</code>.</div>

<!--
~1:30. This is the whole of what the automated check reads on Friday. Four branches in island-hopper, one in apm-marketplace. own-pack-run-1 is your last block D run, renamed in block E; own-pack-run-2 is the rerun. Week 2's delivery branch will be issue-<n>, which is why these runs get their own names. The curriculum has the same table with what the check looks for on each.
-->

---

# Friday's checkpoint

<div class="grid grid-cols-2 gap-x-10 checklist">

<div>
<div class="where"><span class="where-n">1</span> Your pack <span class="where-run">&lt;you&gt;-delivery-pack</span></div>
<div class="item">☐ Copied, renamed, and installed from your folder</div>
<div class="item">☐ Delivered your issue, in a new session</div>
<div class="item">☐ <strong>Asked</strong> the clarifying question, and waited for you</div>
<div class="item">☐ Left <code>plan.md</code> and <code>tasks.md</code>, written before the code</div>
<div class="item">☐ That run and a rerun pushed as <code>own-pack-run-1</code> and <code>-2</code></div>
<div class="item">☐ Pushed, with <code>NOTES.md</code>, to your fork's <code>main</code></div>
<div class="item">☐ <code>NOTES.md</code>: a run review and baseline numbers for the basic pack, and a change log of 3+ changes</div>
</div>

<div>
<div class="where"><span class="where-n">2</span> You <span class="where-run">check yourself</span></div>
<div class="item">☐ What a <strong>skill</strong>, a <strong>pack</strong> and a <strong>marketplace</strong> are</div>
<div class="item">☐ What the project's <code>AGENTS.md</code> tells the agent</div>
<div class="item">☐ What a pack adds over a plain prompt, with your control run as evidence</div>
<div class="where mt-4"><span class="where-n">⏳</span> Not yet</div>
<div class="item">Reflection issue: it starts in week 2, and the grade in week 4</div>
</div>

</div>

<!--
~2:00. This is what Friday's 4pm check looks for. The left column is your pack, and the automated check reads it from your forks. The right is you: it can't see that, so check yourself, and bring anything shaky to Wednesday. Nobody is graded until week 4.
-->

---

# Tips for the week

<div class="toolbox tips">

<div class="tool-card"><div class="tool-ic">🔄</div><strong>New session after every reinstall</strong><span>A running session keeps the old version of your pack.</span></div>

<div class="tool-card"><div class="tool-ic">👀</div><strong>Read before you approve</strong><span>Each permission prompt says what the agent will run. Make reading it a habit.</span></div>

<div class="tool-card"><div class="tool-ic">🧹</div><strong>Start from a clean main</strong><span>The pack stops on uncommitted changes. Delete or rename the last <code>issue-1</code> branch before each run.</span></div>

<div class="tool-card"><div class="tool-ic">🔌</div><strong>Port 4173 busy?</strong><span>A leftover preview server makes the browser tests fail. Stop it and run again.</span></div>

<div class="tool-card"><div class="tool-ic">🎯</div><strong>Wrong issue?</strong><span><code>gh repo set-default &lt;you&gt;/island-hopper</code> in your fork's folder.</span></div>

<div class="tool-card"><div class="tool-ic">🔓</div><strong>Your forks are public</strong><span>No secrets, tokens or client code in anything you commit.</span></div>

</div>

<!--
~1:00. The things that trip people up in week 1. The first one is by far the most common: "I changed my pack and nothing happened" is almost always an old session.
-->

---
class: text-center closing
---

# Let's set sail

<div class="big-line">Install the basic pack · run <code>/deliver-item</code> · start your run review</div>

<div class="links">

**README, steps 1 to 3** [github.com/calum-tomeny-epam/apm-marketplace](https://github.com/calum-tomeny-epam/apm-marketplace)

**Curriculum, week 1** [github.com/calum-tomeny-epam/apm-marketplace/blob/main/docs/curriculum.md](https://github.com/calum-tomeny-epam/apm-marketplace/blob/main/docs/curriculum.md)

**Writing your pack** [github.com/calum-tomeny-epam/apm-marketplace/blob/main/docs/writing-your-pack.md](https://github.com/calum-tomeny-epam/apm-marketplace/blob/main/docs/writing-your-pack.md)

</div>

## Questions?

<SeaScene class="sea-band" />

<!--
~15:00. Everyone starts block A now, while we're all here: install, run, and open the notes template. Walk the room (or ask people to share their screen) and help anyone whose install or first run fails. Take questions as they come.
-->
