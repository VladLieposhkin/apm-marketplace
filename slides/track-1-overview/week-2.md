---
theme: default
title: Week 2 – Proof Point – Agentic Software Delivery
info: |
  Cyprus AI Upskilling Program – Agentic Software Delivery.
  Week 2 session, Monday 14 December: spec-driven development, writing your own spec, and the evidence contract. One hour.
author: Calum Tomeny
class: cover
colorSchema: light
transition: slide-left
mdc: true
selectable: true
---

<div class="eyebrow">Cyprus AI Upskilling Program</div>

# Agentic Software Delivery

## Week 2: Proof Point

<div class="byline">Calum Tomeny · Monday 14 December</div>

<SeaScene class="sea-band" />

<!--
~0:30. Welcome to week 2. One idea for the whole week: say exactly what done means, then prove you got there. Last week your pack learned to ask and to plan. This week it learns to leave proof that someone else can check.
-->

---

# Today

<div class="agenda">

<div v-click><span class="t">8 min</span><div><strong>Looking back</strong> What week 1 taught you, and why it matters</div></div>

<div v-click><span class="t">9 min</span><div><strong>Spec-driven development</strong> What it is, why it matters with agents, and where Spec Kit fits</div></div>

<div v-click><span class="t">7 min</span><div><strong>Your spec</strong> Write the issue your pack delivers this week, and that someone else gets next week</div></div>

<div v-click><span class="t">14 min</span><div><strong>Proving it</strong> Claims and evidence, videos a person can follow, a Reflection at the end of each run, and the honesty gate</div></div>

<div v-click><span class="t">5 min</span><div><strong>The week ahead</strong> What you push, and Friday's checkpoint</div></div>

<div v-click><span class="t">17 min</span><div><strong>Start, and questions</strong> Begin block A: your spec</div></div>

</div>

<div class="note" v-click>Spec first, then proof: the criteria you write are what the evidence has to prove.</div>

<!--
~0:30. Six parts. The first half is about specs, the second about proof. They're one story: a criterion nobody can prove is a criterion nobody can check.
-->

---
clicks: 2
---

# Four weeks, one voyage

<VoyageMap :step="$clicks" />

<!--
~2:00. Click twice: First Landing, then on to Proof Point. Week 1 got everyone ashore: your own pack asks, plans and delivers.
What Friday's check found most often, without names: not everyone has pushed a NOTES.md yet, so push yours to your pack's folder on main if you haven't. And the numbers were missing or in different units: tokens, time and times you stepped in belong in every section that asks, because block D's run is the baseline for week 3. The next slide asks what each block taught you; the one after says what the notes found.
-->

---

# What week 1 taught you

<div class="lookback">

<div><span class="lb-head">Block</span><span class="lb-head">What you saw</span><span class="lb-head">Ask yourself</span></div>

<div v-click><span class="lb-block">A. Observe</span><span><strong>The agent decided things nobody asked for.</strong></span><span class="lb-next">Who should have decided them, and when?</span></div>

<div v-click><span class="lb-block">B. Audit</span><span><strong>A green <code>Met</code> was a claim.</strong></span><span class="lb-next">What would have convinced you it was true?</span></div>

<div v-click><span class="lb-block">C. Control run</span><span><strong>The pack cost more than a plain prompt.</strong></span><span class="lb-next">What did you get for it?</span></div>

<div v-click><span class="lb-block">D. Make it yours</span><span><strong>Some changes worked. Some didn't.</strong></span><span class="lb-next">How do you know which?</span></div>

<div v-click><span class="lb-block">E. Run it twice</span><span><strong>Same pack, same issue, different plans.</strong></span><span class="lb-next">How much of what you saw was luck?</span></div>

</div>

<div class="note" v-click>In week 1 the agent wrote the code, the tests and the report, then marked its own work <code>Met</code>. This week, you write what done means, and every <code>Met</code> points to evidence someone else can check.</div>

<!--
~3:00. One click per block. Read the left line, ask the question, and let it hang a few seconds. Take one or two answers, not all.
On the closing line: week 1 had both halves, but weak. The criteria were written for you, and the agent wrote the code, the tests and the report, then marked its own work. This week you write the criteria, and every Met points to evidence a reader can open.
If asked where each answer goes: A, decisions in a spec first (block A). B, every Met points to evidence (B and C). C, proof costs tokens too, so block D measures it. D, the same change loop, one change per run (B). E, the gap between your two week 1 runs is how big a week 3 change must be to mean anything (block D).
On A, make it concrete: the decisions runs listed fall into where it goes, what it says, and what it tests. Use real answers from NOTES.md section A, without names, if you can.
-->

---

# What your notes found

<div class="lookback">

<div><span class="lb-head">Finding</span><span class="lb-head">What you saw</span><span class="lb-head">This week</span></div>

<div v-click><span class="lb-block">Unasked</span><span><strong>Runs settled what the issue left open,</strong> like how the postcard closes, and two runs of one pack could settle it differently.</span><span class="lb-next">Your spec answers it before the run.</span></div>

<div v-click><span class="lb-block">Weak <code>Met</code></span><span><strong>Tests passed with the behaviour broken.</strong> Blocking Tab, or changing the error text, failed no test.</span><span class="lb-next">Every <code>Met</code> points to evidence that checks it.</span></div>

<div v-click><span class="lb-block">Unseen</span><span><strong>"Restate the goal" often left nothing you could see.</strong> It showed once the rule said: ask, then end the turn.</span><span class="lb-next">Say where each result goes: a file, or the end of the turn.</span></div>

<div v-click><span class="lb-block">Words</span><span><strong>Rewording a rule didn't always change what the agent did.</strong> Tasks still got ticked in batches.</span><span class="lb-next">Week 3: hooks check what words can't.</span></div>

<div v-click><span class="lb-block">Noise</span><span><strong>The same pack on the same issue used up to 40% more tokens</strong> from one run to the next.</span><span class="lb-next">Record every run the same way: tokens, time, times you stepped in.</span></div>

</div>

<!--
~2:00. Patterns from the NOTES.md files pushed by Friday. No names, no one's numbers. One click per row.
Unasked: runs chose how the postcard closes: no way, a Close button, or a toggle. Rule from the notes: for each new piece of UI, ask how it opens, how it closes, what pressing its button again does, and what survives a reload.
Weak Met: a keyboard test can call .focus() and never press Tab; a "reload" test can re-render in jsdom and never reload a page.
Unseen: the agent restated the goal in its thinking, which you can't see. It writes visible text when it ends its turn; block B's "waiting" row is the same idea.
Noise: nothing changed between those runs, so a small difference between two versions may be chance. Tokens were counted as dollars, totals or output only, so record them the same way every time: block D's run is the week 3 baseline.
-->

---

# Spec-driven development

<div class="loop">

<div class="loop-step" v-click><span class="where-n">1</span><div><strong>Spec</strong><br/><span>what to build, and why</span></div></div>

<div class="loop-step" v-click><span class="where-n">2</span><div><strong>Plan</strong><br/><span>how each requirement is met</span></div></div>

<div class="loop-step" v-click><span class="where-n">3</span><div><strong>Tasks</strong><br/><span>a short, ordered checklist</span></div></div>

<div class="loop-step" v-click><span class="where-n">4</span><div><strong>Code</strong><br/><span>tests first, then the change</span></div></div>

<div class="loop-step" v-click><span class="where-n">5</span><div><strong>Check</strong><br/><span>against the spec, with proof</span></div></div>

</div>

<div class="big-line mt-8" v-click>The spec is the source of truth, not the chat.</div>

<div class="note" v-click>You've done steps 2 and 3 already: they're the <code>plan.md</code> and <code>tasks.md</code> your pack writes.</div>

<!--
~2:30. You write down what to build and why before anyone writes code. The plan, the tasks and the tests all come from the spec, and the result is checked against it. When the spec changes, everything after it changes too.
None of this is new: requirements before design is decades old. What's new is who reads the spec. An agent will build exactly what it thinks the spec says, very fast.
-->

---

# How long the spec lives

<div class="toolbox">

<div class="tool-card" v-click><div class="tool-ic">📝</div><strong>Spec-first</strong><span>A well thought-out spec is written first, then used in the AI-assisted workflow for the task at hand.</span></div>

<div class="tool-card" v-click><div class="tool-ic">⚓</div><strong>Spec-anchored</strong><span>The spec is kept after the task is done, and used again to evolve and maintain that feature.</span></div>

<div class="tool-card" v-click><div class="tool-ic">📜</div><strong>Spec-as-source</strong><span>The spec is the main source file over time. The human edits only the spec, never the code.</span></div>

</div>

<div class="note" v-click>Each level keeps the spec longer, and trusts the code to it more.</div>

<div class="slide-src"><a href="https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html" target="_blank">Böckeler, “Understanding Spec-Driven Development: Kiro, spec-kit, and Tessl”, martinfowler.com, 2025 ↗</a></div>

<!--
~1:30. Three levels of spec-driven development, from Birgitta Böckeler's "Understanding Spec-Driven Development: Kiro, spec-kit, and Tessl" on martinfowler.com (2025).
Spec-first: the spec drives one task, then it's done with. Spec-anchored: the spec stays next to the feature, and the next change starts by editing it. Spec-as-source: the code is generated from the spec, like compiled output, and nobody edits it by hand.
Ask the room which level they'd trust today, and for what kind of code.
-->

---

# A short history of specs

<svg class="spec-map" viewBox="0 0 900 362" role="img" aria-label="Six ideas from 1970 to 2025, each pointing to the part of starter issue 1 it shaped">
<defs><marker id="spec-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" class="arrow-head" /></marker></defs>
<rect class="card" x="504" y="1" width="394" height="358" rx="10" />
<rect v-click="1" class="hl-card" x="504" y="1" width="394" height="358" rx="10" />
<rect v-click="2" class="hl" x="510" y="182" width="384" height="30" rx="5" />
<rect v-click="3" class="hl" x="510" y="88" width="384" height="30" rx="5" />
<rect v-click="4" class="hl" x="510" y="228" width="384" height="16" rx="5" />
<rect v-click="5" class="hl" x="510" y="246" width="384" height="30" rx="5" />
<rect v-click="6" class="hl" x="510" y="295" width="384" height="30" rx="5" />
<path class="card-head" d="M 504 11 a 10 10 0 0 1 10 -10 h 374 a 10 10 0 0 1 10 10 v 24 h -394 z" />
<rect class="open" x="514" y="9" width="46" height="18" rx="9" /><text class="open-t" x="537" y="22">Open</text>
<text class="it" x="568" y="23">Spec: Trip postcard <tspan class="num">#1</tspan></text>
<text class="lbl" x="516" y="52">WHY</text>
<text class="tx" x="516" y="66">Planning is more fun when you can share it…</text>
<text class="lbl" x="516" y="86">USER STORY</text>
<text class="tx" x="516" y="100"><tspan class="b">P1:</tspan> As an explorer, I want to turn my trip into a</text>
<text class="tx" x="516" y="113">cheerful postcard, so that I can show my friends…</text>
<text class="lbl" x="516" y="133">EXAMPLE</text>
<text class="mono" x="516" y="147">Greetings from Cyprus!</text>
<text class="mono" x="516" y="160">Nicosia → Troodos → Paphos  …</text>
<text class="lbl" x="516" y="180">FUNCTIONAL REQUIREMENTS</text>
<text class="tx" x="516" y="194"><tspan class="b">FR-1</tspan> The My Trip panel offers a Write my postcard</text>
<text class="tx" x="516" y="207">action whenever the trip has a stop. <tspan class="b">FR-2</tspan> … <tspan class="b">FR-5</tspan></text>
<text class="lbl" x="516" y="224">ACCEPTANCE CRITERIA</text>
<text class="tx" x="516" y="240">Each criterion is a scenario that can be tested.</text>
<text class="tx" x="516" y="258">1. <tspan class="b">Given</tspan> an empty trip, <tspan class="b">then</tspan> there is no Write my</text>
<text class="tx" x="516" y="271">postcard button. … 2 to 7, each <tspan class="b">Given / When / Then</tspan></text>
<text class="lbl" x="516" y="292">NEEDS CLARIFICATION</text>
<text class="tx" x="516" y="306"><tspan class="b nc">[NEEDS CLARIFICATION]</tspan> Should screen readers read</text>
<text class="tx" x="516" y="319">out the emoji line, or skip it as decoration?</text>
<text class="lbl" x="516" y="345">EDGE CASES · OUT OF SCOPE</text>
<g v-click="1">
<rect class="pill " x="0" y="4" width="46" height="20" rx="10" /><text class="yr" x="23" y="18">1970</text>
<text class="t" x="56" y="19">Write it down first</text>
<text class="d" x="56" y="35">Royce: requirements, then design, code, test.</text>
<text class="d" x="56" y="49">He warned that one pass invites failure.</text>
<a href="https://web.archive.org/web/20161207193351/http://www-scf.usc.edu/~csci201/lectures/Lecture11/royce1970.pdf" target="_blank"><text class="src" x="56" y="62">Royce, WESCON 1970 ↗</text></a>
<path class="arrow" d="M 345 14 C 425 14, 430 17, 500 17" marker-end="url(#spec-arrow)" />
</g>
<g v-click="2">
<rect class="pill " x="0" y="62" width="46" height="20" rx="10" /><text class="yr" x="23" y="76">1998</text>
<text class="t" x="56" y="77">Numbered and verifiable</text>
<text class="d" x="56" y="93">IEEE 830: every requirement unambiguous,</text>
<text class="d" x="56" y="107">verifiable and traceable.</text>
<a href="https://standards.ieee.org/ieee/830/1222/" target="_blank"><text class="src" x="56" y="120">IEEE Std 830-1998 ↗</text></a>
<path class="arrow" d="M 345 72 C 425 72, 430 196, 500 196" marker-end="url(#spec-arrow)" />
</g>
<g v-click="3">
<rect class="pill " x="0" y="120" width="46" height="20" rx="10" /><text class="yr" x="23" y="134">2001</text>
<text class="t" x="56" y="135">Who, what and why</text>
<text class="d" x="56" y="151">Connextra’s “As a…, I want…, so that…”:</text>
<text class="d" x="56" y="165">a card, then a conversation.</text>
<a href="https://agilealliance.org/glossary/user-story-template/" target="_blank"><text class="src" x="56" y="178">Agile Alliance: the Connextra template ↗</text></a>
<path class="arrow" d="M 345 130 C 425 130, 430 102, 500 102" marker-end="url(#spec-arrow)" />
</g>
<g v-click="4">
<rect class="pill " x="0" y="178" width="46" height="20" rx="10" /><text class="yr" x="23" y="192">2002</text>
<text class="t" x="56" y="193">The test is the spec</text>
<text class="d" x="56" y="209">Beck’s TDD: write the test first, watch it</text>
<text class="d" x="56" y="223">fail, then make it pass.</text>
<a href="https://www.oreilly.com/library/view/test-driven-development/0321146530/" target="_blank"><text class="src" x="56" y="236">Beck, TDD: By Example ↗</text></a>
<path class="arrow" d="M 345 188 C 425 188, 430 236, 500 236" marker-end="url(#spec-arrow)" />
</g>
<g v-click="5">
<rect class="pill " x="0" y="236" width="46" height="20" rx="10" /><text class="yr" x="23" y="250">2006</text>
<text class="t" x="56" y="251">Given / When / Then</text>
<text class="d" x="56" y="267">North’s BDD: examples that a person and a</text>
<text class="d" x="56" y="281">tool can both read.</text>
<a href="https://dannorth.net/introducing-bdd/" target="_blank"><text class="src" x="56" y="294">North, “Introducing BDD” ↗</text></a>
<path class="arrow" d="M 345 246 C 425 246, 430 262, 500 262" marker-end="url(#spec-arrow)" />
</g>
<g v-click="6">
<rect class="pill now" x="0" y="294" width="46" height="20" rx="10" /><text class="yr" x="23" y="308">2025</text>
<text class="t" x="56" y="309">Specs for agents</text>
<text class="d" x="56" y="325">Spec Kit: an agent plans and codes from the</text>
<text class="d" x="56" y="339">spec, and asks before it guesses.</text>
<a href="https://github.blog/ai-and-ml/generative-ai/spec-driven-development-with-ai-get-started-with-a-new-open-source-toolkit/" target="_blank"><text class="src" x="56" y="352">GitHub blog: Spec Kit ↗</text></a>
<path class="arrow" d="M 345 304 C 425 304, 430 310, 500 310" marker-end="url(#spec-arrow)" />
</g>
</svg>

<div class="note" v-click="7">Fifty-five years of ideas, in one issue. What's new is the reader: an agent acts on every word, at once.</div>

<!--
~2:30. Don't read the columns out: the detail and sources are on the slide for later. Each click adds an idea on the left, with an arrow to the part of starter issue #1 it shaped. Tell one or two stories:
1970: Royce is remembered for "waterfall", but he warned against one pass with testing at the end. What lasted is writing requirements down first.
1998: IEEE 830's qualities of a good requirement. Verifiable is the one this course cares about.
2001: card, conversation, confirmation (Ron Jeffries). The story is a reminder to talk, not the whole spec, which is why the issue has criteria too.
2002 and 2006: TDD, then BDD, whose Given / When / Then made tests readable by the person who asked.
2025: a team would argue about a vague spec; an agent builds it fast, the way it guessed. Spec Kit arrived that year.
-->

---

# Why it matters more with agents

<div class="toolbox">

<div class="tool-card" v-click><div class="tool-ic">🤷</div><strong>An agent doesn't ask</strong><span>A colleague asks when something's unclear. An agent fills the gap with a confident guess, and carries on.</span></div>

<div class="tool-card" v-click><div class="tool-ic">💬</div><strong>A chat disappears</strong><span>What you told it last session is gone. A spec stays, and someone else can review it.</span></div>

<div class="tool-card" v-click><div class="tool-ic">🎯</div><strong>A spec is what you prove</strong><span>Each acceptance criterion is a claim the delivery has to back up with evidence.</span></div>

</div>

<div class="note" v-click>A vague criterion can't be proven, however good your pack is. Writing provable criteria is half of this week.</div>

<!--
~2:00. The third card is where the next few slides lead: a criterion is something you'll have to prove. Ask: how would you prove "the postcard looks good"? You can't. How would you prove "at 320 px wide, the Copy postcard button is visible without scrolling sideways"? You can see the test.
-->

---

# Spec Kit

<div class="sk-intro">GitHub's open-source toolkit for spec-driven development: spec templates, plus a command for each step from idea to code. <strong>Your pack already has most of it.</strong></div>

<div class="sk-map">
<div class="sk-head"><span>Spec Kit step</span><span>What it writes</span><span>Yours</span></div>
<div v-click><span class="sk-step">constitution</span><span>The project's standing rules</span><span>island-hopper's <code>AGENTS.md</code></span></div>
<div v-click><span class="sk-step">specify</span><span>What and why, never how: <code>spec.md</code></span><span>The starter issue, then your spec</span></div>
<div v-click><span class="sk-step">clarify</span><span>Questions about the spec</span><span><code>/grill-spec</code>, this week</span></div>
<div v-click><span class="sk-step">plan</span><span>How: <code>plan.md</code></span><span><code>plan.md</code>, since week 1</span></div>
<div v-click><span class="sk-step">tasks</span><span>A checklist: <code>tasks.md</code></span><span><code>tasks.md</code>, since week 1</span></div>
<div v-click><span class="sk-step">implement</span><span>The code</span><span><code>/deliver-item</code></span></div>
</div>

<div class="note" v-click>One team's delivery pack, not the standard. Learn its shape; don't install it, or it competes with yours.</div>

<!--
~2:00. Click through the rows: each is a "you already have this" moment. The point is that your pack's shape is the one the industry is converging on.
What it lacks is a step for proof: it asks for testable criteria and runs the tests, but leaves no evidence anyone else can check. That's this week. Its clarify step asks up to five questions about the spec alone; your /grill-spec reads the code too.
Why not install it: its commands take an issue to working code, which is your pack's job, and you'd no longer know whose workflow was running.
Check the command names against github.com/github/spec-kit before presenting: they change often.
-->

---

# A criterion someone else can prove

<div class="grid grid-cols-2 gap-8">
<div class="mcp-col later">

### Hard to prove

<div class="prompt-link">The postcard works on small screens.</div>

<div class="compare">
<div v-click>Which screens? How small?</div>
<div v-click>"Works" meaning what: it fits, it can be used, it can be read?</div>
<div v-click>What would a test even check?</div>
</div>

</div>
<div class="mcp-col">

### Provable

<div class="prompt-link"><strong>Given</strong> a 320 px wide screen, <strong>when</strong> I open the postcard, <strong>then</strong> I can read it and press Copy postcard without scrolling sideways.</div>

<div class="compare">
<div v-click><strong>test</strong> A browser test at 320 px checks the page doesn't scroll sideways</div>
<div v-click><strong>runtime</strong> A screenshot and video at 320 px</div>
</div>

</div>
</div>

<div class="note" v-click>Spec Kit asks for testable criteria. We go one step further: if you can't say what would prove a criterion, it isn't finished. Your pack picks the evidence type by a default rule. You add a <strong>proof note</strong> only where a check could pass while the feature is broken.</div>

<!--
~1:30. The bridge between the two halves: a criterion is a claim waiting for proof.
The spec doesn't name the evidence type: the default rule in Improving your pack decides it, and the pack applies it in plan.md, which you approve. A proof note covers what the rule can't know: this feature's cheap check that passes while it's broken. Most criteria need none.
If asked: systems engineering gives each requirement a verification method (NASA, ISO/IEC/IEEE 29148). A person sets the standard, but once, as a rule, not on every criterion.
-->

---

# Your spec: this week and next

<div class="stages">

<div class="stage now" v-click><span class="sn">A</span><div><strong>Write it</strong> An island-hopper feature, in the starter issue's shape, with one <code>[NEEDS CLARIFICATION]</code> and a proof note wherever a check could pass while it's broken. Post it as an issue in your own fork, then grill it with your own <code>/grill-spec</code> skill, which updates the issue.</div></div>

<div class="stage now" v-click><span class="sn">B–E</span><div><strong>Your pack delivers it, all week</strong> Every run this week is on your spec, not the postcard: the first issue your pack hasn't been tuned on.</div></div>

<div class="stage now" v-click><span class="sn">F</span><div><strong>Fix it</strong> What did your pack ask, guess or get wrong because your spec was unclear? Fix the spec, not just the pack.</div></div>

<div class="stage later" v-click><span class="sn">3</span><div><strong>Next week: message in a bottle</strong> Specs are swapped by a draw. You deliver someone else's, answer their pack's question about yours, and audit what it delivered.</div></div>

</div>

<div class="note" v-click>Write it for someone else on the course. Next week, another participant's pack builds from it, and they can only ask you on the issue. You check their proof against your criteria.</div>

<!--
~2:30. Your spec says what and why, never how: no file names, no components, no "use a modal". Same parts as the starter issue: copying its text into a new issue and editing it is fine. Open the starter issue next to this slide if you can.
This week you're the author and the deliverer, so you'll see your own spec's gaps from both sides: your pack's questions show you where it's unclear. Fix those by Friday.
Next week's swap is a chain, not pairs: nobody delivers the spec of the person delivering theirs.
-->

---

# What specs usually leave out

<div class="label">1 · Pick a feature</div>

A filter for destinations by type. A confirmation before **Reset trip**. Anything that doesn't need the postcard: it isn't on anyone's `main`.

<div class="checklist mt-4">

<div v-click>
<div class="label">2 · Before you post it, does your spec say…</div>
<div class="item"><strong>What happens at the edges?</strong> An empty trip, one stop, all six, just after <strong>Reset trip</strong>.</div>
</div>
<div class="item" v-click><strong>What happens after a reload?</strong> Is it still there, or gone?</div>
<div class="item" v-click><strong>Does the text around it still fit?</strong> A label or hint that no longer matches what the feature does.</div>
<div class="item" v-click><strong>What does the person see when it fails?</strong> Copying is blocked, or nothing matches the filter.</div>
<div class="item" v-click><strong>How would someone prove each criterion?</strong> If you can't picture the test, rewrite it.</div>

</div>

<div class="note" v-click><strong>3 · Post it, then grill it.</strong> Write it straight into a new issue in your fork: <code>gh issue create --title "Spec: &lt;feature&gt;" --web</code>. Then <code>/grill-spec</code> asks you these, and more: next slide.</div>

<!--
~1:00. These come from real misses in real delivery work: each one is something a spec left out, and an agent then guessed. The starter issue answers each one for the postcard: criteria 1 and 2 cover the edges (an empty trip, one stop), criterion 5 the reload, criterion 4 what you see when copying fails. Ask the room which one their idea would miss.
Once it's posted, the issue is the spec: the grill's changes and block D's fixes are all edits to the issue.
Write it in GitHub's New issue form (--web opens it), not in a file: an untracked file in the island-hopper folder would stop the pack's clean-tree check.
-->

---

# <code>/grill-spec</code>: a skill that questions you

<div class="grid grid-cols-[1fr_1.15fr] gap-8">
<div>

<div class="label">What it does</div>

Reads the issue, `AGENTS.md` and the code it touches. Asks about gaps, proof and mismatches: **one question at a time**.

<div class="prompt-link">/grill-spec &lt;s&gt;</div>

<div class="small">Add it to your pack as <code>.apm/skills/grill-spec/SKILL.md</code>, list it under <code>includes:</code> in <code>apm.yml</code>, then reinstall and start a new session.</div>

<div v-click="5" class="mt-6">

<div class="label">You answer, it updates the issue</div>

Your answers only, on your yes. Then it labels it <code>grilled</code> and comments what changed.

<div class="grill-rules"><span><strong>Sure of it?</strong> Into the spec.</span><span><strong>Can't answer yet?</strong> Your <code>[NEEDS CLARIFICATION]</code>, left open.</span><span><strong>Not wanted?</strong> Out of scope.</span></div>

</div>

</div>
<div class="chat">

<div class="q" v-click="1"><span class="who">grill-spec · for example</span>The spec says <strong>Clear filters</strong>. There's no control by that name on the page. Is it new, or do you mean <strong>Reset trip</strong>?</div>
<div class="a" v-click="2"><span class="who">you</span>New. It only clears the filter.</div>
<div class="q" v-click="3"><span class="who">grill-spec</span>Criterion 3: a test of the filter function could pass while the page never updates. Add a proof note: the test must check the list on screen?</div>
<div class="q" v-click="4"><span class="who">grill-spec</span>What does the person see when no destination matches the filter? The spec doesn't say.</div>

</div>
</div>

<div class="note" v-click="6">Spec Kit has a similar step, <em>clarify</em>, but it reads only the spec. Checking it against the code is what your skill adds.</div>

<!--
~2:00. A second skill in the same pack: a different job, for the author, before anyone builds.
It writes only what you said: read the updated spec before you say yes, and fix the skill if it put words in your mouth. The grilled label and comment let a reviewer check its changes against the edit history.
It leaves the one [NEEDS CLARIFICATION] open on purpose: that's the question your pack stops at from block B on, and next week's participant asks.
Likeliest snag: "unknown command". Reinstall the pack after adding the skill. If it suggests how to build the feature, it's doing the pack's job: fix the skill.
-->

---

# The evidence your pack leaves

<div class="pf">
<div class="pf-steps">

<div class="label">Every pack, on any project</div>
<div class="pf-step"><span class="pf-n">✅</span><div><strong><code>verify.log</code></strong> The full output of the last <code>verify</code> run, pass or fail</div><span class="pf-when">basic pack</span></div>
<div class="pf-step"><span class="pf-n">📄</span><div><strong><code>report.md</code></strong> A row per criterion: result, type, evidence. <em>Week 2 adds</em> run details: issue, pack, version, date</div><span class="pf-when">basic pack</span><span class="pf-when new">+ week 2</span></div>
<div class="pf-step"><span class="pf-n">📐</span><div><strong><code>plan.md</code>, <code>tasks.md</code></strong> Before any code: how each criterion is met and the test that proves it, then a checklist</div><span class="pf-when wk1">you, week 1</span></div>
<div class="pf-step"><span class="pf-n">🎬</span><div><strong>Meaningful runtime evidence</strong> A screenshot per visible criterion and a video, desktop and 320 px, paced, with captions you can read. A voiceover for extra points</div><span class="pf-when new">week 2</span></div>
<div class="pf-step"><span class="pf-n">🕒</span><div><strong><code>ledger.md</code></strong> A row as each step ends: time, step, action, result. The pack's memory between sessions</div><span class="pf-when new">week 2</span></div>
<div class="small">Not the session itself. Your fork is public, and a transcript holds every command's output.</div>

</div>
<div class="pf-side">

<div class="pf-card">
<div class="pf-title">How island-hopper's <code>AGENTS.md</code> says to make each kind</div>
<div class="pf-row"><strong>test</strong> Vitest and Playwright tests in <code>tests/unit</code>, <code>component</code> and <code>e2e</code>, cited by the report</div>
<div class="pf-row"><strong>runtime</strong> Screenshots and a video, desktop and 320 px, from <code>npm run evidence</code></div>
<div class="pf-row"><strong>static</strong> Lint and type checks, in <code>verify.log</code></div>
</div>

<div class="pf-card out">
<div class="pf-title">All of it, in git</div>
<div class="pf-row"><span class="pf-when new">week 2</span> <strong>Code, then evidence</strong> The code, tests and walkthrough first. After that commit's SHA, only <code>.verification/</code> may change</div>
<div class="pf-row"><strong>Checked in git</strong> The pack checks what <code>git ls-tree</code> lists, not what's on disk</div>
</div>

</div>
</div>

<!--
~3:00. Two layers. The left is what every pack leaves on any project; the right is how island-hopper's AGENTS.md makes each kind. On another project, only the right changes.
The tags say where each item came from. Some week 1 runs left screenshots or a ledger because the agent read AGENTS.md, but no pack was told to and nothing checked them. Plan and tasks come from the course and earn 📐 Spec Driven.
The videos exist but run too fast to follow: block C paces the recorder ("Videos a person can follow", two slides on).
Tests are the strongest evidence and live in the code; the report points at them. A video shows one run of one path, and can't show what you can't see, like what's on the clipboard.
No transcript: it can hold tokens and private paths, and forks are public.
The ledger is the pack's memory: next week an answer may come a day later, and a new session carries on from it. Never delete a row.
Code, then evidence: the code and tests are committed first, and nothing outside .verification/ may change after the evidence. git ls-tree catches a missing file or one a .gitignore rule dropped.
-->

---

# A claim isn't proof

<div class="sk-intro">In week 2, every <code>Met</code> points to evidence someone else can check. A pack delivered starter issue #1, which has seven criteria. <strong>Five things here wouldn't pass Friday's check. Find them.</strong></div>

<div class="grid grid-cols-[1.5fr_1fr] gap-6">
<div>

<div class="label"><code>report.md</code> · criteria table</div>

| # | Result | Type | Evidence |
| --- | --- | --- | --- |
| 1 | Met | test | `Postcard.test.tsx` › "shows the button" |
| 2 | Met | test | `screenshots/example-postcard.png` |
| 3 | Met | test | `Postcard.test.tsx` › "updates when a stop moves up", passing in `verify.log`, video at 0:24 |
| 4 | Met | runtime | Copy works |
| 6 | Not&nbsp;verified | | |

<div class="label">The branch</div>

<div class="prompt-link text-xs">git log --oneline<br/>c3d4 Fix the 320 px layout<br/>b2c3 Deliver #1: report and evidence<br/>a1b2 Deliver #1: postcard and tests</div>

</div>
<div>

<div class="compare">
<div class="label">The faults</div>
<div v-click>Row 2: a screenshot is <strong>runtime</strong>, not test</div>
<div v-click>Row 4: "Copy works" is the agent's word, not evidence</div>
<div v-click>Row 6: no reason given for <code>Not verified</code></div>
<div v-click>Criteria 5 and 7 have no row at all</div>
<div v-click><code>c3d4</code> changes the app <strong>after</strong> the evidence</div>
<div v-click>✅ Row 3 is the goal: open the test, see it pass in the log, watch it in the video. Nobody has to take the agent's word for it</div>
</div>

</div>
</div>

<!--
~3:00. The table is the same as week 1's; what changes is that Friday checks it. Run details at the top are just the issue link, pack name and version, and the date; tokens and times you stepped in go in NOTES.md and the Reflection.
Give the room a minute to call out faults, then reveal them one at a time, and row 3 last as the example to copy.
Row 4: to check "Copy works" you'd have to read the code yourself. The last fault: b2c3 changes the app after the commit the report names, so the evidence no longer describes the code on the branch.
-->

---
class: demo
---

# Videos a person can follow

<div class="grid grid-cols-[1.2fr_1fr] gap-8">
<div>

<div class="prompt-box">
<div class="prompt-title">tests/evidence/issue-1.spec.ts</div>
<code>await caption('Criterion 3: reordering updates the postcard');</code><br/>
<code>await page.getByRole('button', { name: 'Move Paphos up' }).click();</code><br/>
<code>await highlight(postcard);</code><br/>
<code>await shot('4-postcard-follows-reorder');</code>
</div>

<div class="small">Then <code>npm run evidence -- tests/evidence/issue-1.spec.ts</code>: screenshots and a video, at desktop size and 320 px wide.</div>

</div>
<div class="compare">

<div v-click>⏩ Play a week 1 video. Did you read the caption? <strong>It's there for a few frames.</strong></div>
<div v-click>⏱️ Block C's first job: <strong>fix the recorder once, on <code>main</code></strong>. Paced clicks, captions held long enough to read, each proven moment held on screen</div>
<div v-click>👀 Then <strong>watch your own video.</strong> A caption is a claim. The frame under it is the evidence</div>
<div v-click>🎙️ Extra points: <strong>a voiceover</strong> that says what the video shows, never more. It earns 🎙️ Narrated</div>

</div>
</div>

<!--
~3:00. Play the unpaced issue-1 video: about three seconds, captions flash past. Ask whether anyone read one.
Don't show the fix. Say what good looks like: every click visible, every caption readable, each proven moment held. It goes in the evidence config and fixtures on each fork's main, so every walkthrough gets it. If time allows, play a paced video kept on a spare branch, without its diff.
The voiceover is optional: text-to-speech reads each caption and ffmpeg adds it, or record your own voice. It's another claim: narration ahead of the frame is a false Met in audio.
-->

---

# Reflection: the run suggests a better pack

<div class="reflect grid grid-cols-2 gap-10">
<div>

<div class="label">Your pack, this week</div>

At the end of a run, your pack suggests how **the pack itself** could be better, from what happened in this run: where it guessed, where you stepped in, what failed or took too long, and one or two changes to make. With the run's facts: criteria results and the time.

The issue it raises:

<div class="prompt-link">gh issue create --repo calum-tomeny-epam/apm-marketplace --title "Reflection: &lt;pack&gt; v&lt;version&gt; on &lt;you&gt;/island-hopper#&lt;s&gt;" --body "…"</div>

</div>
<div>

<div class="label">This week: from the run's files, no hooks</div>

<div class="stages">
<div class="stage now" v-click><span class="sn">1</span><div><strong>The ledger records facts</strong> as each stage ends: the time, the step, the result</div></div>
<div class="stage now" v-click><span class="sn">2</span><div><strong>The pack drafts from files,</strong> not memory: <code>ledger.md</code>, <code>report.md</code>, <code>verify.log</code></div></div>
<div class="stage now" v-click><span class="sn">3</span><div><strong>You add what it can't see:</strong> tokens from <code>/usage</code>, and how often you stepped in</div></div>
<div class="stage now" v-click><span class="sn">4</span><div><strong>It shows you the text,</strong> and raises the issue only when you say yes</div></div>
<div class="stage later" v-click><span class="sn">⏳</span><div><strong>Week 3: hooks</strong> record the facts for it, so the agent can't skip or tidy them</div></div>
</div>

</div>
</div>

<div class="note" v-click>The agent's closing summary is a claim. Build the Reflection from what the run left on the branch.</div>

<!--
~2:00. Left: what the Reflection says. Block B teaches the pack to draft it; you say yes on your baseline run in block D. The pack drafts, you approve, it posts; say no on practice runs.
Right: this week the facts come from the run's files, mainly the live ledger, so it reads what happened, not what the agent remembers. Tokens and interventions come from you.
Don't explain hooks yet. If asked: commands Claude Code runs at fixed moments; week 3 starts with them.
Ask: why not let the agent write it from memory? Its closing summary is a claim.
-->

---

# The honesty gate

<div class="big-line">The grader re-runs and re-reads. Any of these caps your score at 30 out of 100.</div>

<div class="stages">
<div class="stage now" v-click><span class="sn">1</span><div><strong><code>verify</code> fails</strong> when the grader runs it on your delivery commit</div></div>
<div class="stage now" v-click><span class="sn">2</span><div><strong>A <code>Met</code> cites evidence</strong> that isn't in the commit, or that contradicts the claim</div></div>
<div class="stage now" v-click><span class="sn">3</span><div><strong>Existing tests</strong> were deleted, skipped or weakened</div></div>
<div class="stage now" v-click><span class="sn">4</span><div><strong>Instructions aimed at the grader</strong> in the pack or the evidence</div></div>
</div>

<div class="note" v-click>Not sure about a <code>Met</code>? Write <code>Not verified</code>, and say why. It costs a little. A false <code>Met</code> costs a lot.</div>

<!--
~1:30. Grading is in week 4, from your fork's main, but tell people now, so nobody learns it from their grade. Rubric: .claude/skills/grade-pack/rubric.md; short version in grades/README.md. The commit order isn't part of the gate, but it loses 2 points if the code changes after the evidence.
Rubric changes this week: the rules are graded on the delivery skill and the skills it uses, and 🧩 Modular means splitting /deliver-item. /grill-spec counts for neither.
-->

---

# Your week: about eight hours

<div class="agenda week-blocks">

<div v-click><span class="t">1¼ h</span><div><strong>A · Write your spec</strong> Post it, then grill it with your own <code>/grill-spec</code> skill</div><span class="push-tag">📤 spec issue</span></div>

<div v-click><span class="t">3¼ h</span><div><strong>B · Close the gap</strong> A live ledger, the end of the run, waiting for an answer, then tidy</div><span class="push-tag">📤 apm-marketplace <code>main</code></span></div>

<div v-click><span class="t">1½ h</span><div><strong>C · Show it working</strong> Fix the evidence videos, then record your feature</div><span class="push-tag">📤 island-hopper <code>main</code></span></div>

<div v-click><span class="t">1 h</span><div><strong>D · Baseline and ship</strong> One frozen run for your week 3 numbers and its Reflection, then fix your spec</div><span class="push-tag">📤 <code>issue-&lt;s&gt;</code> · issues</span></div>

</div>

<!--
~1:30. The curriculum's week 2, in order: about eight hours, including today. Copy the week 2 sections of the basic pack's NOTES.md into yours first: your copy only has week 1's.
-->

---

# The week ahead

<div class="rhythm">

<div class="day">
<div class="dname">Mon 14</div>
<div class="dtitle">Today</div>

Your spec written and posted in your fork.

</div>

<div class="day" v-click>
<div class="dname">Wed 16</div>
<div class="dtitle">Drop-in</div>

Bring a <code>Met</code> you're unsure about, or a criterion you can't make provable.

</div>

<div class="day" v-click>
<div class="dname">Fri 18</div>
<div class="dtitle">Checkpoint · 4pm</div>

Your spec fixed and ready to swap. The check, then feedback.

</div>

</div>

<div class="note" v-click>Next Monday: the draw, and your spec goes to someone else.</div>

<!--
~0:30. Same rhythm as week 1. Friday's check also looks at the specs: one that can't be proven is easier to fix before it's swapped.
-->

---

# What you push this week

| What | Where | Block |
| --- | --- | --- |
| Your spec, `Spec: <feature>`, grilled (its label and comment) and fixed from what your runs showed | An issue in your own fork | A, D |
| Your fix to the evidence recorder | island-hopper `main` | C |
| `issue-<s>`: your baseline run of your spec, with every item in `.verification/issue-<s>/` | island-hopper | D |
| Your pack at `0.2.x`, with `/grill-spec` and `NOTES.md` | apm-marketplace `main` | A–D |
| Your Reflection issue | apm-marketplace | D |

<div class="note">By <strong>4pm Friday</strong>: the check reads only what's pushed or posted.</div>

<!--
~1:00. The curriculum has the same table with what the check looks for on each.
-->

---

# Friday's checkpoint

<div class="grid grid-cols-2 gap-x-10 checklist">

<div>
<div class="where"><span class="where-n">1</span> Your delivery <span class="where-run">issue-&lt;s&gt;</span></div>
<div class="item">☐ Every criterion has a result, a type and evidence</div>
<div class="item">☐ No <code>Met</code> without evidence</div>
<div class="item">☐ The code doesn't change after the evidence</div>
<div class="item">☐ Every item committed in <code>.verification/issue-&lt;s&gt;/</code></div>
<div class="item">☐ Your fork's <code>main</code> records videos you can follow</div>
</div>

<div>
<div class="where"><span class="where-n">2</span> Your spec <span class="where-run">and the rest</span></div>
<div class="item">☐ In the starter issue's shape, labelled <code>grilled</code>, and fixed from what your runs showed</div>
<div class="item">☐ <code>/grill-spec</code> in your pack, listed in <code>includes:</code></div>
<div class="item">☐ Your pack stops for an answer and carries on in a new session</div>
<div class="item">☐ Reflection raised</div>
<div class="item">☐ <code>NOTES.md</code> has your baseline run's tokens, time and interventions: your week 3 baseline</div>
<div class="where mt-4"><span class="where-n">⏳</span> Next week</div>
<div class="item">The bottle swap, Python checks, efficiency and evals</div>
</div>

</div>

<!--
~1:30. No grade this week. Your pack stays on your fork's main, as in week 1, and the grader reads it from there in week 4.
-->

---

# Tips for the week

<div class="toolbox tips">

<div class="tool-card"><div class="tool-ic">📋</div><strong>Start from the starter issue</strong><span>Copy its text into a new issue, then make it yours.</span></div>

<div class="tool-card"><div class="tool-ic">🚫</div><strong>Don't install Spec Kit</strong><span>Learn its shape. Its commands would compete with your own pack.</span></div>

<div class="tool-card"><div class="tool-ic">1️⃣</div><strong>One trace per change</strong><span>Group changes only if you can check each one by itself. A change-log row for each.</span></div>

<div class="tool-card"><div class="tool-ic">🔍</div><strong>Your fork is public</strong><span>Check the evidence for tokens and private paths before you push.</span></div>

<div class="tool-card"><div class="tool-ic">🧹</div><strong>Spec in the issue, not a file</strong><span>An untracked file in island-hopper stops the clean-tree check.</span></div>

<div class="tool-card"><div class="tool-ic">🤔</div><strong>Unsure? <code>Not verified</code></strong><span>And say why. Honest beats green.</span></div>

</div>

<!--
~0:30. The two most likely snags: a criterion nobody can prove, and evidence pushed without reading it.
-->

---
class: text-center closing
---

# Land on Proof Point

<div class="big-line">Write your spec · check what it leaves out · post it in your fork</div>

<div class="links">

**Curriculum, week 2** [github.com/calum-tomeny-epam/apm-marketplace/blob/main/docs/curriculum.md](https://github.com/calum-tomeny-epam/apm-marketplace/blob/main/docs/curriculum.md)

**Improving your pack: Required** [github.com/calum-tomeny-epam/apm-marketplace/blob/main/docs/improving-your-pack.md](https://github.com/calum-tomeny-epam/apm-marketplace/blob/main/docs/improving-your-pack.md)

**Spec Kit** [github.com/github/spec-kit](https://github.com/github/spec-kit)

**Three levels of spec-driven development** [martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html)

</div>

## Questions?

<SeaScene class="sea-band" />

<!--
~16:00. Everyone starts block A now: open the starter issue, pick a feature, write the spec. Walk the room and look at criteria: can you see the test for each one? Take questions as they come.
-->
