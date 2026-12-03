# Mode: Bug Fix

**Authority:** SRC — edits source, writes `.specify/bugs/<slug>/fix.md`

## Purpose

Apply the assessed remediation and record exactly what changed.

## Vendor prompt

Read `.specify/extensions/bug/commands/speckit.bug.fix.md` first. Follow its structure, tone and output rules, except where this
mode tells you to call the engine or ask a question. Ignore upstream `{SCRIPT}` and
`scripts/...` invocations.

## Steps

1. Require `assessment.md`; ask for the slug if missing.
2. Read the vendor prompt and the assessment's proposed remediation.
3. Edit only the files the assessment names. If new evidence forces wider scope, log it under
   "Deviations from Assessment".
4. Add or update a regression test when the assessment calls for it.
5. Write `fix.md` with the changed files, the rationale, and deviations.
6. Surface the `after_bug_fix` hook.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd hooks event before_bug_fix --root .
```

## Outputs

- Source changes and `.specify/bugs/<slug>/fix.md`

## Verify

- Diff matches the assessment or deviations are documented.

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
