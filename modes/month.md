# Mode: Monthly Checkpoint

**Authority:** ART

## Purpose

Summarise the phase, metrics and decisions for the month.

## Steps

1. Run `plan month`.
2. Show phase progress, gate criteria, metric snapshot and any overrides.
3. Ask whether to refresh the vault and which decisions to record.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" month
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" vault
```

## Outputs

- `.sdd/months/phase-NN-mNN.md`

## Verify

- Monthly note exists and matches current progress.

## Rules

- Ask with the `question` tool for any missing folder, phase, task or evidence.
- Hard evidence is required for completion: a URL, file path, screenshot path, or command output.
- Never rewrite plan prose without the engine's backup + `--yes` path.
- Do not claim a gate passed without running the gate command.
