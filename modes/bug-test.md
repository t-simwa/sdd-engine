# Mode: Bug Test

**Authority:** RO — writes only `.specify/bugs/<slug>/test.md`

## Purpose

Verify the reported symptom is resolved and record the verdict.

## Vendor prompt

Read `.specify/extensions/bug/commands/speckit.bug.test.md` first. Follow its structure, tone and output rules, except where this
mode tells you to call the engine or ask a question. Ignore upstream `{SCRIPT}` and
`scripts/...` invocations.

## Steps

1. Require `assessment.md` and the fix.
2. Read the vendor prompt. Re-run the assessment's reproduction and any added tests.
3. Record the exact commands and output in `test.md`.
4. Verdict: `verified` only if the named reproduction actually ran and passed; `partial` if a
   listed step was not exercised; `failed` otherwise. Never over-claim.
5. Surface the `after_bug_test` hook.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd hooks event before_bug_test --root .
```

## Outputs

- `.specify/bugs/<slug>/test.md`

## Verify

- Verdict is backed by commands and output in the report.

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
