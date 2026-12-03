# Mode: Today

**Authority:** ART + SRC — executes the day's plan

## Purpose

Produce and execute today's task list from the active phase/week/day.

## Steps

1. Run `plan today` (optionally `--phase/--week/--day`). Read `.sdd/context/current.md`.
2. Show the tasks and the day-script time guide. Ask which tasks were actually done.
3. For each completed task, tick with hard evidence:
   `plan tick <id> --evidence "<url|path|output>" [--counter N]`.
4. If a task has no evidence, ask; use `--override --reason` only with explicit consent.
5. Run `plan close --shipped "<what exists now>" --note "<one line>"` to write the daily log and
   advance the cursor.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" today
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" tick p01-w01-t1 --evidence "https://github.com/..."
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" close --shipped "Git, Node, Python installed" --note "Setup day" 
```

## Outputs

- `.sdd/context/current.md`, `.sdd/daily/YYYY-MM-DD.md`, updated task state

## Verify

- Every completed task has an evidence entry; the cursor moved one day.

## Rules

- Ask with the `question` tool for any missing folder, phase, task or evidence.
- Hard evidence is required for completion: a URL, file path, screenshot path, or command output.
- Never rewrite plan prose without the engine's backup + `--yes` path.
- Do not claim a gate passed without running the gate command.
