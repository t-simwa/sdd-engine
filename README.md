# SDD Engine

Stage-gated, spec-driven delivery for Kilo. One command, 27 playbooks, 416 gated stages, and a
dependency-free Python engine that also runs GitHub Spec Kit's complete feature set locally.

[![CI](https://github.com/t-simwa/sdd-engine/actions/workflows/ci.yml/badge.svg)](https://github.com/t-simwa/sdd-engine/actions/workflows/ci.yml)
[![CodeQL](https://github.com/t-simwa/sdd-engine/actions/workflows/codeql.yml/badge.svg)](https://github.com/t-simwa/sdd-engine/actions/workflows/codeql.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## What it does

- **Spec-driven development**: constitution → specify → clarify → plan → checklist → tasks → analyze → implement → converge.
- **Bug triage**: assess → fix → test, evidence-backed.
- **Idea assessment**: intake → research → define → shape → decide.
- **Plan execution**: import long-horizon plans, day packs, evidence ticks, weekly/monthly reviews, gates, metrics, Obsidian vault export.
- **Playbooks**: 27 end-to-end, stage-gated workflows across software, business, plan, research, writing, data, security, career and automation.
- **Project registry**: resume any started project from the exact stage and question, or start a new one under a default projects root.
- **Engine operations**: extensions, presets, bundles, catalogs, auth, hooks, workflows, overlays, steps, functions, upgrade and uninstall.

Every stage gate requires evidence. Overrides are recorded with a verbatim reason. Nothing auto-executes
hooks, and shell steps require per-run approval.

## Resume or start a project

```powershell
sdd playbook open product-zero-to-one
sdd playbook new product-zero-to-one --name "My Product" --param product="My Product" --param stack="Python"
sdd playbook projects --playbook product-zero-to-one --verify
sdd playbook dashboard
```

Started projects are recorded globally in `~/.config/kilo/sdd-engine/projects.json` and mirrored in
each project at `.specify/sdd-project.json`. New projects default to `D:\Projects\<slug>`; if that path is unavailable, ask for another path.
Answers, research, gates, brainstorms, deferrals and Git checkpoints are recorded so resume returns
to the exact stage and next question.

## Install

Requires Python 3.11+ (Windows PowerShell 5.1 supported).

```powershell
uv tool install --from . sdd-engine
sdd-engine --version
```

For Kilo, install the skill and the single launcher:

```powershell
./scripts/install-skill.ps1
```

This copies the repo to `$env:USERPROFILE\.config\kilo\skills\sdd-engine` and the launcher to
`$env:USERPROFILE\.kilo\command\sdd-engine.md`, then reload Kilo.

## Quickstart

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"

# start a project
$sdd init . --here --script ps

# run a playbook
$sdd playbook list --domain software
$sdd playbook start product-zero-to-one --path . --param product="Invoice reconciliation" --param stack="Python, SQLite"
$sdd playbook gate product-zero-to-one --item c1=<evidence> --item c2=<evidence>
$sdd playbook next product-zero-to-one

# execute a long-horizon plan
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" init --vault "$env:SDD_PLANS\career"
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" today
```

In Kilo, invoke `/sdd-engine` and choose **Start a playbook** or **Run the plan**. The launcher asks
the category, the playbook and any missing inputs with the `question` tool.

## Repository layout

```
src/sdd_engine/      engine package (CLI + path resolution)
scripts/             sdd.py shim, gates, watcher, installers
assets/              vendored templates, commands, scripts, extensions, presets, workflows, bundles, catalogs
modes/               62 mode documents
references/          engine contract, mode map, playbook reference, execution playbook
plans/               real plan workspaces (private)
examples/            sanitised example plan
tests/               pytest suite
docs/                architecture, ADRs, threat model, releasing
```

## Auto-sync

`scripts/watch.ps1` is a guarded watcher: 30 s debounce, runs lint + tests + catalog validation +
secret scan, then commits and pushes to `main`. It never commits on a failed gate.

```powershell
./scripts/watch.ps1          # foreground watcher
./scripts/sync.ps1           # one-shot guarded sync
./scripts/sync.ps1 -NoPush   # commit locally only
```

Start the watcher from a separate terminal. It is not a service and does not run at boot unless you
register it yourself (see `docs/architecture.md`).

## Quality gates

```powershell
./scripts/dev.ps1            # ruff + pytest + catalog validation
./scripts/gate.ps1           # full pre-commit gate, including secret scan
```

CI runs the same gates on Windows, Linux and macOS across Python 3.11–3.13, plus CodeQL and gitleaks.
See `.github/workflows/`.

## Documentation

- `references/engine-contract.md` — commands, state schema, exit codes, safety model
- `references/mode-map.md` — every mode and authority
- `references/playbooks.md` — all 27 playbooks, stages and gates
- `references/plan-playbook.md` — daily/weekly/monthly execution loop
- `docs/architecture.md` — components and data flow
- `docs/threat-model.md` — security model and trust boundaries

## Contributing

See `CONTRIBUTING.md`. Security reports: `SECURITY.md`. Code of conduct: `CODE_OF_CONDUCT.md`.

## Licence

MIT. Vendored Spec Kit assets retain their MIT terms; see `NOTICE`.
