# Mode: Gate Review

**Authority:** ART — writes a gate report

## Purpose

Evaluate a phase against its gate criteria and evidence, then record the decision.

## Steps

1. Ask which phase. Run `plan gate <n>`; show tasks missing, criteria, and evidence gaps.
2. Ask for missing evidence per criterion; add it:
   `plan evidence --task "<id>" --value "<proof>" --note "<criterion text>"`.
3. Re-run `plan gate <n> --decision go`.
4. If evidence is genuinely unavailable, offer `--override --reason`; record the reason verbatim.
5. Decisions: go, hold, recycle, kill. Never advance without running the command.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" gate 1
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" gate 1 --decision go
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" gate 1 --decision go --override --reason "<reason>" 
```

## Outputs

- `.sdd/gates/phase-NN.md`, state gate record

## Verify

- Decision is recorded with counts and evidence; overrides include a reason.

## Rules

- Ask with the `question` tool for any missing folder, phase, task or evidence.
- Hard evidence is required for completion: a URL, file path, screenshot path, or command output.
- Never rewrite plan prose without the engine's backup + `--yes` path.
- Do not claim a gate passed without running the gate command.
