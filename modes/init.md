# Mode: Init

**Authority:** CFG — scaffolds a project

## Purpose

Create `.specify/`, templates, scripts, the default workflow, and the Kilo integration marker.

## Steps

1. Determine the target directory. Ask if it is ambiguous.
2. Ask which script variant to install (`ps` for PowerShell 5.1, `py`, or `sh`) and whether to work
   offline. Default: `ps`, network allowed.
3. Run the engine init call. If the directory already has `.specify/`, confirm before using `--force`.
4. Report created files and the next mode (`constitution`).

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd init . --here --script ps --agent kilocode --root .
$sdd status --root .
```

## Outputs

- `.specify/` tree, `.specify/memory/constitution.md`, `.specify/state.json`, the `speckit` workflow

## Verify

- `status` shows the workflow installed and no active feature; `check` is clean.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.
