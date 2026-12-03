# Mode: Analyze

**Authority:** READ-ONLY — chat report only

## Purpose

Check consistency across spec, plan and tasks before implementation.

## Vendor prompt

Read `assets/commands/analyze.md` first. Follow its structure, tone and output rules, except where this
mode tells you to call the engine or ask a question. Ignore upstream `{SCRIPT}` and
`scripts/...` invocations.

## Steps

1. Resolve the active feature and require `spec.md`, `plan.md`, `tasks.md`.
2. Read the vendor prompt and build a requirement inventory (FR-/SC- IDs).
3. Report: uncovered requirements, orphan tasks, terminology drift, contradictions, missing
   acceptance criteria. Grade severity (high/medium/low).
4. Write nothing to disk. Offer remediations, but do not apply them.
5. If the user wants fixes, tell them which mode owns each fix (specify, clarify, plan, tasks).

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd feature current --root .
$sdd hooks event before_analyze --root .
```

## Outputs

- No files. A chat report is the deliverable.

## Verify

- Report lists concrete IDs and file paths, not vague concerns.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.
