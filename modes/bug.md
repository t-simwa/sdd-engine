# Mode: Bug (router)

**Authority:** ART/SRC

## Purpose

Route a bug to assess, fix or test.

## Steps

1. Ask which stage or infer: no assessment → assess; assessment but no fix → fix; fix but no
   verification → test.
2. Resolve and follow `bug-<stage>`.
3. Never fix before an assessment exists.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd hooks list --root .
```

## Outputs

- `.specify/bugs/<slug>/`

## Verify

- Final verdict is `verified`, `partial` or `failed`, with evidence.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.
