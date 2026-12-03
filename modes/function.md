# Mode: Function

**Authority:** CFG — expression helper functions

## Purpose

Install or remove Python helper functions used by workflow expressions.

## Steps

1. Read the function file first; it executes inside the engine process when trusted.
2. Install with `function add <file>`; list/remove with the same group.
3. Functions are only loaded when a run is executed with trust; do not enable trust silently.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd function add <FILE> --root .
$sdd function list --root .
$sdd function remove <ID> --root .
```

## Outputs

- `.specify/functions/<id>/function.py` and state record

## Verify

- `function list` shows it; removal cleans the record.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.
