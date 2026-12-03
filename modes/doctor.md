# Mode: Doctor

**Authority:** READ-ONLY diagnostics

## Purpose

Check engine/project integrity and show configuration surface.

## Steps

1. Run preflight, check and doctor.
2. Report assets presence, missing templates, broken component directories, missing rendered commands,
   hooks referencing missing extensions, and catalog sources.
3. Recommend the owning mode for each problem. Do not repair without asking.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd preflight --root .
$sdd check --root .
$sdd doctor --root .
```

## Outputs

- Chat report only

## Verify

- Every reported problem is actionable and names a mode or command.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.
