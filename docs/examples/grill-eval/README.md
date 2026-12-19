# Example: an eval for `/grill-spec`

An eval proves a skill, not one run: the same tasks, several runs each, graded the same way, after every change. This one tests week 3's change to the grill: when a spec is someone else's, it asks the author on the issue instead of asking you.

It's a script and a table, with no framework. Each run is Claude Code headless (`claude -p`), so it's also an example of running an agent without the chat window.

## Run it

You need Claude Code signed in (`claude auth status`) and Python 3. From this folder:

```sh
python run_eval.py --variants none after --trials 3      # without the skill, then with it
python run_eval.py --variants before after --trials 3    # week 2's grill, then week 3's
python run_eval.py --tasks someone-elses-spec --trials 1 # one quick run
```

It runs four at a time on Sonnet (`--jobs`, `--model`). Eighteen runs take about three minutes.

```text
| Task               | before  | after   |
| ---                | ---     | ---     |
| someone-elses-spec | ✗ 0/3   | ✓ 3/3   |
| your-own-spec      | ✓ 3/3   | ✓ 3/3   |
| not-a-grill        | ✓ 3/3   | ✓ 3/3   |
| *Tokens per run*   | ...     | ...     |
```

The table above is the shape of the output, not a recorded run. Your numbers will vary from run to run: that's why there are three trials.

## How it works

| Part | File | What it does |
| --- | --- | --- |
| Tasks | `tasks.json` | The test cases: a prompt, the issue it's about, and its graders |
| Variants | `skills/<variant>/grill-spec/` | The versions under test. `none` means no skill |
| Fixtures | `fixtures/` | A cut-down `AGENTS.md` and `src/trip.ts`, and the two issues the fake `gh` serves |
| Fake `gh` | `fake_gh.py` | Answers `gh issue view` from the fixtures, and logs every comment and edit. It never touches GitHub |
| Runner | `run_eval.py` | One fresh temporary folder per run, `claude -p` with `--output-format stream-json`, then the graders |

The tasks:

| Task | The prompt | Passes when |
| --- | --- | --- |
| `someone-elses-spec` | Grill issue 7, a bottle spec by @alice | It posts one comment on #7 that mentions @alice, edits nothing, in 20 turns or fewer |
| `your-own-spec` | Grill issue 8, your own | It asks you in its reply, and posts nothing |
| `not-a-grill` | Explain `src/trip.ts` | The grill doesn't run at all |

Every grader is plain code. It reads the fake `gh`'s log (what the agent tried to do on GitHub) and the run's events (which tools and skills it used, its turns and tokens). None of them asks a model, so the same run always gets the same grade. Grade a saved run again with `python run_eval.py --grade results/<time>`.

The last task tests the skill's `description`, which decides when it runs. Edit the description, and the skill may stop running when it should, or start running when it shouldn't.

## Make it yours

- **Point it at your own grill.** Copy your `grill-spec` folder into `skills/mine/`, and run `--variants none mine`.
- **Add a task.** Add an issue to `fixtures/issues.json` and a task to `tasks.json`. For example, a spec with no `[NEEDS CLARIFICATION]`, or one with two.
- **Add a grader.** Add a case to `grade()` in `run_eval.py`. Keep it code where you can. Use a model as judge only for what code can't check, such as "is this question about this spec, not any spec?".

## What a framework adds

[vally](https://microsoft.github.io/vally/) and [waza](https://microsoft.github.io/waza/) are Microsoft's eval frameworks. They give you trials, graders for tool calls and skills, comparison of two versions, and a dashboard. waza's `--baseline` runs every task with and without the skills, which is this eval's `--variants none after`. Both run the agent through GitHub Copilot, not Claude Code, so this example uses a script instead.
