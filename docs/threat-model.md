# Threat Model

## Assets

- Source code, playbooks, modes and catalog data.
- Plan workspaces (`plans/`) containing personal career and wealth data.
- Credentials in `~/.specify/auth.json` and `~/.config/kilo/sdd-engine/auth.json`.
- Evidence and gate decisions.

## Trust boundaries

| Boundary | Trust | Controls |
| --- | --- | --- |
| Vendored Spec Kit assets | Reviewed upstream, MIT | Pinned commit, NOTICE, tests |
| Third-party extensions/presets/workflows | Untrusted until reviewed | Manifest review, install-allowed catalogs, hook prompts |
| Workflow shell steps | Untrusted commands | Printed, per-run `--approve`, 300 s timeout |
| Custom steps/functions | Arbitrary Python | Explicit `--trust`, read before install |
| Catalog sources | Network input | HTTPS, size caps, host-scoped auth, not audits |
| Auto-sync watcher | Local automation | Lint/tests/catalog/secret gate, no push on failure |

## Top risks

1. **Secret committed to the repo.** Mitigated by gitleaks pre-commit + CI, secret patterns in the
   local gate, `.gitignore` for auth/cache.
2. **Malicious extension or workflow.** Mitigated by review, prompt-only hooks, approval-gated shell,
   trust for Python.
3. **Personal plan data leaked.** Private repo only; the public surface is the engine. Do not fork
   privately committed plans to public remotes.
4. **Watcher pushes broken code.** Gate blocks commit/push; log records failures.
5. **Auto-sync races with human edits.** 30 s debounce, `git pull --rebase`, abort on conflict.

## Residual risks

- Pre-commit can be bypassed; CI is the enforcement layer.
- sha256 in catalogs is optional; downloads are not signed.
- Plan PDFs are rendered locally and may expose personal data if shared.

## Reporting

See `SECURITY.md`.

## Repository security features

- Dependabot alerts: enabled.
- gitleaks: pre-commit and CI (server-side gate).
- CodeQL: runs on public repos, or on private repos when GitHub Advanced Security is available
  (set the repository variable `ENABLE_CODEQL=true`).
- Native secret scanning/push protection: requires GitHub Advanced Security on private repos; the
  gitleaks CI job is the enforced substitute.
