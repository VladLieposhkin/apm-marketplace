# Track 1 decks

Five [Slidev](https://sli.dev/) decks that share these components and styles:

| Deck | What it's for |
| --- | --- |
| `slides.md` | A 10-minute overview of the course: what participants will learn, the four-week voyage, the weekly rhythm, how results are checked, and the pre-start checklist. The detailed tasks are in the [curriculum](../../docs/curriculum.md). |
| `kickoff.md` | The one-hour kick-off before week 1: one slide per prerequisite (what it is, why the course needs it, how to install and check it on each OS), whether you need MCP for GitHub (no), a demo of the [setup prompt](../../docs/setup-prompt.md), and time for questions. |
| `week-1.md` | The one-hour set-sail session that opens week 1 (Monday 7 December): the week's blocks, a setup check, the starter issue, a demo of the basic pack with a run review, how to check its claims, the control run, a demo of the change loop for your own pack, the stages to add this week, Wednesday's drop-in and Friday's 4pm check, the five branches to push, then time to start. |
| `week-2.md` | The one-hour session that opens week 2 (Monday 14 December): spec-driven development and where Spec Kit fits, a provable criterion, writing your own spec and grilling it, next week's swap, claims and evidence, a spot-the-faults exercise, a week 1 video and how to fix it, the honesty gate, then the week's blocks, pushes and checkpoint. |
| `week-3-evals.md` | Not a session yet: the four evals slides moved out of week 2 (why evals, changing a skill without breaking it, an example eval of `/grill-spec`, and an eval dashboard), kept for week 3's session, when people build their eval set. |

## Present it

You need Node.js. From this folder:

```sh
npm ci
npm run dev
```

The overview opens at <http://localhost:3030>. For the kick-off, run `npm run dev:kickoff` instead, for week 1, `npm run dev:week-1`, and for week 2, `npm run dev:week-2`.

| Key | What it does |
| --- | --- |
| Arrow keys or space | Next or previous slide and click |
| `P` | Presenter view: speaker notes with timings, the next slide and a timer |
| `F` | Full screen |
| `O` | Overview of all slides |

To keep your notes private, open the deck at <http://localhost:3030> on the shared screen (or share only that window in a call) and presenter view at <http://localhost:3030/presenter> on your own screen. The two stay in sync.

`npm run export` (or `npm run export:kickoff`, `npm run export:week-1`) saves a PDF (it needs `playwright-chromium`). Animations show as a single frame.

## What's where

```text
slides.md          the overview's slides and speaker notes
kickoff.md         the kick-off's slides and speaker notes
week-1.md          the week 1 session's slides and speaker notes
week-2.md          the week 2 session's slides and speaker notes
week-3-evals.md    the evals slides, kept for week 3
global-top.vue     the voyage progress bar along the bottom of each slide
components/        the animated sea, voyage map and illustrations
styles/index.css   colours and layout, matching the course art
public/            the voyage chart and an Island Hopper screenshot
```

The art comes from this repository's [`docs/images/`](../../docs/images/) and island-hopper's `docs/screenshot.png`. Animations stop for anyone with reduced motion turned on.
