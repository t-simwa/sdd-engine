# Mode: Assess Research

**Authority:** ART — writes inside `.specify/assessments/<slug>/`

## Purpose

Gather evidence for and against the idea.

## Vendor prompt

Read `.specify/extensions/assess/commands/speckit.assess.research.md` first. Follow its structure, tone and output rules, except where this
mode tells you to call the engine or ask a question. Ignore upstream `{SCRIPT}` and
`scripts/...` invocations.

## Steps

1. Require intake (or ask for the idea and run intake first).
2. Read the vendor prompt.
3. Gather evidence with sources; include evidence against. Mark unsourced claims `ASSUMPTION`.
4. Write `research.md` with confidence tags.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd extension list --root .
```

## Outputs

- `.specify/assessments/<slug>/research.md`

## Verify

- Every material claim has a source or an explicit assumption tag.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

## Preconditions

The `assess` extension must be installed (`extension list`; install with `extension add assess`).
