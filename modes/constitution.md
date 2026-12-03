# Mode: Constitution

**Authority:** ART — writes `.specify/memory/constitution.md`

## Purpose

Establish or amend the project principles every later phase is checked against.

## Vendor prompt

Read `assets/commands/constitution.md` first. Follow its structure, tone and output rules, except where this
mode tells you to call the engine or ask a question. Ignore upstream `{SCRIPT}` and
`scripts/...` invocations.

## Steps

1. If principles were supplied in the arguments, use them. Otherwise ask with the `question` tool:
   which 4-6 principles matter (testing, error handling, dependency policy, security, compatibility)?
2. Read the vendor prompt and the current constitution if one exists.
3. Write `.specify/memory/constitution.md` with numbered Core Principles and a Governance section
   stating how amendments are made.
4. Produce the Sync Impact Report in chat: what changed and which later phases it affects.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd hooks event before_constitution --root .
$sdd template resolve constitution-template --root .
```

## Outputs

- `.specify/memory/constitution.md`

## Verify

- File exists, contains your principles, and a later `plan.md` can cite them.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.
