# Mode: Upgrade

**Authority:** CFG — refreshes managed files

## Purpose

Refresh the scaffold and installed components while preserving local modifications.

## Steps

1. Ask whether to force-overwrite modified managed files. Default: no.
2. Run preflight and check first; upgrade should not be used to repair a corrupt project silently.
3. Run the upgrade call and report changed, added and preserved files.
4. Report any preserved file the user must merge manually.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd upgrade --root .
$sdd check --root .
```

## Outputs

- Updated `.specify/templates/`, `.specify/scripts/`, component manifests

## Verify

- `check` clean; preserved files listed.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.
