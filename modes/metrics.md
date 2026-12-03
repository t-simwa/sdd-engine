# Mode: Metrics

**Authority:** ART

## Purpose

Record or inspect the twelve plan metrics.

## Steps

1. Ask which metric and the value (numbers, plus currency/unit if relevant).
2. Run `plan metrics --set "<name>" --value N --note "<unit/context>"`.
3. To inspect, run `plan metrics` and show the latest value per name.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" metrics
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" metrics --set "Monthly income" --value 150000 --note "KES" 
```

## Outputs

- `.sdd/state.json` metrics entries

## Verify

- New entry appears in `plan metrics` and in the monthly/weekly notes.

## Rules

- Ask with the `question` tool for any missing folder, phase, task or evidence.
- Hard evidence is required for completion: a URL, file path, screenshot path, or command output.
- Never rewrite plan prose without the engine's backup + `--yes` path.
- Do not claim a gate passed without running the gate command.
