---
theme: default
title: Track 1 kick-off – Agentic Software Delivery
info: |
  Cyprus AI Upskilling Program – Agentic Software Delivery.
  Track 1 kick-off: the prerequisites, and getting ready for 7 December. One hour.
author: Calum Tomeny
class: cover
colorSchema: light
transition: slide-left
mdc: true
---

<div class="eyebrow">Cyprus AI Upskilling Program</div>

# Agentic Software Delivery

## Track 1 kick-off: ready to sail

<div class="byline">Calum Tomeny · we start on Monday 7 December</div>

<SeaScene class="sea-band" />

<!--
~0:30. Welcome. One goal for this hour: everyone leaves knowing what to install, why, and how to check it, so on 7 December we spend week 1 delivering, not installing.
-->

---

# Today

<div class="agenda">

<div v-click><span class="t">5 min</span><div><strong>The course in one picture</strong> What you'll build, and where each tool fits</div></div>

<div v-click><span class="t">25 min</span><div><strong>The six tools</strong> Claude Code · Git and GitHub · GitHub CLI · Python · Node.js · APM</div></div>

<div v-click><span class="t">10 min</span><div><strong>Let Claude set up the rest</strong> A prompt that installs and checks everything, live</div></div>

<div v-click><span class="t">20 min</span><div><strong>Your questions</strong> Anything about the tools, the course or the weeks ahead</div></div>

</div>

<div class="note" v-click>Ask as we go, too. If something breaks on your machine today, that's useful: better now than on the 7th.</div>

<!--
~1:00. Four parts. The middle is one slide per tool: what it is, why the course needs it, how to install it, how to check it. Then a demo of the setup prompt. Then open questions.
-->

---

# The course in one picture

<img class="wide-art fit-picture" src="/how-it-fits.svg" alt="Your pack lives in apm-marketplace. apm install copies its skill into your island-hopper fork, where /deliver-item writes the code, the tests and the evidence on a new branch. A Reflection issue and a grade go back to the marketplace." />

<div class="big-line small-line">You build a <strong>pack</strong> that teaches a coding agent to deliver a GitHub issue, <strong>and prove it works</strong>. You run it against <strong>Island Hopper</strong>, a small trip planner for Cyprus.</div>

<!--
~2:00. Quick recap for anyone who missed the overview. Left: your pack lives in the apm-marketplace repo. APM copies it into your fork of island-hopper. There you run /deliver-item in Claude Code, and the agent writes the code, the tests and the evidence on a branch. Your reflections and grades go back to the marketplace.
Every tool today appears somewhere in this picture.
-->

---

# Your toolbox

<div class="toolbox">

<div class="tool-card" v-click><div class="tool-ic">🤖</div><strong>Claude Code</strong><span>The agent harness. It runs Claude in a loop with tools to read the issue, write the code and run your pack.</span></div>

<div class="tool-card" v-click><div class="tool-ic">🌿</div><strong>Git + a GitHub account</strong><span>Version control, and where your forks, issues and pull requests live.</span></div>

<div class="tool-card" v-click><div class="tool-ic">⌨️</div><strong>GitHub CLI</strong><span>How you, and the agent, read issues and open pull requests from the terminal.</span></div>

<div class="tool-card" v-click><div class="tool-ic">🐍</div><strong>Python 3.15</strong><span>For the checks and hooks you'll add to your pack, from week 3.</span></div>

<div class="tool-card" v-click><div class="tool-ic">🟩</div><strong>Node.js 26.13.1</strong><span>Island Hopper's stack: build, test and run the practice app.</span></div>

<div class="tool-card" v-click><div class="tool-ic">📦</div><strong>APM 0.39.3</strong><span>Agent Package Manager: package your pack and install it into the app.</span></div>

</div>
<!--
~2:00. Six tools, one click each. Say the role, not the details: the slides after this take one each, and APM gets three because it will be new to most of you.
Versions matter for two of them: Node.js because the app pins it, and APM because the marketplace is tested with 0.39.3.
-->

---

# 🤖 Claude Code

<div class="tool-slide">
<div class="why">

<div class="label">What it is</div>

An **agent harness**: it runs a Claude model in a loop, with tools to read and edit files and run commands, asking first. Your pack plugs into it as skills and hooks.

<div class="label">Why you need it</div>

It's where your pack runs. You'll run `/deliver-item` in it every week.

<div class="label">You need</div>

A **Claude Pro** subscription is plenty for the course. The free plan doesn't include Claude Code.

</div>
<div>

<div class="os3">
<div class="os"><div class="os-name">Where you'll work · the desktop app</div><code>claude.com/download</code><div class="os-note">Sign in, open the <strong>Code</strong> tab. Windows, macOS, Linux (beta).</div></div>
<div class="os"><div class="os-name">Also needed · the terminal version</div><code>irm https://claude.ai/install.ps1 | iex</code><code>curl -fsSL https://claude.ai/install.sh | bash</code><div class="os-note">First on Windows, second on macOS and Linux. For <code>claude -p</code> in week 4: the setup prompt installs it for you.</div></div>
</div>

<div class="check"><span>Check</span> <code>claude --version</code> · <code>claude doctor</code></div>
<div class="small">On Windows, Git for Windows is recommended: it gives Claude Code a Bash shell. It's in the next slide anyway.</div>

</div>
</div>

<!--
~4:00. Harness vs model: Claude (Opus, Sonnet, Haiku) does the reasoning; Claude Code is the harness around it: the loop, the tools, permissions, context loading (CLAUDE.md, AGENTS.md), and the extension points: skills, subagents, hooks, MCP. Agent = model + harness. Your pack doesn't change the model; it plugs into the harness. Week 3's "code or model?" question is about which work goes into the harness as hooks and scripts, and which is left to the model's judgement.
Where you'll work: the Claude desktop app's Code tab. Same Claude Code, with a diff view, a built-in terminal and a browser preview. Linux is beta, Ubuntu 22.04+ and Debian 12+ only; on Fedora or Arch, use the terminal version instead.
The terminal version is still needed: the checklist checks claude --version, and the week 4 headless goal runs claude -p from a script. You don't have to install it by hand: the setup prompt does it.
Package managers work too: winget install Anthropic.ClaudeCode, or brew install --cask claude-code.
The one paid tool. Pro is plenty for the course. Sign-in is a browser flow, nothing to paste.
claude doctor prints install and settings diagnostics without starting a session; it's the first thing to run if something's odd.
Useful commands you'll meet in week 1: /help, and /export to save a transcript as evidence.
-->

---

# 🌿 Git and a GitHub account

<div class="tool-slide">
<div class="why">

<div class="label">What it is</div>

**Git** tracks changes on your machine. **GitHub** hosts the repositories online.

<div class="label">Why you need it</div>

You'll fork two repositories, deliver each issue on its own branch, commit the evidence, and open pull requests. The grader reads your forks.

<div class="label">You need</div>

A free **GitHub account**: <code>github.com/signup</code>. Your forks are public, so never commit secrets, tokens or client code.

</div>
<div>

<div class="os3">
<div class="os"><div class="os-name">Windows</div><code>winget install --id Git.Git -e --source winget</code></div>
<div class="os"><div class="os-name">macOS</div><code>xcode-select --install</code><code>brew install git</code><div class="os-note">either one</div></div>
<div class="os"><div class="os-name">Linux</div><code>sudo apt install git</code><code>sudo dnf install git</code><div class="os-note">apt on Debian and Ubuntu, dnf on Fedora</div></div>
</div>

<div class="check"><span>Tell Git who you are</span> <code>git config --global user.name "Your Name"</code><br/><code>git config --global user.email "you@example.com"</code></div>
<div class="check"><span>Check</span> <code>git --version</code></div>

</div>
</div>

<!--
~3:00. Many of you have Git already: check the version and move on. Git for Windows also installs Git Bash, which Claude Code uses on Windows.
Use whichever GitHub account you like. The important bit is that forks are public: anything you commit, including transcripts in week 2, is visible. We'll talk about scrubbing transcripts then.
-->

---

# ⌨️ GitHub CLI (`gh`)

<div class="tool-slide">
<div class="why">

<div class="label">What it is</div>

GitHub from the terminal: issues, forks, pull requests.

<div class="label">Why you need it</div>

Your pack reads its issue with `gh issue view`, and the agent opens pull requests with it. Claude Code uses your `gh` sign-in.

<div class="label">One setting that matters</div>

In your island-hopper fork, point `gh` at **your** fork, so your pack reads your copy of the issue:

<code>gh repo set-default &lt;you&gt;/island-hopper</code>

</div>
<div>

<div class="os3">
<div class="os"><div class="os-name">Windows</div><code>winget install --id GitHub.cli --source winget</code></div>
<div class="os"><div class="os-name">macOS</div><code>brew install gh</code></div>
<div class="os"><div class="os-name">Linux</div><code>sudo apt install gh</code><div class="os-note">or GitHub's own apt/dnf repo for the latest: cli.github.com</div></div>
</div>

<div class="check"><span>Sign in</span> <code>gh auth login</code> → GitHub.com · HTTPS · web browser</div>
<div class="check"><span>Check</span> <code>gh auth status</code></div>

<div class="small">After installing on Windows, open a new terminal window so it's on your PATH.</div>

</div>
</div>

<!--
~3:00. gh auth login stores a token in your system's credential store; you never paste it anywhere. The set-default line is the one people forget: without it, gh issue view 1 shows the original repository's issue, not yours.
-->

---

# Do I need MCP to connect Claude to GitHub?

<div class="answer">No.</div>

<div class="grid grid-cols-2 gap-8 mt-4">
<div class="mcp-col">

### What happens instead

Claude Code runs commands in your terminal, so it uses **`gh`** directly, with your `gh auth login`.

<div class="flow"><span>Claude Code</span> ➜ <span>gh issue view 1</span> ➜ <span>GitHub</span></div>

No extra server, nothing more to configure. One sign-in covers you and the agent.

</div>
<div class="mcp-col later">

### Why `gh`, not MCP

GitHub has an MCP server, but `gh` suits the course better:

**Works everywhere.** Packs that call `gh` need nothing extra configured.

**Fewer tokens.** An MCP server's tool descriptions load into every session.

**Easy to check.** Commands appear in the transcript, and anyone can re-run them.

</div>
</div>

<!--
~2:00. This comes up every time. GitHub's official MCP server exists (github/github-mcp-server, hosted or local), and it works, but the course doesn't need it: the agent can already run gh, and packs are written that way so they work for everyone without extra setup.
-->


---

# 🐍 Python 3.15

<div class="tool-slide">
<div class="why">

<div class="label">What it is</div>

A scripting language, and the one this course uses for deterministic checks.

<div class="label">Why you need it</div>

From **week 3** you'll add Python checks and hooks to your pack: rules the agent can't skip, such as "was the evidence committed?".

<div class="label">You need</div>

The latest Python, **3.15**. No packages to install yet.

</div>
<div>

<div class="os3">
<div class="os"><div class="os-name">Windows</div><code>winget install -e --id Python.Python.3.15</code></div>
<div class="os"><div class="os-name">macOS</div><code>brew install python@3.15</code></div>
<div class="os"><div class="os-name">Linux</div><code>python.org/downloads</code><div class="os-note">your distro's <code>python3</code> may be older</div></div>
</div>

<div class="check"><span>Check</span> <code>python --version</code> (Windows) · <code>python3 --version</code></div>

<div class="small">Windows: if <code>python</code> opens the Microsoft Store, that's an alias, not Python. Install it as above, or turn the alias off in Settings → Apps → App execution aliases.</div>

</div>
</div>

<!--
~2:30. The least urgent tool: you won't use it until week 3, but install it now so it isn't a blocker later. The evidence hook example in the marketplace is Python.
-->

---

# 🟩 Node.js 26.13.1

<div class="tool-slide">
<div class="why">

<div class="label">What it is</div>

The JavaScript runtime. Island Hopper is a React app, built and tested with Node.

<div class="label">Why you need it</div>

The agent builds the app, runs its tests in a real browser, and records screenshots and video as evidence. All of that needs Node.

<div class="label">Exactly this version</div>

The app pins **26.13.1** in its <code>.nvmrc</code>. Other versions may work, but then your results may differ from everyone else's.

</div>
<div>

<div class="os3">
<div class="os"><div class="os-name">Simplest · any OS</div><code>nodejs.org/en/download</code><div class="os-note">choose v26.13.1</div></div>
<div class="os"><div class="os-name">Already juggle versions?</div><code>fnm install</code><code>nvm install</code><div class="os-note">either one, in island-hopper: both read .nvmrc</div></div>
</div>

<div class="check"><span>Then, in your island-hopper fork</span> <code>npm ci</code><br/><code>npx playwright install chromium</code><br/><code>npm run verify</code></div>
<div class="check"><span>Check</span> <code>node --version</code> → <code>v26.13.1</code></div>
</div>
</div>

<!--
~3:00. npm ci installs the app's exact dependencies. The Playwright line downloads the browser the tests drive. npm run verify does lint, types, tests, build and browser tests: if it passes, your machine is ready for the agent.
Corporate proxies sometimes block the Playwright browser download: if so, tell me today.-->

---

# 📦 Meet APM: the Agent Package Manager

<div class="grid grid-cols-[1.15fr_1fr] gap-8">
<div>

<div class="label">The problem</div>

Teams copy skills, instructions and agent config between repositories by hand. The copies drift, nobody knows which version a repository follows, and the next laptop doesn't get the same setup.

<div class="label">APM's answer</div>

Treat agent instructions as **dependencies**, like code libraries:

<div class="npm-map">
<div class="nm-head">npm</div><div class="nm-head">APM</div><div class="nm-head">What it is</div>
<code>package.json</code><code>apm.yml</code><span>name, version, what it ships and needs</span>
<code>package-lock.json</code><code>apm.lock.yaml</code><span>exact versions installed</span>
<code>npm install</code><code>apm install</code><span>install everything listed</span>
<span>npm registry</span><span>git</span><span>no registry: packs come straight from git</span>
</div>

</div>
<div class="timeline">

<div class="tl" v-click><div class="tl-when">Sep 2025</div><div><strong>Open-sourced by Microsoft</strong> on GitHub, Apache 2.0 licence, version 0.4</div></div>

<div class="tl" v-click><div class="tl-when">15 months</div><div><strong>90+ releases</strong> Still pre-1.0, moving fast, and about 4,500 GitHub stars</div></div>

<div class="tl" v-click><div class="tl-when">Dec 2026</div><div><strong>Version 0.39: nine harnesses, one manifest</strong> Claude Code, GitHub Copilot, Cursor, Codex, Gemini CLI and more. Skills, plugins, hooks and MCP servers, all pinned in the lockfile.</div></div>

</div>
</div>

<!--
~2:30. Most of you won't have used APM, so a little background.
The problem is one every team using agents hits: skills and instructions get copied from repo to repo, and nobody can say which version is where. APM borrows the answer from code: a manifest, a lockfile, an install command. If you know npm, you already know the shape.
History: Microsoft open-sourced it on GitHub in September 2025 (microsoft/apm, Apache 2.0). Its main author is Daniel Meppiel at Microsoft; the second-biggest contributor looks to be an EPAM engineer. It has shipped over 90 releases since: still pre-1.0, and moving fast.
It isn't tied to Claude: the same apm.yml installs into GitHub Copilot, Cursor, Codex, Gemini CLI and others, each in that tool's own format. So the pack you build here is portable.
-->

---

# 📦 APM in this course

<div class="anatomy">

<div class="an-box">
<div class="an-title">Your pack, in apm-marketplace</div>
<div class="tree">packages/&lt;you&gt;-delivery-pack/<br/>├─ <strong>apm.yml</strong><br/>└─ .apm/skills/deliver-item/<br/>&nbsp;&nbsp;&nbsp;└─ <strong>SKILL.md</strong></div>
<div class="tree yml">name: &lt;you&gt;-delivery-pack<br/>version: 0.1.0</div>
</div>

<div class="an-arrow"><code>apm install</code><span>➜</span></div>

<div class="an-box">
<div class="an-title">Your island-hopper fork</div>
<div class="tree">island-hopper/<br/>├─ .claude/skills/deliver-item/<br/>│&nbsp;&nbsp;└─ <strong>SKILL.md</strong><br/>├─ apm.yml<br/>└─ apm.lock.yaml</div>
<div class="an-note">Claude Code finds the skill here, so <code>/deliver-item 1</code> works. APM records what it installed in <code>apm.yml</code> and the lockfile. <code>.gitignore</code> keeps all three out of your commits.</div>
</div>

</div>

<div class="vocab">
<div v-click><strong>Pack</strong> An APM package: an <code>apm.yml</code> and the files it ships.</div>
<div v-click><strong>Skill</strong> A <code>SKILL.md</code>: instructions the agent follows, run as a slash command.</div>
<div v-click><strong>Marketplace</strong> A catalogue of packs. The apm-marketplace repo is one.</div>
<div v-click><strong>New version</strong> Bump <code>version</code> in your <code>apm.yml</code> and reinstall.</div>
</div>

<!--
~2:00. The whole of APM you need in week 1. Your pack is a folder with an apm.yml and a SKILL.md. apm install copies the skill into island-hopper's .claude/skills folder, where Claude Code picks it up as /deliver-item.
While you work on it, you install straight from your local folder: apm install ../apm-marketplace/packages/<you>-delivery-pack --target claude. Edit, reinstall, run again.
Only name and version are required. The basic pack's apm.yml has a few optional extras, such as a description and which files to publish; you'll copy it and rename it in week 1.
-->

---

# 📦 APM 0.39.3

<div class="tool-slide">
<div class="why">

<div class="label">Exactly this version</div>

The marketplace and its CI are tested with **0.39.3**. APM is still pre-1.0 and releases often, so a newer version may behave differently.

<div class="label">No account needed</div>

There's no registry to sign up to: APM fetches packs straight from git, using the Git and GitHub sign-in you already have.

</div>
<div>

<div class="os3">
<div class="os"><div class="os-name">Windows · PowerShell</div><code>$env:VERSION = "v0.39.3"; irm https://aka.ms/apm-windows | iex</code></div>
<div class="os"><div class="os-name">macOS · Linux</div><code>curl -sSL https://aka.ms/apm-unix | sh -s -- @v0.39.3</code></div>
<div class="os"><div class="os-name">Or with Python</div><code>pipx install apm-cli==0.39.3</code></div>
</div>

<div class="check"><span>Check</span> <code>apm --version</code> → <code>0.39.3</code></div>

<div class="small">"apm: command not found"? Open a new terminal.</div>

</div>
</div>

<!--
~1:30. Now just the install. The installer pins the version; pipx is the fallback if your machine blocks install scripts.
In week 1 you install the basic pack from the marketplace, watch it work, then copy it and install your own from your local folder.
-->

---

# Let Claude set up the rest

<div class="grid grid-cols-[1fr_1.5fr] gap-8">
<div>

<div class="where"><span class="where-n">1</span> You: make a GitHub account</div>
<div class="where"><span class="where-n">2</span> You: install the Claude desktop app and sign in</div>
<div class="where"><span class="where-n">3</span> Claude: everything else</div>

<div class="small mt-4">Make an empty <code>course</code> folder. In the app's <strong>Code</strong> tab, choose it as the project folder (Worktree off), and paste the prompt from:</div>

<div class="prompt-link">docs/setup-prompt.md</div>

<div class="small">It asks before every install. Sign-ins stay with you: you run them yourself in the app's Terminal pane.</div>

</div>
<div class="prompt-box">

<div class="prompt-title">The prompt, in short</div>

<ol>
<li>Install <strong>Claude Code</strong> in the terminal too</li>
<li>Check <strong>Git</strong>, set your name and email</li>
<li>Install and sign in to the <strong>GitHub CLI</strong></li>
<li>Check <strong>Python 3.15</strong></li>
<li>Get <strong>Node.js 26.13.1</strong></li>
<li>Install <strong>APM 0.39.3</strong></li>
<li><strong>Fork and clone</strong> both repos, side by side</li>
<li>Turn on Issues, copy <strong>the starter issue</strong>, point <code>gh</code> at your fork</li>
<li><code>npm ci</code>, Playwright, <code>npm run verify</code></li>
</ol>

<div class="prompt-end">…and ends with a ✅ / ❌ table of what's done and what's left.</div>

</div>
</div>

<!--
~3:00. Two things only you can do: the GitHub account, and installing and signing in to the Claude desktop app, because the prompt runs inside it. Then paste the prompt into the app where you'll work: Code tab, the course folder as the project folder, Worktree off. It does the rest of the checklist, including installing the terminal version of Claude Code for week 4.
It checks before installing, asks before every install, and never asks for a password: for sign-ins (gh auth login, and signing in the terminal version of Claude Code) it asks you to run the command yourself in the app's Terminal pane.
Not on the app (Fedora, Arch, or you prefer a terminal)? Install Claude Code in a terminal, run claude in the course folder and paste the same prompt.
Read what it wants to run before you approve. That's a habit worth building for the whole course.
-->

---
class: demo
---

# Demo: the setup prompt

<div class="big-line">Live, on a machine with just the Claude desktop app.</div>

<div class="watch">

<div v-click>👀 It <strong>checks first</strong>, and skips what's already installed</div>

<div v-click>✋ It <strong>asks before each install</strong>, and says which command it will run</div>

<div v-click>🔑 It hands <strong>sign-in</strong> back to you, in the app's Terminal pane: <code>gh auth login</code></div>

<div v-click>✅ It ends with a <strong>checklist table</strong> you can screenshot if you need help</div>

</div>

<!--
~4:00. Run the prompt in a fresh folder. If time is short, start it here and let it run in the background while you take questions, then show the final table.
Point out the permission prompts: approve, and say why you approved.
-->

---

# Your pre-start checklist

<div class="grid grid-cols-2 gap-x-10 checklist">

<div>
<div class="where"><span class="where-n">1</span> Install the tools <span class="where-run">check in any terminal</span></div>
<div class="item">☐ <strong>Claude Code</strong> installed and signed in<br/><code>claude --version</code></div>
<div class="item">☐ <strong>GitHub CLI</strong> signed in<br/><code>gh auth status</code></div>
<div class="item">☐ <strong>APM CLI 0.39.3</strong><br/><code>apm --version</code></div>
<div class="item">☐ <strong>Git</strong>, <strong>Python 3.15</strong> and <strong>Node.js 26.13.1</strong></div>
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

<div class="note">The setup prompt ticks all of these for you. Tick every box before Monday 7 December.</div>

<!--
~1:30. Same checklist as the overview deck and the curriculum. If every box is ticked, you're ready.
-->

---

# Monday 7 December: set sail

<div class="rhythm">

<div class="day" v-click>
<div class="dname">Before</div>
<div class="dtitle">Get ready</div>

Tick the checklist. Read the island-hopper README and the starter issue, Trip postcard.

</div>

<div class="day" v-click>
<div class="dname">Mon 7</div>
<div class="dtitle">Set sail</div>

Week 1, First Landing. Install the basic pack and run <code>/deliver-item</code> on your issue. Watch what it does.

</div>

<div class="day" v-click>
<div class="dname">Fri 11</div>
<div class="dtitle">Checkpoint</div>

Your own pack has delivered your issue: planned it, asked about the unclear bit, and built it.

</div>

</div>

<div class="note" v-click>Starred links in the curriculum's skills list are the short reads. Read each one when you get to it, not all at once.</div>

<!--
~1:30. What the first week looks like. No theory phase: you run an agent on a real issue on day one.
-->

---
class: text-center closing
---

# Questions?

<div class="big-line">Tools · setup · the course · the weeks ahead</div>

<div class="links">

**Setup prompt** github.com/calum-tomeny-epam/apm-marketplace/blob/main/docs/setup-prompt.md

**Curriculum** github.com/calum-tomeny-epam/apm-marketplace/blob/main/docs/curriculum.md

**Practice app** github.com/calum-tomeny-epam/island-hopper

</div>

<SeaScene class="sea-band" />

<!--
~25:00. Open for questions. If there are none, offer to help anyone through the setup prompt live.
-->
