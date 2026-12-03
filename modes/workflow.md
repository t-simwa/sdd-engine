# Mode: Workflow

**Authority:** CFG — runs and inspects workflows

## Purpose

Run YAML automation with gates and agent steps, resume paused runs, and inspect state.

## Steps

1. Ask which action: list, info, search, add, run, resume, status, remove.
2. Before `run`, show `workflow info` and the definition; run with `--dry-run` first when shell steps
   exist, then ask and re-run with `--approve`.
3. Exit 5 = approval needed; show `shell_steps` and ask.
4. Exit 3 = gate paused; ask the gate question with the `question` tool, then resume with
   `--input <verdict_input or choice>=<answer>`.
5. Exit 4 = pending agent step. Perform the step in chat using the printed `mode`, then resume with
   `--complete-step <step> --output "<summary>"`.
6. Never pass `--trust` without explicit approval for custom steps.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd workflow list --root .
$sdd workflow info speckit --root .
$sdd workflow run speckit --input spec="<DESCRIPTION>" --root .
$sdd workflow status <RUN_ID> --root .
$sdd workflow resume <RUN_ID> --input <KEY>=<VALUE> --approve --root .
```

## Outputs

- `.specify/runs/<run-id>.json`, workflow artifacts

## Verify

- Final `status` is `completed`; every step has a terminal status.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.
