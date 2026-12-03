# Mode: Auth

**Authority:** CFG — credentials for private catalogs

## Purpose

Inspect credential coverage and test a host.

## Steps

1. Explain the precedence: `~/.specify/auth.json` first, then
   `~/.config/kilo/sdd-engine/auth.json`. Host-scoped entries only.
2. Use `auth list` to show providers/hosts; `auth test <host>` to confirm a matching entry.
3. Never print token values, never write credentials into the project, never ask the user to paste a
   token into chat. Tell them to edit the file themselves.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd auth list --root .
$sdd auth test api.github.com --root .
```

## Outputs

- No project writes; report only whether credentials exist

## Verify

- `has_credentials` matches the expected host coverage.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.
