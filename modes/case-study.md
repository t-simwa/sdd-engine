# Mode: Case Study / Evidence Story

**Authority:** ART/SRC — writes only the named artifacts and reviewed code.

## Purpose

Turn shipped work into a credible case study with measurable outcomes.

## Steps

1. State the real problem and who had it.
2. Describe the meaningful decision and trade-off, not the tutorial steps.
3. Show what shipped and how a reviewer can verify it (demo, repo, live URL).
4. Quantify outcomes where possible; otherwise state qualitative evidence.
5. Add a reflection: what you would change.
6. Produce a short version (3 sentences) and a long version.

## Standards to enforce

- Problem / decision / shipped / documented; measurable outcome; verifiable links

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd check --root .
```

## Outputs

- `case-study.md` (short + long forms)

## Verify

- A stranger can verify the work and understand your specific contribution.

## Rules

- Ask with the `question` tool for anything missing; never invent findings or results.
- Every finding or check needs evidence (file path, command output, URL).
- Do not claim a standard is met without a check you actually ran.
- Record residual risks explicitly; they are allowed, silent gaps are not.
