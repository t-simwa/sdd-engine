# Mode: Portfolio

**Authority:** CFG — initialises production systems

## Purpose

Track F1–F5 systems and start each as its own SDD project.

## Steps

1. Run `plan portfolio list` and show status/repo.
2. To start one: ask for the target path (default `D:\Projects\<slug>`) and confirm explicitly.
3. Only after confirmation run `plan portfolio init --project F1 --path <path> --yes`.
4. Then open that project and run `constitution`, `specify`, `plan`, `tasks`, `implement` with
   gates between phases.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" portfolio list
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" portfolio init --project F1 --path "D:\Projects\mcp-manifest" --yes
```

## Outputs

- New SDD project at the chosen path; `.sdd` records the repo link

## Verify

- `portfolio list` shows the repo; the target contains `.specify/`.

## Rules

- Ask with the `question` tool for any missing folder, phase, task or evidence.
- Hard evidence is required for completion: a URL, file path, screenshot path, or command output.
- Never rewrite plan prose without the engine's backup + `--yes` path.
- Do not claim a gate passed without running the gate command.
