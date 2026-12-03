# Mode: Converge

**Authority:** ART — append-only write to `tasks.md`

## Purpose

Assess what was actually built and append remaining work as new tasks.

## Vendor prompt

Read `assets/commands/converge.md` first. Follow its structure, tone and output rules, except where this
mode tells you to call the engine or ask a question. Ignore upstream `{SCRIPT}` and
`scripts/...` invocations.

## Steps

1. Resolve the active feature and require spec/plan/tasks.
2. Read the vendor prompt. Compare the codebase against the artifacts.
3. Report severity-graded findings first.
4. If gaps exist, append exactly one `## Phase N: Convergence` section to `tasks.md`. Never edit,
   reorder, renumber or delete existing tasks; never edit code.
5. If no gaps exist, leave `tasks.md` byte-identical and report `Converged`.
6. Run the project's tests before declaring success; Converged means artifact coverage, not proven
   behaviour. State that distinction in the report.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd feature current --root .
$sdd hooks event before_converge --root .
```

## Outputs

- `tasks.md` (appended tasks) or unchanged

## Verify

- Appended task count drops each pass; final pass appends nothing.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.
