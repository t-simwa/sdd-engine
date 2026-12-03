# Mode: Artifact

**Authority:** READ-ONLY — JSON inventory

## Purpose

List every command, template, script and hook with provenance.

## Steps

1. `artifact list` for the full inventory; `artifact info <name>` for one; `artifact lookup <id>`
   for manifest resolution.
2. Report id, kind, description, and the stack (layer, sourceId, strategy, path).
3. Use this when a command looks wrong: identify the winning layer before editing anything.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd artifact list --root .
$sdd artifact info command:speckit.specify --root .
$sdd artifact lookup <LOOKUP_ID> --root .
```

## Outputs

- Chat report; no writes

## Verify

- Stack shows a concrete winning source path.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.
