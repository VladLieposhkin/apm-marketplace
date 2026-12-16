# Tokens, cost and choosing models

Every word an agent reads or writes is counted in **tokens**, and tokens cost money and time. A good pack delivers the same result with fewer of them. This is sometimes called *tokenomics*.

## What uses tokens

- **Input:** everything in the conversation that the model reads. That includes your skill, the issue, every file the agent opens, and every command output it sees, and it's re-read on every turn.
- **Output:** everything the model writes, including code, reports and its own reasoning.
- **Thinking:** extended thinking produces extra output tokens.

The conversation grows as the agent works, so a huge file read early on keeps costing for the rest of the session.

## Measure first

You can't improve what you don't measure.

- In Claude Code, run **`/usage`** and look under the **Session** heading for the session's token use, by model. If you're on a Pro or Max subscription, the cost figure there doesn't apply to you, but the token counts still do: compare those.
- Record it in your `NOTES.md` and in your Reflection issue.
- Compare versions of your pack on the same issue. Did v0.3.0 use fewer tokens than v0.2.0 for the same result?

## Choose the right model for each job

Bigger models are better at hard reasoning, and cost more. Smaller models are fast and cheap, and are fine for simple, well-defined work.

| Job | Model size |
| --- | --- |
| Understanding the spec, planning, tricky implementation | Larger (for example Opus or Sonnet) |
| Summarising a log, writing the ledger, formatting the report | Smaller (for example Haiku) |
| Checking a fact (a file exists, a test passed) | **No model.** Use a script. See [Deterministic code vs AI judgement](deterministic-vs-ai.md). |

How to choose, in Claude Code:

- A **skill** can set `model:` in its frontmatter for the turn it runs in.
- A **subagent** can set `model: haiku` (or `sonnet`, `opus`, or a full model ID) in its frontmatter. Send simple, verbose work there, so it doesn't fill the main conversation.
- `/model` switches the model for the session.

## Ways to use fewer tokens

1. **Move checks into code.** A Python script that checks evidence costs nothing. Asking the model to check costs tokens and can still be wrong.
2. **Keep `SKILL.md` short.** Put long reference material in separate files that the skill reads only when needed. Claude Code loads a skill's full content only when it's invoked, and scripts in a skill folder are run, not read.
3. **Read less.** Search for what you need (`grep`, or reading a few lines) instead of opening whole files. Don't read `node_modules`, the lockfile or build output.
4. **Quiet the noisy commands.** Write long output to a file (`npm run verify > verify.log 2>&1`), then show the agent only the summary lines. That's what the basic pack does.
5. **Delegate verbose work.** Let a subagent run the tests and return a short summary, so the details stay out of the main conversation.
6. **Start fresh between tasks.** `/clear` resets the conversation when moving on to unrelated work.
7. **Think only where it helps.** Extended thinking is great for planning, and wasteful for formatting a table.
8. **Stop early.** A clear stop rule ("three failed attempts, then report") prevents expensive loops.

## Efficiency is more than tokens

- **Time:** wall-clock time from `/deliver-item` to the report.
- **Human interventions:** each question or approval costs a person's attention. Ask only what matters, and batch your questions.
- **Rework:** a failed `verify` that has to be fixed later costs more than getting it right first time.

Track all four in your reflections. The best pack isn't the cheapest one; it's the one that gets a correct, proven result for the least total effort.

## Further reading

- [Claude Code: manage costs effectively](https://code.claude.com/docs/en/costs)
- [Claude Code subagents](https://code.claude.com/docs/en/sub-agents) (including the `model` setting)
- [Claude models overview](https://docs.claude.com/en/docs/about-claude/models/overview) and [pricing](https://www.anthropic.com/pricing)
- [Prompt caching](https://docs.claude.com/en/docs/build-with-claude/prompt-caching): how repeated context gets cheaper
