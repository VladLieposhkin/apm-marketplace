# Notes: `<github-user>-delivery-pack`

<!-- Your notes: one section per block, weeks 1 to 3. It comes with the basic pack, so your copy has it too. It isn't published with your pack. -->

## A. The basic pack's run

Tokens (`/usage`): · Time: · Times I stepped in:

- What did it read? *(the tool calls in the session)*
- What did it decide without asking? *(the diff, next to the spec)*
- Where did it guess? *(its messages, and the `[NEEDS CLARIFICATION]` item)*
- Where would I have stepped in?
- What did its own list of decisions leave out?

## B. Audit

| Criterion marked `Met` | Does its test check what the criterion says? | What I broke, and did a test fail? |
| --- | --- | --- |
|  |  |  |
|  |  |  |

## C. Plain prompt

Tokens: · Time: · Times I stepped in:

- What did the basic pack add, and what did it cost?

## D. Change log

| Version | What I changed | What I expected | What happened |
| --- | --- | --- | --- |
| 0.1.0 |  |  |  |

## E. Run it twice

- What differed between the two plans, and what rule would stop it?

## 2A. My spec

- Spec: *(link to the issue in your fork)*
- The grill's best question, and what it changed:
- What I fixed in `/grill-spec` after the first try:
- The criterion that was hardest to make provable, and how I rewrote it:

## 2B. The gap

- What my week 1 run was missing, or had wrong, against the Required table:
- What my pack asked and guessed on its first run of my spec:
- What happened when it resumed in a new session, and anything it redid or lost:

*(Add a change-log row in section D for each change.)*

## 2C. Runtime evidence

- The example video's length before my fix: · after:
- What I changed in the recorder:
- One thing my feature's video showed that the tests didn't, or the other way round:

## 2D. Baseline and ship

Version:

| Tokens (`/usage`, both sessions) | Time | Times I stepped in |
| --- | --- | --- |
|  |  |  |

- What did the proof cost, compared with `own-pack-run-1`? Is the gap bigger than the drift between your two week 1 runs?
- What I changed in my spec after the run, and why:

## 3A. The bottle

- The spec on my board: *(link)* · Its author:
- The grill's best question, and the author's answer:
- What went wrong on a spec my pack wasn't tuned for?
- What my audit of my spec's delivery found, and the break I tried:
- What the bottle spec's author found when they audited my delivery, and what I changed in my pack:

## 3B. Split and lock

- What the test designer's tests checked that my week 2 tests didn't, or missed:
- What happened when I tried to edit a locked test:

## 3C. Headless

Version:

| Run | Tokens (`run.json`) | Time | Turns | Cost |
| --- | --- | --- | --- | --- |
| Week 2 baseline (2D) |  |  |  |  |
| Headless run 1 |  |  |  |  |
| Headless run 2 |  |  |  |  |

- Is the gap from the baseline bigger than the gap between my two headless runs?
- What I allowed in `--allowedTools`, and why:
- Anything the run tried that wasn't allowed:

## 3D. Grill eval

- What the eval caught that one run wouldn't have:
- My new task, and its grader:
