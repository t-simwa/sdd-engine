# Mode: Template

**Authority:** READ-ONLY

## Purpose

Resolve the composed template and show the layer stack.

## Steps

1. Ask which template (constitution-template, spec-template, plan-template, tasks-template,
   checklist-template) or list them.
2. Resolve and report the winning layer per contribution: project override, preset, extension, core.
3. Explain how to change it: project override for one repo, preset for reuse.
4. `--raw` prints the content; otherwise the JSON includes layer provenance.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd template list --root .
$sdd template resolve spec-template --root .
$sdd template resolve spec-template --raw --root .
```

## Outputs

- Chat report; no writes

## Verify

- Layer stack reflects installed presets/overrides.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.
