# Mode: Plan Documents

**Authority:** CFG — writes with backups

## Purpose

Sync checkboxes, append a progress block, regenerate TXT/PDF.

## Steps

1. Explain that `sync` changes plan Markdown and always writes a backup under `.sdd/backups/`.
2. Ask for explicit confirmation before running with `--yes`.
3. `doc render` regenerates `.txt` and `.pdf` (reportlab) from the Markdown source.
4. `doc log` appends a dated entry to the engine log (not the plan prose).
5. Never rewrite prose wholesale; use `doc log` or edit manually.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" doc sync --phase 1 --yes
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" doc render --phase 1
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" doc log --text "<entry>" 
```

## Outputs

- Backups, updated markdown, regenerated `.txt`/`.pdf`

## Verify

- Backup path reported; PDF opens and contains the phase content.

## Rules

- Ask with the `question` tool for any missing folder, phase, task or evidence.
- Hard evidence is required for completion: a URL, file path, screenshot path, or command output.
- Never rewrite plan prose without the engine's backup + `--yes` path.
- Do not claim a gate passed without running the gate command.
