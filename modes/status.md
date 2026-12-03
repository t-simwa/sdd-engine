# Mode: Status

**Authority:** READ-ONLY

## Purpose

Report project state: active feature, installed components, runs, and integrity.

## Steps

1. Collect state with the calls below.
2. Report: project root, active feature, installed extensions/presets/workflows/bundles, recent runs,
   and any integrity problems.
3. If `check` reports problems, name the owning mode (upgrade, extension, feature) instead of fixing
   them here.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd status --root .
$sdd check --root .
$sdd feature current --root .
$sdd workflow status --root .
```

## Outputs

- Chat report only

## Verify

- Report matches `status`/`check` output; problems are named, not guessed.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.
