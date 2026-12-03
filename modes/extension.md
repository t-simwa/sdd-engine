# Mode: Extension

**Authority:** CFG — installs commands/hooks/templates

## Purpose

Add, remove, enable, update or inspect extensions.

## Steps

1. Ask what to do and which extension. Bundled first-party ids: `bug`, `assess`, `git`, `github`,
   `agent-context`.
2. Before installing third-party code, read its manifest and scripts with `Read`; show the commands
   and hooks it adds, then confirm with the `question` tool.
3. Install with the bundled id, `--dev <path>`, or `--from <url>`. Report rendered commands.
4. Removing an extension preserves modified files unless `--force` is passed; report skipped files.
5. Never auto-enable hooks from an extension you have not reviewed.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd extension search "" --root .
$sdd extension add bug --root .
$sdd extension add --dev <PATH> --priority 10 --root .
$sdd extension list --root .
$sdd extension remove bug --root .
```

## Outputs

- `.specify/extensions/<id>/`, `.kilo/commands/sdd.<name>.md`, `.specify/state.json`

## Verify

- `extension list` shows it enabled; rendered command files exist; hooks reported.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.
