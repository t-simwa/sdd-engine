# Security Policy

## Supported versions

The latest minor release receives security fixes.

| Version | Supported |
| --- | --- |
| 1.x | Yes |
| < 1.0 | No |

## Reporting a vulnerability

Do not open a public issue. Use GitHub private vulnerability reporting on this repository
(Security → Report a vulnerability). Include:

- affected version and platform
- a reproduction or proof of concept
- impact and any evidence
- whether a credential may have leaked

You will receive an acknowledgement, a triage decision and a remediation plan. Please allow time for a
fix before disclosure. We will credit reporters who want it.

## Security model

- The engine never auto-executes hooks. Hooks are surfaced as prompts.
- Shell workflow steps require per-run approval (`--approve`).
- Custom steps/functions require explicit `--trust`.
- Downloads are size-capped and path-checked; catalog listings are not audits.
- Credentials belong in `~/.specify/auth.json` or `~/.config/kilo/sdd-engine/auth.json`, never in the repo.
- No telemetry, no background services, no auto-update.

See `docs/threat-model.md` for trust boundaries and residual risks.

## Supply chain

- Dependencies are limited; CI runs lint, tests, CodeQL and gitleaks.
- Third-party GitHub Actions are pinned; Dependabot keeps versions current.
- Releases are built and published by CI from tags.
