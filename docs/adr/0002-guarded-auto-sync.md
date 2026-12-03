# ADR 0002 — Guarded auto-sync

## Status

Accepted — 2026-12-03

## Context

The user wants every file change synced, committed and pushed. Literal per-save commits create noisy
history, partial states and a high chance of committing secrets or broken code.

## Decision

- Use a file watcher with a 30 s debounce.
- Run lint, tests, catalog validation and a secret scan before committing.
- Commit Conventional Commits and push to `main`; never push on a failed gate.
- Provide a manual one-shot sync with the same gate.
- Keep the watcher out of CI and out of boot by default.

## Consequences

- History stays clean and gates protect the remote.
- Changes take up to 30 s to sync.
- A developer can still bypass with `--no-verify`; CI enforces server-side.
