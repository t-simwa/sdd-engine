# Mode: Hooks

**Authority:** READ-ONLY

## Purpose

Inspect hooks registered before or after SDD steps.

## Steps

1. `hooks list` for all events, or `hooks event <event>` for one.
2. Present each hook as a prompt with its extension, command, optional flag and description.
3. Hooks are never executed automatically. If the user accepts one, run the referenced command mode
   explicitly.
4. If `optional: false`, still ask; the engine's rule overrides upstream auto-execution.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd hooks list --root .
$sdd hooks event before_implement --root .
```

## Outputs

- Chat report only

## Verify

- Every hook shown is actionable and none is executed without consent.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.
