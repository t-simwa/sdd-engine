# Mode: Deploy

**Authority:** ART/SRC — writes only the named artifacts and reviewed code.

## Purpose

Prepare and execute a release with migrations, rollout, smoke tests and rollback.

## Steps

1. Confirm target environment, version and change window.
2. Write the release plan: migrations, config/secrets, feature flags, rollout stages, smoke tests,
   rollback, monitoring window, owner.
3. Ask before any destructive step; run builds/tests first.
4. Execute or prepare commands; record outputs.
5. Update changelog and release notes with SemVer.

## Standards to enforce

- SemVer; changelog; staged rollout; rollback rehearsed; health and smoke checks; audit trail

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd check --root .
$sdd workflow list --root .
```

## Outputs

- `release-plan.md`, `CHANGELOG.md` entry, release command log

## Verify

- Rollback steps exist and were dry-run; smoke tests listed with expected results.

## Rules

- Ask with the `question` tool for anything missing; never invent findings or results.
- Every finding or check needs evidence (file path, command output, URL).
- Do not claim a standard is met without a check you actually ran.
- Record residual risks explicitly; they are allowed, silent gaps are not.
