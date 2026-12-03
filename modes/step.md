# Mode: Step

**Authority:** CFG — custom workflow step packages

## Purpose

Inspect built-in step types and install custom step packages.

## Steps

1. Show `step types` when asked what is available.
2. Installing a custom step copies code. Read `step.py` first and explain that running it requires
   `--trust`.
3. Install with `step add --dev <dir>`; list/remove with the same group.
4. Never run a workflow with `--trust` unless the user approved that custom step.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd step types --root .
$sdd step add --dev <PATH> --root .
$sdd step list --root .
$sdd step remove <ID> --root .
```

## Outputs

- `.specify/steps/<id>/` and state record

## Verify

- `step list` shows it; the workflow run refuses it without `--trust`.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.
