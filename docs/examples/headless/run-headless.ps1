# Run /deliver-item headless on one issue, and keep its run.json as evidence.
# Windows PowerShell 5.1 (and ISE) or PowerShell 7. Run it from your island-hopper fork:
#   powershell -ExecutionPolicy Bypass -File ..\apm-marketplace\packages\<github-user>-delivery-pack\scripts\run-headless.ps1 <issue-number>
param([Parameter(Mandatory)][int]$IssueNumber)

# A file the pack didn't make stops the run: it asks what to do with it, and nobody is there to answer.
$dirty = git status --porcelain
if ($dirty) {
    Write-Host "The working tree isn't clean. Commit, stash or delete these first:" -ForegroundColor Yellow
    git status --short
    exit 1
}

# The real claude program, not npm's .ps1 shim: Start-Process can't run a .ps1.
$claude = (Get-Command claude -CommandType Application -ErrorAction Stop | Select-Object -First 1).Source

# Deliberately too little: your pack needs more than reading, editing and git. Run it, read what it was
# refused (printed at the end), and add a rule for each command your pack needed. Nothing more.
# On Windows the agent runs commands through its PowerShell tool, which Bash(...) rules don't cover.
$tools = 'Read Glob Grep Edit Write Bash(git *) PowerShell(git *) PowerShell(gh issue view *) PowerShell(Test-Path *)'
$argLine = ('-p "/deliver-item {0}" --output-format json --allowedTools "{1}" ' +
            '--permission-mode acceptEdits --max-turns 80 --max-budget-usd 5') -f $IssueNumber, $tools

# Write outside the repo while the run goes on, so the pack finds a clean tree. Start-Process saves the
# output byte for byte: in PowerShell 5.1, > would write UTF-16, which the checkpoint can't read.
$tmpOut = Join-Path ([IO.Path]::GetTempPath()) "headless-$IssueNumber-$PID.json"
$tmpErr = "$tmpOut.stderr.txt"

Write-Host "Running /deliver-item $IssueNumber headless..." -ForegroundColor Cyan
$start = Get-Date
$proc = Start-Process $claude -ArgumentList $argLine -NoNewWindow -PassThru `
          -RedirectStandardOutput $tmpOut -RedirectStandardError $tmpErr
while (-not $proc.HasExited) {
    Write-Host ("  still running... {0:mm\:ss}" -f ((Get-Date) - $start))
    Start-Sleep -Seconds 15
}
$proc.WaitForExit()

if (-not (Test-Path $tmpOut) -or (Get-Item $tmpOut).Length -eq 0) {
    Write-Host "claude wrote no output. Is it signed in? Try: claude auth status" -ForegroundColor Red
    if (Test-Path $tmpErr) { Get-Content $tmpErr }
    exit 1
}
if ((Get-Item $tmpErr).Length -gt 0) { Write-Host "claude's stderr is in $tmpErr" -ForegroundColor Yellow }
else { Remove-Item $tmpErr }

$outDir = ".verification\issue-$IssueNumber"
$outFile = Join-Path $outDir 'run.json'
New-Item -ItemType Directory -Force $outDir | Out-Null
Move-Item $tmpOut $outFile -Force

# Commit run.json on the run's branch, after the pack's own commits.
if ((git branch --show-current) -eq "issue-$IssueNumber") {
    git add $outFile
    git commit -q -m "Add run.json from the headless run of #$IssueNumber"
    Write-Host "Committed $outFile on issue-$IssueNumber."
} else {
    Write-Host "The run didn't end on issue-$IssueNumber, so $outFile isn't committed. Read the result below." -ForegroundColor Yellow
    Write-Host "Before the next run, clear it: git clean -fd .verification/issue-$IssueNumber" -ForegroundColor Yellow
}

$r = Get-Content $outFile -Raw | ConvertFrom-Json
$colour = if ($r.is_error) { 'Red' } else { 'Green' }
Write-Host ''
Write-Host ("Done in {0:mm\:ss} | error: {1} | turns: {2} | cost: `${3:N2}" -f `
    ((Get-Date) - $start), $r.is_error, $r.num_turns, $r.total_cost_usd) -ForegroundColor $colour
Write-Host $r.result

$denied = @($r.permission_denials | Where-Object { $_ })
if ($denied.Count) {
    Write-Host ''
    Write-Host "Refused $($denied.Count) command(s). Add a rule for each one your pack needed:" -ForegroundColor Yellow
    foreach ($d in $denied) {
        $what = if ($d.tool_input.command) { $d.tool_input.command } else { $d.tool_input | ConvertTo-Json -Compress }
        Write-Host "  $($d.tool_name): $what"
    }
}
