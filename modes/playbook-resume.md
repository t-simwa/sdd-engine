# Mode: Playbook Resume

**Authority:** CFG — updates existing playbook state only.

## Purpose

Resume an in-progress playbook, show progress, and continue from the current stage.

## Steps

1. Ask for the playbook id if multiple exist; run `playbook status`.
2. Report each stage and its status (pending/active/passed/done), plus evidence.
3. If the active stage gate is passed, run `playbook next` and continue with the next stage.
4. Otherwise execute the active stage's modes and collect gate evidence.
5. If the user wants to change playbook, start a new one instead of mutating this state.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd playbook status
$sdd playbook gate <id> --evidence "<proof>"
$sdd playbook next <id>
```

## Outputs

- Updated playbook state

## Verify

- `playbook status` reflects the new stage; no stage was skipped.

## Rules

- Do not fabricate evidence; ask for it.
- A rejected gate is a legitimate outcome; record the decision.
