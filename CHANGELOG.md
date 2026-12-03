# Changelog

All notable changes to this project are documented here. Format follows Keep a Changelog and the
project adheres to Semantic Versioning.

## [Unreleased]

### Added

- Complete handbook in Markdown and PDF: 23 chapters covering every mode, playbook and stage, with worked examples, security, troubleshooting, migration and internals. See `docs/guide/` and `guide/sdd-engine-handbook.pdf`.
- `doc pdf --text <md> --output <pdf>` command.

## [1.0.0] - 2026-12-03

### Added

- Stage-gated SDD engine: constitution, specify, clarify, plan, checklist, tasks, analyze, implement, converge.
- Bug triage extension (assess, fix, test) and idea assessment extension (intake → decide).
- Long-horizon plan execution: import, day packs, evidence ticks, close, weekly/monthly reviews, gates, metrics, Obsidian vault export.
- 27 end-to-end playbooks across software, business, plan, research, writing, data, security, career and automation (187 gated stages).
- Stage composer (`playbook compose`), stage library and custom playbook definitions.
- Extensions, presets, bundles, catalogs, auth, hooks, workflows, overlays, steps and functions.
- Guarded auto-sync watcher and one-shot sync, lint/test/catalog/secret gates, full matrix CI, CodeQL and gitleaks.

### Security

- Hooks are prompts only; shell steps require per-run approval; custom steps require `--trust`.
- Credentials are host-scoped and excluded from the repository.
