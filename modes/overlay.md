# Mode: Overlay

**Authority:** CFG — patches an installed workflow

## Purpose

Add, list, enable, disable, reprioritise or remove workflow overlays.

## Steps

1. Ask for the overlay file when adding. Validate `id`, `extends`, `edits`.
2. Show which step ids the edit anchors on; confirm they exist in the base workflow.
3. Add with the engine; verify with `workflow resolve <workflow>`.
4. Lower priority wins; explain that before changing priorities.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd workflow overlay list --root .
$sdd workflow overlay add <FILE> --root .
$sdd workflow overlay set-priority add-lint 5 --root .
$sdd workflow overlay remove add-lint --root .
$sdd workflow resolve <WORKFLOW> --root .
```

## Outputs

- `.specify/workflows/overlays/<id>/overlay.yml`, state record

## Verify

- `workflow resolve` lists the overlay's steps or the base steps after removal.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.
