# Mode: Operate

**Authority:** ART/SRC — writes only the named artifacts and reviewed code.

## Purpose

Make the system operable: SLIs/SLOs, dashboards, alerts, runbooks and on-call path.

## Steps

1. Define user-facing SLIs and SLO targets; ask for tolerance.
2. Specify logs, metrics and traces needed to observe them.
3. Write alerts with thresholds and owners; write runbooks for the top failure modes.
4. Define the incident path (who, how, escalation, comms).
5. Run a production-readiness review checklist and record gaps.

## Standards to enforce

- Google SRE production readiness; 12-factor config/logs; SLO error budgets; runbooks

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd check --root .
```

## Outputs

- `SLO.md`, `runbook.md`, dashboard/alert definitions

## Verify

- Each SLO has a measurement source; each alert names an owner and action.

## Rules

- Ask with the `question` tool for anything missing; never invent findings or results.
- Every finding or check needs evidence (file path, command output, URL).
- Do not claim a standard is met without a check you actually ran.
- Record residual risks explicitly; they are allowed, silent gaps are not.
