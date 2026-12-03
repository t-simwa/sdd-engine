# Mode: Checklist

**Authority:** ART — writes a custom checklist under `checklists/`

## Purpose

Generate requirements-quality checks for a feature area.

## Vendor prompt

Read `assets/commands/checklist.md` first. Follow its structure, tone and output rules, except where this
mode tells you to call the engine or ask a question. Ignore upstream `{SCRIPT}` and
`scripts/...` invocations.

## Steps

1. Resolve the active feature and read spec/plan.
2. If no focus was supplied, ask whether to do a broad pass or target an area.
3. Read the vendor prompt and write `specs/NNN-slug/checklists/<domain>.md`.
4. Items test requirement completeness, clarity and consistency, not code completion.
5. Custom checklists are reviewer-owned: never tick an item on the user's behalf.
6. Do not modify `checklists/requirements.md` (that belongs to specify/clarify).

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd feature current --root .
$sdd hooks event before_checklist --root .
```

## Outputs

- `specs/NNN-slug/checklists/<domain>.md`

## Verify

- New file exists with unticked items and a stated scope.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.
