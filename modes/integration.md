# Mode: Integration

**Authority:** CFG — agent integration marker

## Purpose

Install, switch, upgrade or remove the coding-agent integration entry.

## Steps

1. Run `integration status` first.
2. For this environment the integration key is `kilocode`; it has no CLI dispatch, so workflow
   `command` steps are queued to chat.
3. install/upgrade re-renders extension commands; uninstall removes them but keeps the engine.
4. Report the default integration and installed keys.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd integration status --root .
$sdd integration install kilocode --root .
$sdd integration upgrade kilocode --root .
$sdd integration uninstall kilocode --root .
```

## Outputs

- `.specify/state.json` integration block, `.kilo/commands/`

## Verify

- `integration status` matches the intended key.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.
