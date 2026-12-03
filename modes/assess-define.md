# Mode: Assess Define

**Authority:** ART — writes inside `.specify/assessments/<slug>/`

## Purpose

Define users, problem, goals, non-goals, metrics, cost of inaction.

## Vendor prompt

Read `.specify/extensions/assess/commands/speckit.assess.define.md` first. Follow its structure, tone and output rules, except where this
mode tells you to call the engine or ask a question. Ignore upstream `{SCRIPT}` and
`scripts/...` invocations.

## Steps

1. Read problem.md if it exists, plus intake/research.
2. Ask for any missing metric values (numbers and dates, not adjectives).
3. Write `problem.md` with measurable goals and explicit non-goals.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd extension list --root .
```

## Outputs

- `.specify/assessments/<slug>/problem.md`

## Verify

- Goals are falsifiable and non-goals are stated.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

## Preconditions

The `assess` extension must be installed (`extension list`; install with `extension add assess`).
