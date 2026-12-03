# Mode: Clarify

**Authority:** ART — updates the active `spec.md`

## Purpose

Reduce ambiguity with up to five targeted questions and encode the answers into the spec.

## Vendor prompt

Read `assets/commands/clarify.md` first. Follow its structure, tone and output rules, except where this
mode tells you to call the engine or ask a question. Ignore upstream `{SCRIPT}` and
`scripts/...` invocations.

## Steps

1. Resolve the active feature (`feature current`). If none, ask which feature.
2. Read `spec.md`, the requirements checklist, and the vendor prompt.
3. Identify the highest-impact ambiguities (actors, limits, errors, permissions).
4. Ask up to five questions with the `question` tool, one batch. Offer concrete options where
   possible; accept free text for numbers and policies.
5. Write the answers into a Clarifications section and update the affected requirements.
6. If the answers invalidate an assumption in `checklists/requirements.md`, mark it honestly.
7. Surface `before_clarify` / `after_clarify` hooks.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd feature current --root .
$sdd hooks event before_clarify --root .
```

## Outputs

- Updated `specs/NNN-slug/spec.md`

## Verify

- Clarifications section populated; no unresolved `[NEEDS CLARIFICATION]` in the area you covered.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.
