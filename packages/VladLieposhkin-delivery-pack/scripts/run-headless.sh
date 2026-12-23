#!/usr/bin/env bash
# Run /deliver-item headless on one issue, and keep its run.json as evidence.
# Mac, Linux, or Git Bash on Windows. Run it from your island-hopper fork:
#   ../apm-marketplace/packages/<github-user>-delivery-pack/scripts/run-headless.sh <issue-number>
set -euo pipefail

n="${1:?usage: run-headless.sh <issue-number>}"

# A file the pack didn't make stops the run: it asks what to do with it, and nobody is there to answer.
if [ -n "$(git status --porcelain)" ]; then
  echo "The working tree isn't clean. Commit, stash or delete these first:" >&2
  git status --short >&2
  exit 1
fi

# Deliberately too little: your pack needs more than reading, editing and git. Run it, read what it was
# refused (printed at the end), and add a rule for each command your pack needed. Nothing more.
tools="Read Glob Grep Edit Write Bash(git *) Bash(gh issue view *) Bash(gh repo view *) Bash(date -u *) Bash(npm run verify *) Bash(npm run evidence *) Bash(python3 .claude/hooks/VladLieposhkin-delivery-pack/scripts/check_tests_unchanged.py *)"

# Write outside the repo while the run goes on. A redirect into .verification/ would make
# the file before claude starts, and the pack would find it untracked on main.
tmp="$(mktemp)"
start=$(date +%s)
echo "Running /deliver-item $n headless..."

# MSYS_NO_PATHCONV stops Git Bash turning "/deliver-item" into a Windows path. Elsewhere it does nothing.
MSYS_NO_PATHCONV=1 claude -p "/deliver-item $n" \
  --output-format json \
  --allowedTools "$tools" \
  --permission-mode acceptEdits \
  --max-turns 80 --max-budget-usd 5 \
  > "$tmp" || true

if [ ! -s "$tmp" ]; then
  echo "claude wrote no output. Is it installed and signed in? Try: claude auth status" >&2
  exit 1
fi

out=".verification/issue-$n/run.json"
mkdir -p "$(dirname "$out")"
mv "$tmp" "$out"

# Commit run.json on the run's branch, after the pack's own commits.
if [ "$(git branch --show-current)" = "issue-$n" ]; then
  git add "$out"
  git commit -q -m "Add run.json from the headless run of #$n"
  echo "Committed $out on issue-$n."
else
  echo "The run didn't end on issue-$n, so $out isn't committed. Read the result below." >&2
  echo "Before the next run, clear it: git clean -fd .verification/issue-$n" >&2
fi

# Check Python runs: on Windows, python3 can be a Microsoft Store placeholder that only prints a hint.
py=""
for c in python3 python; do
  if "$c" -c "" >/dev/null 2>&1; then py="$c"; break; fi
done
if [ -n "$py" ]; then
  "$py" - "$out" "$(( $(date +%s) - start ))" <<'PY'
import json, sys
r = json.load(open(sys.argv[1], encoding="utf-8"))
print(f"Done in {int(sys.argv[2]) // 60}m{int(sys.argv[2]) % 60:02d}s | error: {r.get('is_error')} | "
      f"turns: {r.get('num_turns')} | cost: ${r.get('total_cost_usd') or 0:.2f}")
print(r.get("result", ""))
denied = r.get("permission_denials") or []
if denied:
    print(f"\nRefused {len(denied)} command(s). Add a rule for each one your pack needed:")
    for d in denied:
        args = d.get("tool_input") or {}
        print(f"  {d.get('tool_name')}: {args.get('command') or json.dumps(args)}")
PY
else
  echo "Saved $out"
fi
