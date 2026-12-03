# Mode: Plan Status

**Authority:** READ-ONLY

## Purpose

Show phase progress, cursor, gate decisions, metrics and projects.

## Steps

1. Run `plan status`.
2. Report: current phase/week/day, tasks done per phase, gate decisions, evidence count, portfolio.
3. Name the next action: `today` if a phase is active, `gate` if the phase is complete.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" status
```

## Outputs

- Chat report only

## Verify

- Numbers match `.sdd/state.json`; no files changed.

## Rules

- Ask with the `question` tool for any missing folder, phase, task or evidence.
- Hard evidence is required for completion: a URL, file path, screenshot path, or command output.
- Never rewrite plan prose without the engine's backup + `--yes` path.
- Do not claim a gate passed without running the gate command.
