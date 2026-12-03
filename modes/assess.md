# Mode: Assess (router)

**Authority:** ART

## Purpose

Route an idea assessment to the right stage.

## Steps

1. Ask which stage: intake, research, define, shape, decide.
2. Resolve and follow `.specify`-independent mode `assess-<stage>` from this skill.
3. Never skip `problem.md` before shape/decide; `go` requires evidence and a concept.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd extension list --root .
```

## Outputs

- Stage artifacts under `.specify/assessments/<slug>/`

## Verify

- Verdict is defensible from the artifacts.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.
