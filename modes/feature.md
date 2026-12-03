# Mode: Feature

**Authority:** ART — creates or switches the active feature

## Purpose

List features, create one, or switch the active pointer.

## Steps

1. Ask which action: list, new, or switch.
2. list: run the list call and show name, directory, artifacts.
3. new: ask for the description if missing; run `feature new`.
4. switch: ask which feature; run `feature switch <name-or-path>`.
5. Report the active feature and its directory.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd feature list --root .
$sdd feature new "{{DESCRIPTION}}" --root .
$sdd feature switch <NAME> --root .
```

## Outputs

- `specs/NNN-slug/` and `.specify/feature.json` for new/switch

## Verify

- `feature current` matches the intended feature; the directory exists.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.
