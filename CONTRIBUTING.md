# Contributing

## Before you start

- Read `docs/architecture.md` and `references/engine-contract.md`.
- Open an issue for non-trivial changes.
- Never commit secrets. `plans/` is private data; keep it out of public forks.

## Setup

```powershell
python -m pip install -e ".[dev]"
python -m pytest
ruff check .
./scripts/dev.ps1
```

## Workflow

1. Branch from `main` for human changes (`feat/...`, `fix/...`). The auto-sync watcher commits to
   `main` by design; do not run it on a shared checkout.
2. Keep changes atomic and Conventional Commits style (`feat:`, `fix:`, `docs:`, `chore:`).
3. Every stage/mode addition updates the catalog, the reference doc and tests.
4. Run `./scripts/gate.ps1` before opening a PR.
5. PRs need a clear problem statement, what changed, verification evidence and linked issues.

## Adding a playbook or stage

- Add to `assets/playbooks/catalog.json` with a stable id, version, outcomes, parameters, ordered
  stages and structured gate items (id, criterion, evidence types, mandatory).
- Add the stage to `assets/playbooks/stages.json` for the composer.
- Regenerate `references/playbooks.md` and the `pb-*` workflow.
- Add tests in `tests/test_playbooks.py`: every mode must resolve and remain reachable.

## Adding a mode

- Add `modes/<id>.md` with purpose, steps, engine calls, outputs, verify and rules.
- Reference it from at least one playbook stage (full reachability is enforced by tests).
- Do not add per-mode command files; the launcher is the only command surface.

## Review standards

- No secrets, no personal paths, no telemetry.
- Hooks are prompts; never auto-execute.
- Shell steps require explicit approval.
- Tests and lint must pass in CI on all platforms.

## Release

See `docs/RELEASING.md`.
