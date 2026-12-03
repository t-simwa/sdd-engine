# Mode: Uninstall

**Authority:** CFG — removes engine state and components

## Purpose

Remove the engine scaffold from a project, keeping specs by default.

## Steps

1. Ask exactly what to remove: components only (default), components plus rendered commands, or
   everything including `specs/`. Use `multiple: false` with explicit options.
2. Confirm once more before deleting `specs/`.
3. Run the uninstall call with the chosen flags.
4. Report removed paths and remaining residue (`.specify/`, `.kilo/commands`, overlays, runs).
5. Never delete a project's source code or git history.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd uninstall --root . --remove-commands
$sdd uninstall --root . --remove-commands --remove-specs
```

## Outputs

- Removed `.specify/` and component files; optional `specs/`

## Verify

- Directory listing shows only intended removals; specs kept unless explicitly approved.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.
