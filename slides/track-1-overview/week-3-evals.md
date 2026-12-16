---
theme: default
title: Week 3 – Evals (draft) – Agentic Software Delivery
info: |
  Evals slides moved out of the week 2 session, to use in week 3's session when people build their eval set.
author: Calum Tomeny
colorSchema: light
transition: slide-left
mdc: true
selectable: true
---

# From one run to evals

<div class="big-line">Today's evidence proves one run. An eval proves the pack: the same tasks, run several times after every change, graded the same way.</div>

<div class="toolbox">

<div class="tool-card" v-click><div class="tool-ic">🔁</div><strong>Runs vary</strong><span>Your two week 1 runs made different plans. Run each task several times, and you see the noise instead of guessing at it.</span></div>

<div class="tool-card" v-click><div class="tool-ic">🧯</div><strong>A fix can break something else</strong><span>Reword the ask stage, and the plan stage may quietly stop. An eval re-checks everything, not just what you changed.</span></div>

<div class="tool-card" v-click><div class="tool-ic">📊</div><strong>Numbers, not impressions</strong><span>"It feels better" becomes "it passes 14 of 15 trials, for 12% fewer tokens".</span></div>

</div>

<div class="note" v-click>It's unit testing for a skill: tasks are the test cases, graders are the assertions. Your spec's criteria are graders waiting to be written.</div>

<!--
~1:00. The bridge from today: everything we've said about proof is about one delivery. An eval asks the same question of the pack itself.
You'll build a small eval set in week 3, by hand: two or three practice issues and a table. Today is about why, and what the tools that do it for you look like.
-->

---

# Changing a skill without breaking it

<div class="loop">

<div class="loop-step" v-click><span class="where-n">1</span><div><strong>Baseline</strong><br/><span>run the suite on the current version, keep the results</span></div></div>

<div class="loop-step" v-click><span class="where-n">2</span><div><strong>Change</strong><br/><span>one edit to <code>SKILL.md</code>, a new version</span></div></div>

<div class="loop-step" v-click><span class="where-n">3</span><div><strong>Re-run</strong><br/><span>the same tasks, the same number of trials</span></div></div>

<div class="loop-step" v-click><span class="where-n">4</span><div><strong>Compare</strong><br/><span>per task, per grader, and tokens</span></div></div>

<div class="loop-step" v-click><span class="where-n">5</span><div><strong>Gate</strong><br/><span>a regression blocks the merge</span></div></div>

</div>

<div class="break-table" v-click>

| What can break | A check that catches it |
| --- | --- |
| Triggering | `/deliver-item` runs for "implement issue 12", and doesn't for "explain this file" |
| Behaviour | It still asks the `[NEEDS CLARIFICATION]` question and ends the turn, and writes `plan.md` before any code |
| Output | Every `Met` cites a file that's in the commit, and `verify` passes |
| Cost | Tokens and turns stay inside a budget |

</div>

<!--
~1:30. This is week 1's change loop with a safety net. In week 1 you checked each change by reading one session. That catches what you were looking for. The eval catches what you weren't.
-->

---

# Evaluating a skill: an example

<div class="eval-example grid grid-cols-[1fr_1.35fr] gap-8">
<div>

<div class="label">The skill</div>

`/grill-spec`, which you write in week 2: it reads your spec's issue, questions you about it, and updates the issue with your answers.

<div class="label">The tasks</div>

- A good spec: few questions, nothing invented
- A spec with "the postcard looks good" as a criterion
- A spec with no `[NEEDS CLARIFICATION]` item
- "Deliver issue 12", where it shouldn't run at all

<div class="label">The runs</div>

Each task three times, on every version of the skill. The score is the pass rate, task by task.

</div>
<div>

<div class="label">The graders</div>

| Checks that… | How |
| --- | --- |
| It flags the vague criterion, by number | Code: search the reply |
| It asks, and ends the turn | Code: last message is a question |
| It doesn't edit the spec | Code: no file writes in the run |
| Its questions are about this spec, not any spec | LLM judge, scored 1 to 5 |
| It runs for "grill my spec", not "deliver issue 12" | Code: which skill ran |
| It stays inside 15 turns | Code: count them |

</div>
</div>

<div class="note" v-click>A script and a table are enough to start. An eval framework such as <strong>vally</strong>, Microsoft's, runs the agent, records every tool call, token and turn, grades each run, and compares two versions.</div>

<!--
~1:30. Walk the grader table top to bottom. Most graders are plain code: cheap, fast and the same every time. Use an LLM judge only for what code can't check, like whether the questions are specific to this spec, and spend it sparingly.
The last task matters more than people expect: a skill's description decides when it runs. Edit it, and it may stop running, or start running when it shouldn't. Test both directions.
In vally, the tasks are "stimuli" in an eval.yaml, each with its graders. It keeps a trajectory of each run, so graders can check how the agent got there, not just what it said. Its compare command pairs two versions' runs and fails only when the drop is bigger than the noise. Docs: microsoft.github.io/vally.
-->

---

# What an eval dashboard shows

<div class="mock-tag">Made-up numbers, to show the shape · 3 tasks × 5 trials per version</div>

<div class="dash mt-2">
<div>

<div class="dash-tiles">
<div class="stat"><div class="k">Pass rate</div><div class="v">93%</div><div class="d">14 of 15 trials, v0.2.4</div></div>
<div class="stat"><div class="k">pass^3</div><div class="v">81%</div><div class="d">all 3 trials of a task pass</div></div>
<div class="stat"><div class="k">Tokens per run</div><div class="v">48k</div><div class="d">▼ 12% on v0.2.3</div></div>
<div class="stat"><div class="k">Turns per run</div><div class="v">14</div><div class="d">▲ 1 on v0.2.3</div></div>
</div>

<div class="dash-panel dash-tasks">
<div class="k">Trials passed, by task</div>

| Task | v0.2.3 | v0.2.4 |
| --- | --- | --- |
| Your spec | <span class="bad">✗ 1/5</span> | <span class="ok">✓ 4/5</span> |
| Starter issue | <span class="bad">✗ 2/5</span> | <span class="ok">✓ 5/5</span> |
| Shouldn't trigger | <span class="ok">✓ 5/5</span> | <span class="ok">✓ 5/5</span> |

</div>

</div>
<div class="dash-panel">
<div class="k">Pass rate by pack version</div>
<svg viewBox="0 0 420 210" role="img" aria-label="Pass rate by pack version: 0.2.0 60%, 0.2.1 73%, 0.2.2 87%, 0.2.3 53%, 0.2.4 93%">
<line x1="40" y1="20" x2="400" y2="20" stroke="#e3ecf2" />
<line x1="40" y1="90" x2="400" y2="90" stroke="#e3ecf2" />
<line x1="40" y1="160" x2="400" y2="160" stroke="#b9cbd6" />
<text x="32" y="24" text-anchor="end">100%</text>
<text x="32" y="94" text-anchor="end">50%</text>
<text x="32" y="164" text-anchor="end">0%</text>
<text x="70" y="180" text-anchor="middle">0.2.0</text>
<text x="150" y="180" text-anchor="middle">0.2.1</text>
<text x="230" y="180" text-anchor="middle">0.2.2</text>
<text x="310" y="180" text-anchor="middle">0.2.3</text>
<text x="390" y="180" text-anchor="middle">0.2.4</text>
<polyline points="70,76 150,57.8 230,38.2 310,85.8 390,29.8" fill="none" stroke="#0b5c8a" stroke-width="2" stroke-linejoin="round" />
<g fill="#0b5c8a" stroke="#ffffff" stroke-width="2">
<circle cx="70" cy="76" r="5"><title>0.2.0: 60% (9 of 15)</title></circle>
<circle cx="150" cy="57.8" r="5"><title>0.2.1: 73% (11 of 15)</title></circle>
<circle cx="230" cy="38.2" r="5"><title>0.2.2: 87% (13 of 15)</title></circle>
<circle cx="310" cy="85.8" r="5"><title>0.2.3: 53% (8 of 15)</title></circle>
<circle cx="390" cy="29.8" r="5"><title>0.2.4: 93% (14 of 15)</title></circle>
</g>
<text x="310" y="108" text-anchor="middle" class="lbl">53%: stopped asking</text>
<text x="380" y="18" text-anchor="end" class="lbl">93%</text>
<text x="220" y="202" text-anchor="middle">pack version</text>
</svg>
</div>
</div>

<div class="note" v-click>Read it top-down: the trend says a change broke something, the task table says where, pass^3 says how far you can rely on it, and tokens say what it costs.</div>

<!--
~1:00. The story in the numbers: 0.2.3 reworded the ask stage, and the pack stopped waiting for an answer, so it guessed on two tasks. The trend caught it; the table showed which tasks; 0.2.4 fixed it and cut tokens too.
pass^3 is the chance that all three trials of a task pass. It's the honest number for "can I rely on it", and it's always lower than the pass rate.
Real dashboards add more. vally serve, for example, has a score matrix, which graders fail most, and per-tool usage.
-->
