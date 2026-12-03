# SDD Engine Contract

Engine version 1.0.0. Python 3.11+ standard library only (PyYAML is used when present, with a
built-in fallback parser). All paths below are relative to the active project root.

## Project state

| Path | Meaning |
|---|---|
| `.specify/state.json` | Engine state: integration, features, installed components, hooks, catalogs, overlays |
| `.specify/feature.json` | Active feature pointer (`feature`, `directory`) |
| `.specify/extensions.yml` | Upstream-compatible registry of installed extensions and hooks |
| `.specify/memory/constitution.md` | Governing principles |
| `.specify/templates/` | Installed core templates |
| `.specify/scripts/{powershell,python,bash}/` | Upstream-compatible helper scripts |
| `.specify/manifests/scaffold.json` | Hashes of managed scaffold files (upgrade safety) |
| `.specify/manifests/{extensions,presets,workflows,bundles,steps,functions}/<id>.json` | Per-component install record and file hashes |
| `.specify/extensions/<id>/` | Installed extension files |
| `.specify/presets/<id>/` | Installed preset files |
| `.specify/workflows/<id>/workflow.yml` | Installed workflows |
| `.specify/workflows/overlays/<id>/overlay.yml` | Project overlays |
| `.specify/steps/<id>/` | Custom step packages (`step.yml` + `step.py`) |
| `.specify/functions/<id>/function.py` | Custom expression helpers |
| `.specify/runs/<run-id>.json` | Workflow run state |
| `.specify/bugs/<slug>/{assessment,fix,test}.md` | Bug evidence |
| `.specify/assessments/<slug>/{intake,research,problem,concept,decision}.md` | Idea evidence |
| `specs/NNN-slug/` | Feature artifacts (`spec.md`, `plan.md`, `tasks.md`, `checklists/`, design docs) |
| `.kilo/commands/sdd.<component>.*.md` | Rendered extension commands |
| `.specify/.cache/` | Catalog and download cache (never commit) |

## Plan workspace (`.sdd`)

| Path | Meaning |
|---|---|
| `<plan>/.sdd/plan.json` | Imported model: phases, weeks, tasks, checkboxes, projects, metrics |
| `<plan>/.sdd/state.json` | Cursor, task completion, evidence, gates, metrics, research, log |
| `<plan>/.sdd/context/current.md` | Compact day pack (safe to read every session) |
| `<plan>/.sdd/days/phase-NN/*.md` | Generated day-by-day skeletons |
| `<plan>/.sdd/daily/YYYY-MM-DD.md`, `weeks/`, `months/` | Reviews |
| `<plan>/.sdd/gates/phase-NN.md` | Gate reports and decisions |
| `<plan>/.sdd/backups/<timestamp>/` | Copies made before any document write |
| `<vault>/00-inbox` … `11-decisions` | Obsidian export |

Plan commands: `plan <folder> init|import|status|today|tick|close|week|month|days|gate|metrics|evidence|doc|vault|portfolio|research`.

Hard evidence is mandatory for `tick` and `gate`; overrides require `--reason` and are logged.

## Command groups

| Group | Actions |
|---|---|
| `version`, `preflight`, `status`, `check`, `doctor`, `mode`, `hooks` | Diagnostics and mode resolution |
| `init` | Scaffold (`--here`, `--force`, `--script ps|py|sh`, `--agent`, `--offline`, `--preset`, `--extensions`) |
| `feature` | `new`, `list`, `switch`, `current` |
| `template` / `command` | `resolve <name>` (+`--raw`), `list` |
| `extension` | `list`, `info`, `add`/`install` (`--dev`, `--from`, `--priority`, `--force`), `remove`, `enable`, `disable`, `update`, `search`, `set-priority` |
| `preset` | same as extension, plus `resolve <name>` |
| `workflow` | `list`, `info`, `add`/`install`, `remove`, `enable`, `disable`, `update`, `search`, `run`, `resume`, `status`, `resolve`, `overlay <list|add|remove|enable|disable|set-priority>` |
| `step` | `list`, `info`, `add`, `remove`, `search`, `types` |
| `function` | `list`, `add`, `remove` |
| `bundle` | `list`, `info`, `install`/`add`, `remove`, `update`, `search`, `validate`, `build` |
| `catalog` | `list`, `add`, `remove`, `search` (per `--kind`) |
| `auth` | `list`, `test <host>` |
| `integration` | `list`, `status`, `install`, `upgrade`, `uninstall`, `use` |
| `artifact` | `list`, `info <name>`, `lookup <id>` |
| `upgrade` | Refresh scaffold and installed components, preserving modified files |
| `uninstall` | Remove state, components, rendered commands; `--remove-specs` to delete `specs/` |

Common flags: `--root <project>` and `--json` anywhere on the command line.

## Exit codes

| Code | Meaning | Agent action |
|---|---|---|
| 0 | Success | Read JSON, report |
| 1 | Error | Report `error`; do not retry blindly |
| 2 | Usage | Fix the command |
| 3 | Run paused at a gate | Ask the gate question, then `workflow resume <run> --input <verdict or choice>=...` |
| 4 | Pending agent step | Perform the step in chat, then `workflow resume <run> --complete-step <id> --output "<summary>"` |
| 5 | Shell approval required | Show `shell_steps`, ask, re-run with `--approve` |

## Template and command composition

Precedence, highest first:

1. Project overrides: `.specify/templates/overrides/<name>.md` or `.specify/commands/overrides/<name>.md`
2. Enabled presets (priority ascending, then id)
3. Enabled extension contributions (priority ascending, then id)
4. Core assets in this skill

Strategies: `replace` (default), `prepend`, `append`, `wrap` (wrap requires `{{CORE}}` or
`{{SPECKIT_WRAP}}`). Commands are resolved on demand; extension commands are also rendered into
`.kilo/commands/` as `sdd.<name>.md`.

## Workflow model

- Steps: `command`, `prompt`, `shell`, `github`, `init`, `gate`, `if`, `switch`, `while`, `do-while`,
  `fan-out`, `fan-in`, `workflow`, `slot`, and custom packages.
- `command`/`prompt` steps cannot be dispatched by the engine. The engine stops, prints the step and
  its mode, and waits for `workflow resume --complete-step`.
- `gate` steps pause until a verdict is supplied as an input (or `choice=approve` for gates without a
  `verdict_input`).
- `shell` steps need `--approve`; they run with your privileges and a 300 s default timeout.
- Custom step packages execute Python and require `--trust`.
- Overlays: `id`, `extends`, `priority`, `enabled`, `edits` with `insert_after`, `insert_before`,
  `replace`, `remove`; lower priority is applied later and wins.

## Network and auth

Network is enabled unless the project was initialized with `--offline` (or `settings.network=false`).
Fetching goes only to registered catalog URLs and to `download_url` entries from those catalogs.
Authentication is read from `~/.specify/auth.json` first, then
`~/.config/kilo/sdd-engine/auth.json`; entries are host-scoped (`hosts`, `provider`, `auth`,
`token`/`token_env`/`gh` CLI). No credentials are written into the project.

## Safety model

- Hooks are surfaced as chat prompts, never executed by the engine.
- Shell steps are printed before execution and require `--approve` per run.
- Downloads are capped (50 MB archives, 2 MB catalogs), archives are path-checked, and catalog
  listings are not audits: review any third-party component before installing.
- Writes stay inside the project root and this skill directory.
- Uninstall preserves `specs/` unless `--remove-specs` is passed, and preserves modified component
  files unless `--force` is used.
