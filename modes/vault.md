# Mode: Vault Export

**Authority:** CFG — writes the Obsidian vault

## Purpose

Export plan state into the career vault structure from file 14.

## Steps

1. Run `plan vault`; report the path and files written.
2. The export is additive: it never deletes notes.
3. For Obsidian, open the vault folder once (`career-research\career`).

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" vault
```

## Outputs

- `career/00-inbox` … `11-decisions`, phase notes, daily/weekly notes

## Verify

- Vault contains `plan-index.md`, phase notes and the latest daily/weekly files.

## Rules

- Ask with the `question` tool for any missing folder, phase, task or evidence.
- Hard evidence is required for completion: a URL, file path, screenshot path, or command output.
- Never rewrite plan prose without the engine's backup + `--yes` path.
- Do not claim a gate passed without running the gate command.
