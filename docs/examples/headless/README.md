# Example: a headless run script

Block C of week 3 runs your pack with `claude -p`, with nobody at the keyboard. These two scripts do the same job, one per shell. Copy the one for your machine into your pack's `scripts/`, list it in `includes:`, and run it from your island-hopper fork's root with an issue number. `apm install` doesn't copy `scripts/` into island-hopper, so run it by its path in your pack, next door in your apm-marketplace fork.

**They allow too little, on purpose.** Their `--allowedTools` is reading, editing and git, and your pack needs more than that. Finding out what more is your job: see [Finding what your pack needs](#finding-what-your-pack-needs).

| Your machine | Script | Run it with |
| --- | --- | --- |
| Mac, Linux, Git Bash on Windows | [`run-headless.sh`](run-headless.sh) | `../apm-marketplace/packages/<github-user>-delivery-pack/scripts/run-headless.sh <n>` |
| Windows PowerShell, ISE or PowerShell 7 | [`run-headless.ps1`](run-headless.ps1) | `powershell -ExecutionPolicy Bypass -File ..\apm-marketplace\packages\<github-user>-delivery-pack\scripts\run-headless.ps1 <n>` |

Both scripts:

1. **Refuse to start on a dirty tree.** A file your pack didn't make stops the run, because the pack asks what to do with it and nobody is there to answer.
2. **Run `claude -p "/deliver-item <n>"`** with `--output-format json`, the `--allowedTools` list, `acceptEdits`, and the turn and budget limits.
3. **Write the output outside the repo while the run goes on**, then move it to `.verification/issue-<n>/run.json`. A plain `> .verification/issue-<n>/run.json` creates the file before `claude` starts, and the pack finds it untracked on `main`.
4. **Commit `run.json` on `issue-<n>`**, after the pack's own commits. If the run ended somewhere else, they leave it uncommitted and say so. Clear it before the next run (`git clean -fd .verification/issue-<n>`), or the next run won't start on the dirty tree.
5. **Print the time, turns, cost and Claude's final message**, then every command the run was refused, from `run.json`'s `permission_denials`.

## Finding what your pack needs

Nobody is there to approve a command, so a command that no rule allows is refused. Run the script, and read the refusals it prints:

```text
Refused 2 command(s). Add a rule for each one your pack needed:
  Bash: gh issue view 8 --json number,title,body,url
  Bash: npm run verify
```

For each one, decide whether your pack needed it. If it did, add the narrowest rule that covers it, such as `Bash(gh issue view *)` rather than `Bash(gh *)`, and run again. If it didn't, leave it refused, and find out why your pack tried it. Note each rule you added, and why, in `NOTES.md` 3C.

- **Expect several runs.** The first refusal often stops the run within a minute: a pack that can't read its issue can't start. Later ones come after the code is written, and cost more.
- **A refused command doesn't always stop the run.** The agent may work around it, or report success without it. Read the refusals even when the run says it delivered. No `verify` run means no proof, and no lock check run means no ledger row, which the checkpoint looks for.
- **Done when** a run on `<s>` ends with nothing refused that your pack needed.

## Windows

- **Allow `PowerShell(...)` as well as `Bash(...)`.** On Windows, Claude Code runs commands through its PowerShell tool, and a `Bash(...)` rule doesn't cover a PowerShell call. The refusals say which tool was refused: write the rule for that tool. The `.ps1` script starts with `Bash(git *)` and `PowerShell(git *)` to show both forms.
- **Don't use `>` in Windows PowerShell 5.1.** It writes UTF-16, and the checkpoint can't read the file. The `.ps1` script uses `Start-Process -RedirectStandardOutput`, which saves the bytes as they are. PowerShell 7's `>` writes UTF-8, but the script works the same in both.
- **Line breaks.** PowerShell continues a line with a backtick, not a backslash. Bash's `\` at a line end means nothing to PowerShell, and each line runs as a command of its own.
- **Git Bash** needs `MSYS_NO_PATHCONV=1`, or it turns `/deliver-item` into a Windows path. The `.sh` script sets it.

## When it stops straight away

Read the `result` it prints:

- **`Not logged in`**: run `claude`, type `/login`, then `/exit`, and run the script again.
- **A 429 naming a workspace rate limit**: `claude` is using an API key whose workspace has a low per-minute cap. A set `ANTHROPIC_API_KEY` wins over `/login`. Clear it for the window (`unset ANTHROPIC_API_KEY`, or `Remove-Item Env:ANTHROPIC_API_KEY` in PowerShell) and `/login`, or use a key with a higher limit.
- **A question for you**: the pack stopped at something it couldn't decide. Answer on the issue and run again: since block A your pack reads the comments first. To carry on the same session instead, `claude --resume <session_id from run.json>`.
- **A command it was refused**: see [Finding what your pack needs](#finding-what-your-pack-needs).
