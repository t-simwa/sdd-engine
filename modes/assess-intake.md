# Mode: Assess Intake

**Authority:** ART — writes inside `.specify/assessments/<slug>/`

## Purpose

Capture an idea into a structured assessment directory.

## Vendor prompt

Read `.specify/extensions/assess/commands/speckit.assess.intake.md` first. Follow its structure, tone and output rules, except where this
mode tells you to call the engine or ask a question. Ignore upstream `{SCRIPT}` and
`scripts/...` invocations.

## Steps

1. Require the idea text. Ask if missing.
2. Normalise and confirm the slug.
3. Read the vendor prompt and create `.specify/assessments/<slug>/intake.md`: the claim, the source,
   the audience, and what would count as success.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd extension list --root .
```

## Outputs

- `.specify/assessments/<slug>/intake.md`

## Verify

- The claim is testable and the slug is reused by later stages.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

## Preconditions

The `assess` extension must be installed (`extension list`; install with `extension add assess`).
