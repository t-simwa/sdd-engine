# Mode: Preset

**Authority:** CFG — layered template/command overrides

## Purpose

Install or inspect presets that change how existing commands and templates work.

## Steps

1. Ask which preset. Bundled: `lean`, `constitution-sync`.
2. Explain the effect before installing: which files it replaces/appends/wraps, and at what priority
   (lower number wins).
3. Install and verify with `preset resolve <name>`; report the winning stack.
4. Remove with `preset remove`; a project override still outranks any preset.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd preset add lean --root .
$sdd preset list --root .
$sdd preset resolve spec-template --root .
$sdd preset remove lean --root .
```

## Outputs

- `.specify/presets/<id>/`, state record

## Verify

- `preset resolve` shows the expected layer winning.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.
