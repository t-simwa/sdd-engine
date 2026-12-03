# Mode: Postmortem

**Authority:** ART/SRC — writes only the named artifacts and reviewed code.

## Purpose

Run a blameless incident review with contributing causes and owned actions.

## Steps

1. Build a timeline from evidence (logs, commits, messages), not memory.
2. Identify contributing causes and the detection/response gaps.
3. Separate trigger from underlying causes; avoid single-cause stories.
4. Write actions with owner and due date; mark which prevent, detect, or mitigate.
5. Record residual risk and what will be checked at the next review.

## Standards to enforce

- Blameless review; evidence-based timeline; owned actions; follow-up date

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd check --root .
```

## Outputs

- `postmortem.md`

## Verify

- Every action has an owner and date; the timeline cites evidence.

## Rules

- Ask with the `question` tool for anything missing; never invent findings or results.
- Every finding or check needs evidence (file path, command output, URL).
- Do not claim a standard is met without a check you actually ran.
- Record residual risks explicitly; they are allowed, silent gaps are not.
