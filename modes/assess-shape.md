# Mode: Assess Shape

**Authority:** ART — writes inside `.specify/assessments/<slug>/`

## Purpose

Compare concept-level options and trade-offs.

## Vendor prompt

Read `.specify/extensions/assess/commands/speckit.assess.shape.md` first. Follow its structure, tone and output rules, except where this
mode tells you to call the engine or ask a question. Ignore upstream `{SCRIPT}` and
`scripts/...` invocations.

## Steps

1. Require `problem.md`.
2. Read the vendor prompt.
3. Write `concept.md` with at least two real options, including a "do less" option, plus appetite and
   a recommendation. Stay at concept level: no architecture, APIs or tasks.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd extension list --root .
```

## Outputs

- `.specify/assessments/<slug>/concept.md`

## Verify

- At least two distinct options; recommendation justified.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

## Preconditions

The `assess` extension must be installed (`extension list`; install with `extension add assess`).
