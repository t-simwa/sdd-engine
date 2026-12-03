# Mode: Close Day

**Authority:** ART — writes the daily log

## Purpose

Close the current day without re-planning it.

## Steps

1. Ask for one line of shipped evidence and an optional note.
2. Run `plan close`; report completed vs pending and the next cursor day.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" close --shipped "<shipped>" --note "<note>" 
```

## Outputs

- `.sdd/daily/YYYY-MM-DD.md`

## Verify

- Daily note exists and lists completed/pending tasks.

## Rules

- Ask with the `question` tool for any missing folder, phase, task or evidence.
- Hard evidence is required for completion: a URL, file path, screenshot path, or command output.
- Never rewrite plan prose without the engine's backup + `--yes` path.
- Do not claim a gate passed without running the gate command.
