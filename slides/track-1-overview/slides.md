---
theme: default
title: Track 1 overview – Agentic Software Delivery
info: |
  Cyprus AI Upskilling Program – Agentic Software Delivery.
  Track 1 overview, 10 minutes.
author: Calum Tomeny
class: cover
colorSchema: light
transition: slide-left
mdc: true
selectable: true
---

<div class="eyebrow">Cyprus AI Upskilling Program</div>

# Agentic Software Delivery

## Track 1 overview

<div class="byline">Calum Tomeny · 10 minutes</div>

<SeaScene class="sea-band" />

<!--
~0:30. Welcome. This is the overview only: what you'll learn, how the weeks run, how results are checked, and what to have ready before we start. The detailed tasks come in week 1.
-->

---

# About me

<div class="grid grid-cols-[1fr_1.1fr] gap-10 mt-8">
<div>

### Calum Tomeny

<div class="role">Lead Software Engineer, EPAM</div>

<div class="role">AI / Forward Deployed Engineer on my project</div>

</div>
<div>

### Certifications

<div class="cert">Claude Certified Architect – Foundations</div>

<div class="cert">Certified Partner Specialist – Gemini Enterprise Agent Development</div>

</div>
</div>

<!--
~1:00. Keep it short. Mention that the day job is putting agents to work on real delivery, which is what this course practises.
-->

---

# The idea in one slide

<div class="big-line">You won't build the next feature by hand. You'll build a <strong>pack</strong> that teaches an AI agent to build it, <strong>and prove it works</strong>.</div>

<div class="journey">

<div class="step" v-click>
<div class="art"><StallArt /></div>
<div class="step-n">1 · Build your pack</div>

Write down how a good engineer delivers a feature: plan it, test it, prove it. Share it in the course marketplace.

</div>

<div class="hop-arrow" v-click="2">➜</div>

<div class="step" v-click>
<div class="art"><ShipArt /></div>
<div class="step-n">2 · Ship it to the app</div>

Install your pack into Island Hopper, a small trip planner for Cyprus.

</div>

<div class="hop-arrow" v-click="3">➜</div>

<div class="step step-app" v-click>
<div class="app-shot">
<img src="/app-screenshot.png" alt="Island Hopper: destination cards for Nicosia, Larnaca, Limassol, Paphos, Troodos and Ayia Napa, and a My Trip panel with three stops numbered on a map of Cyprus" />
<div class="proof"><span>✓ Built</span><span>✓ Tested</span><span>✓ Proven</span></div>
</div>
<div class="step-n">3 · It ships the feature</div>

Hand it a feature request. The agent builds it, tests it, and leaves proof you can check.

</div>

</div>

<!--
~1:30. Three steps, one click each.
1. Your pack is a set of instructions for an AI agent: how a good engineer would deliver a feature. It lives in a shared marketplace, so others can install it too.
2. You install it into Island Hopper, the practice app: a little trip planner for Cyprus.
3. You give it a feature request. The agent writes the code and the tests, and leaves proof: screenshots, a video, a report.
The key word is "proves": you should be able to check every claim it makes.
-->

---

# What you'll learn

<div class="outcomes">

<div v-click><span class="n">1</span><div><strong>Spec to proven change</strong> Turn a written spec into a plan, tests and a working change with a coding agent, with evidence for every acceptance criterion.</div></div>

<div v-click><span class="n">2</span><div><strong>Reusable agent instructions</strong> Write and package skills, agents and hooks that a team can install and reuse.</div></div>

<div v-click><span class="n">3</span><div><strong>Code or model?</strong> Decide what belongs in deterministic code and what needs the model, and enforce rules with scripts and hooks.</div></div>

<div v-click><span class="n">4</span><div><strong>Efficiency</strong> Measure and reduce token use, time and the human interventions an agent needs.</div></div>

<div v-click><span class="n">5</span><div><strong>Beyond the chat window</strong> Run your pack from a script and evaluate it on more than one issue.</div></div>

</div>

<!--
~1:30. No separate theory phase: you deliver a real issue in week 1 and learn agents, skills and APM by using them.
-->

---
clicks: 4
---

# Four weeks, one voyage

<VoyageMap :step="$clicks" />

<!--
~1:30. Click to sail the boat from island to island; the week's theme appears under the map. Read the themes, not the tasks. Week 4 includes a mystery issue: a new spec nobody has seen, to test whether your pack works on something it wasn't tuned for.
-->

---

# The weekly rhythm

<div class="rhythm">

<div class="day" v-click>
<div class="dname">Mon</div>
<div class="dtitle">Set sail</div>

The week's theme and goal, and the checkpoint you're aiming for by Friday.

</div>

<div class="day" v-click>
<div class="dname">Wed</div>
<div class="dtitle">Drop-in</div>

An open meeting: bring anything you're stuck on or don't understand, or just come to talk it over.

</div>

<div class="day" v-click>
<div class="dname">Fri</div>
<div class="dtitle">Checkpoint · 4pm</div>

An automated check of your forks against the week's checkpoint, then feedback on anything to align before next week.

</div>

</div>

<div class="note">Between sessions you work in your own forks. Your branches, packs and reflections are how we see progress.</div>

<!--
~1:30. Monday sets direction, Wednesday unblocks, Friday checks. Wednesday is optional: join if you're stuck, confused or want to talk. Friday's check runs at 4pm on whatever is pushed, so push before then. Between sessions people work on their own forks at their own pace within the week.
-->

---

# How results are checked

<div class="grid grid-cols-[1.25fr_1fr] gap-8">
<div>

| Week | Checked on Friday |
| --- | --- |
| 🏝️ 1 | Your own pack has delivered your issue |
| 📜 2 | Typed evidence for every criterion · **baseline run** |
| 🛡️ 3 | Locked tests, a headless run's numbers, an eval of the grill, the bottle swap |
| 🎉 4 | **Your grade** and your demo |

</div>
<div class="checks">

**Graded by an agent, reviewed by a person.** A grading skill re-runs the project's checks on your delivery and scores it against a rubric.

**No proof, no pass.** Every claim your pack makes needs evidence someone else can check.

**Leaderboard.** Every new version of your pack can be graded, so you can climb.

<div class="small">Expect a low week 2 score: it's a baseline, not a verdict.</div>

</div>
</div>

<!--
~1:30. Each Friday at 4pm the week's checkpoint is checked automatically on your forks, and you get feedback. Grades come twice: a baseline at the end of week 2 and a final grade at the end of week 4. Being honest about a gap is fine; claiming something without proof is not.
-->

---

# Your pre-start checklist

<div class="grid grid-cols-2 gap-x-10 checklist">

<div>
<div class="where"><span class="where-n">1</span> Install the tools <span class="where-run">check in any terminal</span></div>
<div class="item">☐ <strong>Claude Code</strong> installed and signed in<br/><code>claude --version</code></div>
<div class="item">☐ <strong>GitHub CLI</strong> signed in<br/><code>gh auth status</code></div>
<div class="item">☐ <strong>APM CLI 0.39.3</strong><br/><code>apm --version</code></div>
<div class="item">☐ <strong>Git</strong>, <strong>Python 3</strong> and <strong>Node.js 26.13.1</strong></div>
</div>

<div>
<div class="where"><span class="where-n">2</span> Set up the course <span class="where-run">in your island-hopper folder</span></div>
<div class="item">☐ <strong>Fork both repos</strong> and clone them side by side
<div class="tree">course/<br/>├─ apm-marketplace/<br/>└─ island-hopper/ <span class="here-mark">← run these here</span></div></div>
<div class="item">☐ <code>npm ci</code> then <code>npx playwright install chromium</code></div>
<div class="item">☐ <strong>Your issue:</strong> Issues on, the starter issue copied in, <code>gh issue view 1</code> shows yours</div>
<div class="item">☐ <strong>The app works:</strong> <code>npm run verify</code> passes</div>
</div>

</div>

<div class="note">Tick every box before the first session, so week 1 is spent delivering, not installing. Stuck? Come to the setup drop-in.</div>

<!--
~1:00. Two halves. Left: install the tools; the check commands work in any terminal. Right: fork and clone both repos into one folder, then open a terminal inside island-hopper for the rest: npm ci installs the app's packages, the Playwright command downloads the browser the tests use, and npm run verify proves it all works. No access to Claude Code yet? Ask the facilitator. The full checklist with links is in the curriculum.
-->

---
class: text-center closing
---

# Before we set sail

<div class="big-line">Tick the checklist · read the island-hopper README · bring questions</div>

<div class="links">

**Curriculum** github.com/calum-tomeny-epam/apm-marketplace/blob/main/docs/curriculum.md

**Practice app** github.com/calum-tomeny-epam/island-hopper

</div>

## Questions?

<SeaScene class="sea-band" />

<!--
~0:30. Open for questions.
-->
