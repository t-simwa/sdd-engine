# Mode: Proposal / SOW

**Authority:** ART/SRC — writes only the named artifacts and reviewed code.

## Purpose

Write a scoped, priced proposal with acceptance criteria and exclusions.

## Steps

1. Restate the problem, outcome and decision-maker.
2. Define deliverables with purpose, format, acceptance criteria, reviewer and due window.
3. State exclusions, assumptions, dependencies and client responsibilities.
4. Price with a cost model and margin; list payment terms and change process.
5. List risks and mitigations; end with a decision section and next step.

## Standards to enforce

- Engagement charter; scope/exclusions; acceptance criteria; RAID; payment and change terms

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd check --root .
```

## Outputs

- `proposal.md` or `sow.md`

## Verify

- Every deliverable has acceptance criteria; exclusions and payment terms are explicit.

## Rules

- Ask with the `question` tool for anything missing; never invent findings or results.
- Every finding or check needs evidence (file path, command output, URL).
- Do not claim a standard is met without a check you actually ran.
- Record residual risks explicitly; they are allowed, silent gaps are not.
