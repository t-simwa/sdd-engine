# Mode: Assess Decide

**Authority:** ART — writes inside `.specify/assessments/<slug>/`

## Purpose

Record a scorecard and a go / needs-clarification / kill verdict.

## Vendor prompt

Read `.specify/extensions/assess/commands/speckit.assess.decide.md` first. Follow its structure, tone and output rules, except where this
mode tells you to call the engine or ask a question. Ignore upstream `{SCRIPT}` and
`scripts/...` invocations.

## Steps

1. Require `problem.md`; read every available assessment artifact.
2. Read the vendor prompt and score criteria strong/adequate/weak/unknown with justifications.
3. `go` requires adequate problem validity and evidence plus a shaped concept. Otherwise
   `needs-clarification` or `kill`.
4. Write `decision.md`, including an SDD handoff summary when the verdict is `go`.
5. To resolve unknowns, edit the artifacts and revise the decision; do not rerun whole stages.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd extension list --root .
```

## Outputs

- `.specify/assessments/<slug>/decision.md`

## Verify

- Verdict defensible from the artifacts alone; unknowns are named.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

## Preconditions

The `assess` extension must be installed (`extension list`; install with `extension add assess`).
