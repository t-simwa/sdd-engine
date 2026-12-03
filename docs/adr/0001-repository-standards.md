# ADR 0001 — Repository standards

## Status

Accepted — 2026-12-03

## Context

The engine was a local skill folder with personal paths and no repository. It needs to be reviewable,
testable and safe to publish as a private repo.

## Decision

- Keep the engine in a package (`src/sdd_engine`) with a stable shim (`scripts/sdd.py`).
- Keep modes, assets, references and the launcher in the repo; install via `scripts/install-skill.ps1`.
- Enforce lint, tests, catalog validation, secret scanning, CodeQL and gitleaks in CI.
- Use Conventional Commits, Keep a Changelog and SemVer.
- Include governance files: README, CONTRIBUTING, SECURITY, CODE_OF_CONDUCT, CODEOWNERS, templates.

## Consequences

- The repo is portable and testable.
- The installed skill must be refreshed after changes (`install-skill.ps1`).
- CI cost is higher but catches platform and supply-chain issues early.
