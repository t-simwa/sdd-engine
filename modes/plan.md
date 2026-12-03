# Mode: Plan

**Authority:** ART — writes `plan.md` and design docs

## Purpose

Produce the technical implementation plan from the spec and the live constitution.

## Vendor prompt

Read `assets/commands/plan.md` first. Follow its structure, tone and output rules, except where this
mode tells you to call the engine or ask a question. Ignore upstream `{SCRIPT}` and
`scripts/...` invocations.

## Steps

1. Resolve the active feature. If missing, ask or run `specify` first.
2. Ask for the stack and constraints if they were not supplied: language/runtime, dependencies,
   storage, entry points, testing, compatibility constraints.
3. Read `spec.md`, `.specify/memory/constitution.md`, the plan template, and the vendor prompt.
4. Write `plan.md`: Summary, Technical Context, Constitution Check (quote the real principles),
   Project Structure (concrete paths), and Complexity Tracking for any deviation.
5. Create only the design docs the plan needs: `research.md`, `data-model.md`, `contracts/`,
   `quickstart.md`. Do not invent APIs the spec does not imply.
6. Surface `before_plan` / `after_plan` hooks.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd feature current --root .
$sdd template resolve plan-template --root .
$sdd hooks event before_plan --root .
```

## Outputs

- `specs/NNN-slug/plan.md` plus any design docs

## Verify

- Constitution Check names real principles; another developer could build the same design.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.
