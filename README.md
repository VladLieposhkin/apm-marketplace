# apm-marketplace

![A little sailing boat carries a delivery pack from the marketplace island to the Island Hopper island](docs/images/banner.svg)

Delivery packs for the **Cyprus AI Upskilling Program - Agentic Software Delivery**.

You'll build an AI "delivery pack": a set of instructions that teaches a coding agent to take a GitHub issue, implement it, and **prove** that it works. You'll package it with APM, share it here, and run it against [island-hopper](https://github.com/calum-tomeny-epam/island-hopper).

New here? Start with the [four-week curriculum](docs/curriculum.md). It takes you from setup to demo day, and week 1 begins with the [island-hopper README](https://github.com/calum-tomeny-epam/island-hopper#readme), which explains the app and the starter issue you'll deliver.

## Program guides

| Guide | What's in it |
| --- | --- |
| 📅 [Four-week curriculum](docs/curriculum.md) | What to learn, build and check each week |
| ✍️ [Writing your pack](docs/writing-your-pack.md) | Writing instructions an agent follows: one change at a time, asking that waits, and what a good plan contains |
| 🚀 [Improving your pack](docs/improving-your-pack.md) | Required evidence, and stretch goals |
| ⚙️ [Deterministic code vs AI judgement](docs/deterministic-vs-ai.md) | What belongs in Python scripts and hooks, and what needs the model |
| 🪙 [Tokens, cost and choosing models](docs/tokens-and-models.md) | Measuring and reducing token use, and picking the right model |
| 📚 [Resources](docs/resources.md) | Links for anyone new to agents, APM, specs, testing or accessibility |
| 🎓 [How grading works](grades/README.md) | How a pack is scored, and what to push for a grade |
| 🏆 [Leaderboard](LEADERBOARD.md) | Graded packs, ranks and badges |

## How the two repositories fit together

![Your pack lives in apm-marketplace. apm install copies its skill into your island-hopper fork, where /deliver-item writes the code, the tests and the evidence on a new branch.](docs/images/how-it-fits.svg)

<details>
<summary>The same picture as text</summary>

```text
apm-marketplace (here)                      your fork of island-hopper
──────────────────────                      ──────────────────────────
packages/<your-pack>/                       the app + your copy of the starter issue
  apm.yml
  .apm/skills/deliver-item/SKILL.md ──apm install──▶ .claude/skills/deliver-item/SKILL.md

                                            claude> /deliver-item 1
                                              ├─ code and tests on a new branch
                                              └─ evidence in .verification/issue-1/
```

</details>

## What is APM?

[APM (Agent Package Manager)](https://microsoft.github.io/apm/) is like npm, but for AI agent instructions. Instead of code libraries, it shares **skills** (instructions an agent follows, such as `/deliver-item`), **agents** and other context, and installs them into a project for tools like Claude Code or GitHub Copilot.

- A **pack** is a folder with an `apm.yml` file (name, version, what's included) and the files it ships, such as `.apm/skills/<skill-name>/SKILL.md`.
- A **skill** is a Markdown file with a short header (`name`, `description`) followed by instructions. In Claude Code, a skill called `deliver-item` becomes the `/deliver-item` command.
- `apm install` copies a pack's files into a project. For Claude Code, skills land in `.claude/skills/`. It also records what it installed in `apm.yml` and `apm.lock.yaml`. island-hopper's `.gitignore` keeps these files out of your commits, so installing a pack never leaves your working tree dirty.
- A **marketplace** is a catalogue of packs. This repository is one: the root `apm.yml` lists every pack, and `apm pack` turns that list into `.claude-plugin/marketplace.json`.

## What you need

- [APM CLI](https://microsoft.github.io/apm/) **0.39.3** (the version this repository is tested with). Check with `apm --version`.
- [Claude Code](https://claude.com/claude-code). Other agents may work, but the instructions here use Claude Code.
- Python 3, if your pack uses scripts or hooks (see [Deterministic code vs AI judgement](docs/deterministic-vs-ai.md)).
- The [GitHub CLI](https://cli.github.com/), signed in with `gh auth login`, so packs can read issues.
- Git, and the toolchain for the repository you deliver into. For island-hopper that's Node.js 26.13.1 (see the `setup` line in its [`AGENTS.md`](https://github.com/calum-tomeny-epam/island-hopper/blob/main/AGENTS.md)).
- Your fork of island-hopper, with your copy of the starter issue (see its README). In your fork's folder, run `gh repo set-default <github-user>/island-hopper` once, so `gh` reads issues from **your fork** and not from the original repository.

## Step 1: Try the basic pack

`basic-delivery-pack` is a simple, working pack. Try it first to see the whole loop.

In your **island-hopper fork**:

```sh
apm marketplace add calum-tomeny-epam/apm-marketplace --name apm-marketplace
apm marketplace browse apm-marketplace
apm install basic-delivery-pack@apm-marketplace --target claude
```

Then start Claude Code and deliver your issue:

```text
claude
> /deliver-item 1
```

Replace `1` with your issue number. Watch what it does, and write a run review of it in your pack's [`NOTES.md`](packages/basic-delivery-pack/NOTES.md). Then look at the branch it created, the tests, and `.verification/issue-1/report.md`. Run `npm run verify` yourself. Does the evidence match reality? Try to break one claim: remove part of the feature and see whether a test fails ([curriculum, week 1](docs/curriculum.md#week-1-first-delivery)).

Keep this run as a baseline to compare your own pack against, and remove the basic pack:

```sh
git switch main
git branch -m issue-1 baseline-basic
git push -u origin baseline-basic
apm uninstall basic-delivery-pack@apm-marketplace
```

Never merge a delivery branch into `main`. Every run starts from the same `main`, so you can compare one version of your pack with the next.

## Step 2: Make your own pack

1. **Fork this repository** and clone your fork next to your island-hopper fork. Work on your fork's `main`: it's where your pack is shared from (step 6).
2. **Copy the basic pack** as your starting point, using your GitHub username:

   ```sh
   cp -r packages/basic-delivery-pack packages/<github-user>-delivery-pack
   ```

3. **Edit `packages/<github-user>-delivery-pack/apm.yml`**: change `name` to match the folder, and set `version` to `0.1.0`, `description` and `author`.

Don't edit the root `apm.yml` or `.claude-plugin/marketplace.json`. Maintainers list everyone's pack there at the end of the course (step 6), so packs don't conflict with each other.

## Step 3: Install it while you work on it

From your **island-hopper fork**, install straight from your local folder:

```sh
apm install ../apm-marketplace/packages/<github-user>-delivery-pack --target claude
```

After you edit the pack, run the same command again to pick up the changes. Then start a new Claude Code session, so it loads the new version.

**Trying someone else's pack** (optional): their pack isn't in the marketplace yet, so install it from their fork. Both packs provide `/deliver-item`, so use a second clone of your island-hopper fork and keep your own setup untouched. From the folder that holds both your forks:

```sh
git clone https://github.com/<their-github-user>/apm-marketplace partner-marketplace
git clone https://github.com/<github-user>/island-hopper island-hopper-partner
cd island-hopper-partner
gh repo set-default <github-user>/island-hopper
apm install ../partner-marketplace/packages/<their-github-user>-delivery-pack --target claude
```

Then run `npm ci`, start `claude` there, and deliver one of your practice issues.

## Step 4: Deliver, check, improve

Run `/deliver-item <issue-number>`, check the result, and improve the pack. Repeat. Change one thing at a time, and write down what each change did: [Writing your pack](docs/writing-your-pack.md) shows how.

Before each run, delete or rename the last run's branch (`git branch -D issue-<issue-number>`, or `git branch -m issue-<issue-number> issue-<issue-number>-v0.1.0` to keep it). Your pack can't create the branch while it exists.

When you're happy with a run, push the delivery branch to your fork, so others (and the grader) can see it:

```sh
git push -u origin issue-<issue-number>
```

**[Improving your pack](docs/improving-your-pack.md)** has two parts:

- **Required:** the evidence every pack must leave behind (a report with run details and typed evidence for every criterion, a ledger, the `verify` log, and runtime evidence such as screenshots and a video), plus a few honesty rules. The basic pack only does some of this, so closing that gap is your first job.
- **Stretch goals:** optional extras grouped by theme, from testing like a pro to giving your pack a personality.

Your pack says what to do and what proof to leave; island-hopper's `AGENTS.md`, which is loaded into every session, says how to do it there ([more](docs/improving-your-pack.md#your-pack-and-the-projects-agentsmd)).

When you make a new version, bump `version` in your pack's own `apm.yml`.

## Step 5: Reflect

After each real run, your pack raises a **Reflection** issue in this repository. It uses this title format so reflections are easy to find and compare:

```text
Reflection: <pack-name> v<version> on <github-user>/island-hopper#<issue-number>
```

Your pack drafts it, shows you the text, and creates it with `gh issue create` when you say yes. Don't raise it by hand: teaching your pack to do it is part of the job (see [Improving your pack](docs/improving-your-pack.md#reflection-issues)).

## Step 6: Share your pack

Push each version of your pack to your fork's `main`, changing **only your pack folder**. That's how you share it: others install it from there (step 3), and the grader reads it there (step 7). Don't open a pull request.

At the end of the course, maintainers copy every finished pack from its fork into this repository and add them all to the marketplace in one go. After that, anyone can install it by name:

```sh
apm marketplace update apm-marketplace
apm install <github-user>-delivery-pack@apm-marketplace --target claude
```

<details>
<summary>For maintainers: listing the packs at the end of the course</summary>

On an up-to-date `main`, copy in each finished pack from its owner's fork. Then register each new pack, or update an existing pack's version, regenerate the catalogue, and commit it all in one commit:

```sh
git fetch https://github.com/<owner>/apm-marketplace main && git checkout FETCH_HEAD -- packages/<pack>   # each pack
apm marketplace package add ./packages/<pack> --name <pack> --version <version> --no-verify   # new pack
apm marketplace package set <pack> --version <version>                                        # new version
apm pack --offline
git add packages apm.yml .claude-plugin/marketplace.json
git commit -m "List the course's packs in the marketplace"
```

Run the `fetch` and `add` or `set` lines once per pack before `apm pack`, and check each pack's folder before you commit it: CI then checks every pack installs and provides `/deliver-item`. Packs that aren't listed yet still work in the course: participants install them from each other's forks, and the grader reads them from the fork's `main`.

</details>

## Step 7: Get graded

In week 4, there's nothing to send. Push your pack to your apm-marketplace fork's `main`, and your delivery of the mystery issue to `issue-<n>` in your island-hopper fork. A maintainer runs `/grade-pack <github-user>` in this repository, and it finds the delivery from the issue's title, so keep the title as it is, starting with `Mystery:`. If you want a different delivery graded, send a maintainer the link to its branch.

The skill reads your pack from your fork's `main`, checks your evidence, re-runs the project's verify command on your delivery, scores it out of 100, awards badges and a rank, and opens a pull request with your grade.

See the **[🏆 Leaderboard](LEADERBOARD.md)** and [how grading works](grades/README.md). Each new version of your pack can be graded again: push it to your fork's `main` first.

## Repository layout

```text
apm.yml                            The marketplace: lists every pack (maintainers edit it)
.claude-plugin/marketplace.json    Generated by `apm pack` (maintainers commit it)
packages/
  basic-delivery-pack/             The simple starter pack, with a blank NOTES.md (run review, change log)
  <github-user>-delivery-pack/     Yours
docs/                              Curriculum, guides and resources
docs/examples/evidence-hook/       A Python Stop hook to copy into your pack
tests/                             Tests for the evidence hook, run by CI
grades/                            One grade file per graded pack version
LEADERBOARD.md                     Generated from grades/
.claude/skills/grade-pack/         The maintainers' grading skill and rubric
.github/                           CI and the reflection template
```

## A word on safety

A pack is instructions that an AI agent follows with your permissions. Read any pack before you install it, and keep an eye on what your agent asks to run.

## Licence

[MIT](LICENSE)
