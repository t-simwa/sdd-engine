# Mode: Bug Assess

**Authority:** ART — writes `.specify/bugs/<slug>/assessment.md`

## Purpose

Triage a bug report against the codebase and propose a remediation without editing source.

## Vendor prompt

Read `.specify/extensions/bug/commands/speckit.bug.assess.md` first. Follow its structure, tone and output rules, except where this
mode tells you to call the engine or ask a question. Ignore upstream `{SCRIPT}` and
`scripts/...` invocations.

## Steps

1. Require the bug report. If it was not supplied, ask for pasted text or a URL.
2. Normalise the slug to lowercase kebab-case. If none was supplied, derive one from the symptom
   and confirm it with the `question` tool.
3. Create `.specify/bugs/<slug>/`. If `assessment.md` exists, ask before overwriting.
4. Read the vendor prompt. Judge whether the report is a real bug, locate suspected code paths,
   define a reproduction, and propose a minimal remediation.
5. Write `assessment.md`. Do not modify source code.
6. Surface `before_bug_assess` / `after_bug_assess` hooks.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd extension list --root .
$sdd hooks event before_bug_assess --root .
```

## Outputs

- `.specify/bugs/<slug>/assessment.md`

## Verify

- Assessment names concrete files and a runnable reproduction.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

## Preconditions

The `bug` extension must be installed:

```powershell
python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py" extension list --root .
```

If `bug` is absent, install it with `extension add bug` before continuing.
