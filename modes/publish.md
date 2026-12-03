# Mode: Publish

**Authority:** ART/SRC — writes only the named artifacts and reviewed code.

## Purpose

Distribute an artifact (product, document, repo, profile) with correct metadata and tracking.

## Steps

1. Identify artifact, audience and canonical location.
2. Check metadata: title, description, version, licence, canonical URL, author, date.
3. Check accessibility and links; test on mobile where relevant.
4. Publish/announce; record the exact URLs and the distribution list.
5. Define what success looks like and where it will be measured.

## Standards to enforce

- Accurate metadata; live links verified; accessibility (WCAG basics); versioning; attribution

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd check --root .
```

## Outputs

- `launch-log.md` or `published.md` with URLs, dates and channel list

## Verify

- Every link opened and working; metadata matches the artifact.

## Rules

- Ask with the `question` tool for anything missing; never invent findings or results.
- Every finding or check needs evidence (file path, command output, URL).
- Do not claim a standard is met without a check you actually ran.
- Record residual risks explicitly; they are allowed, silent gaps are not.
