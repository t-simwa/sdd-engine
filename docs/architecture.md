# Architecture

## Components

| Component | Path | Responsibility |
| --- | --- | --- |
| CLI engine | `src/sdd_engine/cli.py` | Commands, state, composition, workflows, playbooks |
| Path resolver | `src/sdd_engine/paths.py` | Resolves skill root via `SDD_ENGINE_HOME` or repo/installed layout |
| Shim | `scripts/sdd.py` | Stable invocation path for Kilo and local use |
| Modes | `modes/*.md` | Agent instructions per mode |
| Assets | `assets/` | Vendored templates, commands, scripts, components and catalogs |
| Playbook catalog | `assets/playbooks/catalog.json` | 27 playbooks, 187 stages, structured gates |
| Stage library | `assets/playbooks/stages.json` | Composer building blocks |
| Launcher | `.kilo/command/sdd-engine.md` | Single Kilo command with question menus |
| State | `<project>/.specify/`, `<plan>/.sdd/`, `.playbooks/` | Runtime state, runs, evidence |

## Data flow

1. `/sdd-engine` opens category → mode/playbook menus with the `question` tool.
2. The engine resolves modes and composes templates through layers: project overrides → presets →
   extensions → core.
3. Playbooks record stages and gates; gates need evidence or an audited override.
4. Plan mode imports phase documents into `.sdd/plan.json` and tracks a cursor, tasks, evidence,
   reviews and metrics.
5. Workflows execute shell steps with approval and queue agent command steps back to chat.

## State and safety

- Writes are confined to the project root and the skill directory.
- Plan document writes create timestamped backups and require `--yes`.
- Hooks are prompts; shell steps require `--approve`; custom code requires `--trust`.
- No telemetry, background services or auto-updates.

## Auto-sync watcher

`scripts/watch.ps1` watches the repo, debounces 30 s, runs `scripts/gate.ps1`, then commits and
pushes to `main`. It never pushes on a failed gate. Run it from a separate terminal; it is not a
service. Registering it as a scheduled task is optional and documented in `scripts/README.md`.

## Extension points

- Modes: markdown instructions; reachability enforced by tests.
- Playbooks/stages: catalog JSON; validated by tests.
- Extensions/presets/workflows/bundles: upstream-compatible manifests.
- Steps/functions: Python under explicit trust.
