# Mode: Weekly Review

**Authority:** ART — writes the weekly note

## Purpose

Review the week, record metrics, and set next week's focus.

## Steps

1. Run `plan week` and show completed/pending/evidence.
2. Ask the four review questions from file 14 (shipped, numbers, learning, constraint).
3. Set each metric the user reported: `plan metrics --set "<name>" --value N`.
4. Append the review text with `plan doc log --text "..."`; export the vault if asked.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" week
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" metrics --set "Monthly income" --value 0
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" doc log --text "<review>"
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" vault
```

## Outputs

- `.sdd/weeks/phase-NN-wNN.md`, metrics entries, vault weekly note

## Verify

- Weekly note exists; metrics updated; next week's tasks identified.

## Rules

- Ask with the `question` tool for any missing folder, phase, task or evidence.
- Hard evidence is required for completion: a URL, file path, screenshot path, or command output.
- Never rewrite plan prose without the engine's backup + `--yes` path.
- Do not claim a gate passed without running the gate command.
