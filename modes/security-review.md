# Mode: Security Review

**Authority:** ART/SRC — writes only the named artifacts and reviewed code.

## Purpose

Threat-model a system and assess it against recognized baselines, with severity-rated findings.

## Steps

1. Identify the system, data classes, actors and trust boundaries; ask if unclear.
2. Write a threat model: assets, entry points, abuse cases, top risks.
3. Assess against OWASP ASVS controls relevant to the level, dependency and supply-chain checks
   (SBOM, lockfiles, provenance), secrets handling, and OpenSSF Scorecard-style repo checks.
4. Severity-rate findings (critical/high/medium/low) with evidence for each.
5. Propose remediation and retest criteria. Do not silently accept high findings.

## Standards to enforce

- OWASP ASVS; SLSA; OpenSSF Scorecard/OSPS; SBOM; least privilege; secrets never in repo

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd check --root .
$sdd artifact list --root .
```

## Outputs

- `security-review.md` (or `threat-model.md` + findings)

## Verify

- Each finding has a location, evidence, severity and remediation; retest status recorded.

## Rules

- Ask with the `question` tool for anything missing; never invent findings or results.
- Every finding or check needs evidence (file path, command output, URL).
- Do not claim a standard is met without a check you actually ran.
- Record residual risks explicitly; they are allowed, silent gaps are not.
