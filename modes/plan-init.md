# Mode: Plan Init

**Authority:** CFG — creates `.sdd/` inside a plan folder

## Purpose

Import an existing long-horizon plan folder into an executable workspace.

## Steps

1. Ask which plan folder (default example: `route-a-plan-2026`) and confirm the vault path
   (`career-research\career`).
2. Run `plan init`. Report phases, weeks, tasks, checkboxes, portfolio projects, and metrics found.
3. Do not start executing tasks in this mode; end with `plan-status` and `today` as the next step.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" init --vault "$env:SDD_PLANS\career"
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" status
```

## Outputs

- `<plan>\.sdd\plan.json`, `.sdd/state.json`

## Verify

- `status` shows 12 phases and a cursor; `plan.json` lists every week and task.

## Rules

- Ask with the `question` tool for any missing folder, phase, task or evidence.
- Hard evidence is required for completion: a URL, file path, screenshot path, or command output.
- Never rewrite plan prose without the engine's backup + `--yes` path.
- Do not claim a gate passed without running the gate command.
