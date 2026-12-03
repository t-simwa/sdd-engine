# Mode: Plan Import

**Authority:** CFG — refreshes the model, preserves progress

## Purpose

Re-parse plan documents after edits or gap-closure updates.

## Steps

1. Ask which plan folder.
2. Warn that import re-parses docs; task completion state is preserved by task id.
3. Run `plan import` and report changed counts.
4. If ids changed because a week was renamed, show the diff and ask before ticking anything.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" import
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" status
```

## Outputs

- `.sdd/plan.json` refreshed; `.sdd/state.json` task records preserved

## Verify

- Phase/week/task counts match the documents; no completed task is lost.

## Rules

- Ask with the `question` tool for any missing folder, phase, task or evidence.
- Hard evidence is required for completion: a URL, file path, screenshot path, or command output.
- Never rewrite plan prose without the engine's backup + `--yes` path.
- Do not claim a gate passed without running the gate command.
