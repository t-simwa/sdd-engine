# Mode: Tasks

**Authority:** ART — writes `tasks.md`

## Purpose

Break the plan into a dependency-ordered, phased task list.

## Vendor prompt

Read `assets/commands/tasks.md` first. Follow its structure, tone and output rules, except where this
mode tells you to call the engine or ask a question. Ignore upstream `{SCRIPT}` and
`scripts/...` invocations.

## Steps

1. Resolve the active feature; require `plan.md`.
2. Read spec, plan, design docs and the vendor prompt.
3. Write `tasks.md` with Setup, Foundational, one phase per user story in priority order, and
   Polish. Use stable task IDs (`T001`), file paths, and `[P]` markers for parallel-safe tasks.
4. Tasks must be verifiable units, not "build the app".
5. Surface the `after_tasks` hooks.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd feature current --root .
$sdd hooks event before_tasks --root .
```

## Outputs

- `specs/NNN-slug/tasks.md`

## Verify

- Every phase ends with something the user can run or observe.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.
