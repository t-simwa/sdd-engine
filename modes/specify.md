# Mode: Specify

**Authority:** ART — writes `specs/NNN-slug/spec.md` and the requirements checklist

## Purpose

Turn a natural-language description into a reviewable feature specification.

## Vendor prompt

Read `assets/commands/specify.md` first. Follow its structure, tone and output rules, except where this
mode tells you to call the engine or ask a question. Ignore upstream `{SCRIPT}` and
`scripts/...` invocations.

## Steps

1. Use the description supplied in the arguments. If empty, ask for it with the `question` tool.
2. Run the engine `feature new` call. It allocates `specs/NNN-slug/`, writes `spec.md` from the
   composed template, creates `checklists/requirements.md`, and records the active feature.
3. Read the vendor prompt. Fill `spec.md` from the description: prioritized user stories, edge
   cases, functional requirements with FR- IDs, key entities, measurable success criteria,
   assumptions. Mark unknowns as `[NEEDS CLARIFICATION: ...]` instead of inventing facts.
4. Review `checklists/requirements.md`; mark only what is genuinely satisfied.
5. Do not create a second feature in this run.
6. Surface the `after_specify` hooks.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd feature new "{{DESCRIPTION}}" --root .
$sdd template resolve spec-template --root .
$sdd hooks event before_specify --root .
```

## Outputs

- `specs/NNN-slug/spec.md`
- `specs/NNN-slug/checklists/requirements.md`
- `.specify/feature.json`

## Verify

- `feature list` shows the new directory; `spec.md` has no unfilled placeholder headings.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.
