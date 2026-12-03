# Mode: Implement

**Authority:** SRC — edits code and `tasks.md` checkboxes

## Purpose

Execute `tasks.md` in dependency order, respecting phases and parallel markers.

## Vendor prompt

Read `assets/commands/implement.md` first. Follow its structure, tone and output rules, except where this
mode tells you to call the engine or ask a question. Ignore upstream `{SCRIPT}` and
`scripts/...` invocations.

## Steps

1. Resolve the active feature and require `tasks.md`.
2. Count checklist state: read `checklists/*.md`, report checked/unchecked counts, and ask before
   proceeding if any are unchecked. Never modify checklist markers.
3. If arguments scope the work (for example "only Setup"), honor that scope.
4. Execute tasks phase by phase. Mark a task complete only after its verification step passes.
5. Update only task checkboxes in `tasks.md`; do not rewrite task text.
6. Run the project's tests or the task's verification command; report exact output.
7. Surface the `before_implement` / `after_implement` hooks.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd feature current --root .
$sdd hooks event before_implement --root .
```

## Outputs

- Source changes, updated `tasks.md` checkboxes

## Verify

- Each completed task has evidence (command + output). Unrelated files untouched.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.
