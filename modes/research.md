# Mode: Research

**Authority:** ART — stores citations

## Purpose

Collect fresh, cited evidence for a decision, gate or venture.

## Steps

1. Identify the exact question. Use the `parallel_web_search` tool with 2–3 queries, then fetch the
   highest-value sources with `parallel_web_fetch`.
2. Record each material claim: `plan research --claim "..." --url "..." --title "..." --published "YYYY-MM-DD"`.
3. Report conflicts and confidence; never present inference as fact.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" research --claim "<claim>" --url "<url>" --title "<title>" --published "2026-11-30" 
```

## Outputs

- `.sdd/state.json` research entries

## Verify

- Every claim recorded has a URL and date; gaps are named.

## Rules

- Ask with the `question` tool for any missing folder, phase, task or evidence.
- Hard evidence is required for completion: a URL, file path, screenshot path, or command output.
- Never rewrite plan prose without the engine's backup + `--yes` path.
- Do not claim a gate passed without running the gate command.
