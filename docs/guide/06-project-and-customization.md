# 6. Project and customization modes

Scaffolding, integrations, components, catalogs, credentials, hooks, workflows, overlays, steps,
functions and introspection. Engine Operations uses them in one gated flow.

### `init` — Init

**Authority:** CFG — scaffolds a project

**In plain terms:** Create `.specify/`, templates, scripts, the default workflow, and the Kilo integration marker.

**Authority:** CFG — scaffolds a project

## Purpose

Create `.specify/`, templates, scripts, the default workflow, and the Kilo integration marker.

## Steps

1. Determine the target directory. Ask if it is ambiguous.
2. Ask which script variant to install (`ps` for PowerShell 5.1, `py`, or `sh`) and whether to work
   offline. Default: `ps`, network allowed.
3. Run the engine init call. If the directory already has `.specify/`, confirm before using `--force`.
4. Report created files and the next mode (`constitution`).

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd init . --here --script ps --agent kilocode --root .
$sdd status --root .
```

## Outputs

- `.specify/` tree, `.specify/memory/constitution.md`, `.specify/state.json`, the `speckit` workflow

## Verify

- `status` shows the workflow installed and no active feature; `check` is clean.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

### `status` — Status

**Authority:** READ-ONLY

**In plain terms:** Report project state: active feature, installed components, runs, and integrity.

**Authority:** READ-ONLY

## Purpose

Report project state: active feature, installed components, runs, and integrity.

## Steps

1. Collect state with the calls below.
2. Report: project root, active feature, installed extensions/presets/workflows/bundles, recent runs,
   and any integrity problems.
3. If `check` reports problems, name the owning mode (upgrade, extension, feature) instead of fixing
   them here.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd status --root .
$sdd check --root .
$sdd feature current --root .
$sdd workflow status --root .
```

## Outputs

- Chat report only

## Verify

- Report matches `status`/`check` output; problems are named, not guessed.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

### `feature` — Feature

**Authority:** ART — creates or switches the active feature

**In plain terms:** List features, create one, or switch the active pointer.

**Authority:** ART — creates or switches the active feature

## Purpose

List features, create one, or switch the active pointer.

## Steps

1. Ask which action: list, new, or switch.
2. list: run the list call and show name, directory, artifacts.
3. new: ask for the description if missing; run `feature new`.
4. switch: ask which feature; run `feature switch <name-or-path>`.
5. Report the active feature and its directory.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd feature list --root .
$sdd feature new "{{DESCRIPTION}}" --root .
$sdd feature switch <NAME> --root .
```

## Outputs

- `specs/NNN-slug/` and `.specify/feature.json` for new/switch

## Verify

- `feature current` matches the intended feature; the directory exists.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

### `doctor` — Doctor

**Authority:** READ-ONLY diagnostics

**In plain terms:** Check engine/project integrity and show configuration surface.

**Authority:** READ-ONLY diagnostics

## Purpose

Check engine/project integrity and show configuration surface.

## Steps

1. Run preflight, check and doctor.
2. Report assets presence, missing templates, broken component directories, missing rendered commands,
   hooks referencing missing extensions, and catalog sources.
3. Recommend the owning mode for each problem. Do not repair without asking.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd preflight --root .
$sdd check --root .
$sdd doctor --root .
```

## Outputs

- Chat report only

## Verify

- Every reported problem is actionable and names a mode or command.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

### `upgrade` — Upgrade

**Authority:** CFG — refreshes managed files

**In plain terms:** Refresh the scaffold and installed components while preserving local modifications.

**Authority:** CFG — refreshes managed files

## Purpose

Refresh the scaffold and installed components while preserving local modifications.

## Steps

1. Ask whether to force-overwrite modified managed files. Default: no.
2. Run preflight and check first; upgrade should not be used to repair a corrupt project silently.
3. Run the upgrade call and report changed, added and preserved files.
4. Report any preserved file the user must merge manually.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd upgrade --root .
$sdd check --root .
```

## Outputs

- Updated `.specify/templates/`, `.specify/scripts/`, component manifests

## Verify

- `check` clean; preserved files listed.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

### `uninstall` — Uninstall

**Authority:** CFG — removes engine state and components

**In plain terms:** Remove the engine scaffold from a project, keeping specs by default.

**Authority:** CFG — removes engine state and components

## Purpose

Remove the engine scaffold from a project, keeping specs by default.

## Steps

1. Ask exactly what to remove: components only (default), components plus rendered commands, or
   everything including `specs/`. Use `multiple: false` with explicit options.
2. Confirm once more before deleting `specs/`.
3. Run the uninstall call with the chosen flags.
4. Report removed paths and remaining residue (`.specify/`, `.kilo/commands`, overlays, runs).
5. Never delete a project's source code or git history.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd uninstall --root . --remove-commands
$sdd uninstall --root . --remove-commands --remove-specs
```

## Outputs

- Removed `.specify/` and component files; optional `specs/`

## Verify

- Directory listing shows only intended removals; specs kept unless explicitly approved.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

### `integration` — Integration

**Authority:** CFG — agent integration marker

**In plain terms:** Install, switch, upgrade or remove the coding-agent integration entry.

**Authority:** CFG — agent integration marker

## Purpose

Install, switch, upgrade or remove the coding-agent integration entry.

## Steps

1. Run `integration status` first.
2. For this environment the integration key is `kilocode`; it has no CLI dispatch, so workflow
   `command` steps are queued to chat.
3. install/upgrade re-renders extension commands; uninstall removes them but keeps the engine.
4. Report the default integration and installed keys.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd integration status --root .
$sdd integration install kilocode --root .
$sdd integration upgrade kilocode --root .
$sdd integration uninstall kilocode --root .
```

## Outputs

- `.specify/state.json` integration block, `.kilo/commands/`

## Verify

- `integration status` matches the intended key.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

### `extension` — Extension

**Authority:** CFG — installs commands/hooks/templates

**In plain terms:** Add, remove, enable, update or inspect extensions.

**Authority:** CFG — installs commands/hooks/templates

## Purpose

Add, remove, enable, update or inspect extensions.

## Steps

1. Ask what to do and which extension. Bundled first-party ids: `bug`, `assess`, `git`, `github`,
   `agent-context`.
2. Before installing third-party code, read its manifest and scripts with `Read`; show the commands
   and hooks it adds, then confirm with the `question` tool.
3. Install with the bundled id, `--dev <path>`, or `--from <url>`. Report rendered commands.
4. Removing an extension preserves modified files unless `--force` is passed; report skipped files.
5. Never auto-enable hooks from an extension you have not reviewed.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd extension search "" --root .
$sdd extension add bug --root .
$sdd extension add --dev <PATH> --priority 10 --root .
$sdd extension list --root .
$sdd extension remove bug --root .
```

## Outputs

- `.specify/extensions/<id>/`, `.kilo/commands/sdd.<name>.md`, `.specify/state.json`

## Verify

- `extension list` shows it enabled; rendered command files exist; hooks reported.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

### `preset` — Preset

**Authority:** CFG — layered template/command overrides

**In plain terms:** Install or inspect presets that change how existing commands and templates work.

**Authority:** CFG — layered template/command overrides

## Purpose

Install or inspect presets that change how existing commands and templates work.

## Steps

1. Ask which preset. Bundled: `lean`, `constitution-sync`.
2. Explain the effect before installing: which files it replaces/appends/wraps, and at what priority
   (lower number wins).
3. Install and verify with `preset resolve <name>`; report the winning stack.
4. Remove with `preset remove`; a project override still outranks any preset.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd preset add lean --root .
$sdd preset list --root .
$sdd preset resolve spec-template --root .
$sdd preset remove lean --root .
```

## Outputs

- `.specify/presets/<id>/`, state record

## Verify

- `preset resolve` shows the expected layer winning.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

### `bundle` — Bundle

**Authority:** CFG — installs a set of components

**In plain terms:** Install, validate, build or remove bundles of extensions/presets/workflows.

**Authority:** CFG — installs a set of components

## Purpose

Install, validate, build or remove bundles of extensions/presets/workflows.

## Steps

1. Ask for the bundle id or path. Bundled: `bugfix`, `assess`.
2. Show `provides` from the manifest and confirm before installing.
3. Install; report which components were installed and which were already present.
4. `validate` a local bundle directory; `build` archives it.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd bundle search "" --root .
$sdd bundle info bugfix --root .
$sdd bundle install bugfix --root .
$sdd bundle validate <PATH> --root .
$sdd bundle build <PATH> --root .
```

## Outputs

- Component installs and a bundle record

## Verify

- Each component appears in its own list; bundle record exists.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

### `catalog` — Catalog

**Authority:** CFG — discovery sources

**In plain terms:** Manage the sources used by search/install for each component type.

**Authority:** CFG — discovery sources

## Purpose

Manage the sources used by search/install for each component type.

## Steps

1. Ask the component type (extension, preset, workflow, bundle, step, integration).
2. `list` before modifying; `add` only sources the user trusts and marks install-allowed.
3. `search` requires network; report the source of each result.
4. A catalog listing is not an audit. Say so when presenting third-party results.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd catalog list --kind extension --root .
$sdd catalog add https://example.internal/catalog.json --kind extension --root .
$sdd catalog search bug --kind extension --root .
$sdd catalog remove catalog-1 --kind extension --root .
```

## Outputs

- `.specify/state.json` catalogs block, `.specify/.cache/catalogs/`

## Verify

- `catalog list` reflects the change; search results name their source.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

### `auth` — Auth

**Authority:** CFG — credentials for private catalogs

**In plain terms:** Inspect credential coverage and test a host.

**Authority:** CFG — credentials for private catalogs

## Purpose

Inspect credential coverage and test a host.

## Steps

1. Explain the precedence: `~/.specify/auth.json` first, then
   `~/.config/kilo/sdd-engine/auth.json`. Host-scoped entries only.
2. Use `auth list` to show providers/hosts; `auth test <host>` to confirm a matching entry.
3. Never print token values, never write credentials into the project, never ask the user to paste a
   token into chat. Tell them to edit the file themselves.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd auth list --root .
$sdd auth test api.github.com --root .
```

## Outputs

- No project writes; report only whether credentials exist

## Verify

- `has_credentials` matches the expected host coverage.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

### `hooks` — Hooks

**Authority:** READ-ONLY

**In plain terms:** Inspect hooks registered before or after SDD steps.

**Authority:** READ-ONLY

## Purpose

Inspect hooks registered before or after SDD steps.

## Steps

1. `hooks list` for all events, or `hooks event <event>` for one.
2. Present each hook as a prompt with its extension, command, optional flag and description.
3. Hooks are never executed automatically. If the user accepts one, run the referenced command mode
   explicitly.
4. If `optional: false`, still ask; the engine's rule overrides upstream auto-execution.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd hooks list --root .
$sdd hooks event before_implement --root .
```

## Outputs

- Chat report only

## Verify

- Every hook shown is actionable and none is executed without consent.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

### `workflow` — Workflow

**Authority:** CFG — runs and inspects workflows

**In plain terms:** Run YAML automation with gates and agent steps, resume paused runs, and inspect state.

**Authority:** CFG — runs and inspects workflows

## Purpose

Run YAML automation with gates and agent steps, resume paused runs, and inspect state.

## Steps

1. Ask which action: list, info, search, add, run, resume, status, remove.
2. Before `run`, show `workflow info` and the definition; run with `--dry-run` first when shell steps
   exist, then ask and re-run with `--approve`.
3. Exit 5 = approval needed; show `shell_steps` and ask.
4. Exit 3 = gate paused; ask the gate question with the `question` tool, then resume with
   `--input <verdict_input or choice>=<answer>`.
5. Exit 4 = pending agent step. Perform the step in chat using the printed `mode`, then resume with
   `--complete-step <step> --output "<summary>"`.
6. Never pass `--trust` without explicit approval for custom steps.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd workflow list --root .
$sdd workflow info speckit --root .
$sdd workflow run speckit --input spec="<DESCRIPTION>" --root .
$sdd workflow status <RUN_ID> --root .
$sdd workflow resume <RUN_ID> --input <KEY>=<VALUE> --approve --root .
```

## Outputs

- `.specify/runs/<run-id>.json`, workflow artifacts

## Verify

- Final `status` is `completed`; every step has a terminal status.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

### `overlay` — Overlay

**Authority:** CFG — patches an installed workflow

**In plain terms:** Add, list, enable, disable, reprioritise or remove workflow overlays.

**Authority:** CFG — patches an installed workflow

## Purpose

Add, list, enable, disable, reprioritise or remove workflow overlays.

## Steps

1. Ask for the overlay file when adding. Validate `id`, `extends`, `edits`.
2. Show which step ids the edit anchors on; confirm they exist in the base workflow.
3. Add with the engine; verify with `workflow resolve <workflow>`.
4. Lower priority wins; explain that before changing priorities.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd workflow overlay list --root .
$sdd workflow overlay add <FILE> --root .
$sdd workflow overlay set-priority add-lint 5 --root .
$sdd workflow overlay remove add-lint --root .
$sdd workflow resolve <WORKFLOW> --root .
```

## Outputs

- `.specify/workflows/overlays/<id>/overlay.yml`, state record

## Verify

- `workflow resolve` lists the overlay's steps or the base steps after removal.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

### `step` — Step

**Authority:** CFG — custom workflow step packages

**In plain terms:** Inspect built-in step types and install custom step packages.

**Authority:** CFG — custom workflow step packages

## Purpose

Inspect built-in step types and install custom step packages.

## Steps

1. Show `step types` when asked what is available.
2. Installing a custom step copies code. Read `step.py` first and explain that running it requires
   `--trust`.
3. Install with `step add --dev <dir>`; list/remove with the same group.
4. Never run a workflow with `--trust` unless the user approved that custom step.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd step types --root .
$sdd step add --dev <PATH> --root .
$sdd step list --root .
$sdd step remove <ID> --root .
```

## Outputs

- `.specify/steps/<id>/` and state record

## Verify

- `step list` shows it; the workflow run refuses it without `--trust`.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

### `function` — Function

**Authority:** CFG — expression helper functions

**In plain terms:** Install or remove Python helper functions used by workflow expressions.

**Authority:** CFG — expression helper functions

## Purpose

Install or remove Python helper functions used by workflow expressions.

## Steps

1. Read the function file first; it executes inside the engine process when trusted.
2. Install with `function add <file>`; list/remove with the same group.
3. Functions are only loaded when a run is executed with trust; do not enable trust silently.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd function add <FILE> --root .
$sdd function list --root .
$sdd function remove <ID> --root .
```

## Outputs

- `.specify/functions/<id>/function.py` and state record

## Verify

- `function list` shows it; removal cleans the record.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

### `template` — Template

**Authority:** READ-ONLY

**In plain terms:** Resolve the composed template and show the layer stack.

**Authority:** READ-ONLY

## Purpose

Resolve the composed template and show the layer stack.

## Steps

1. Ask which template (constitution-template, spec-template, plan-template, tasks-template,
   checklist-template) or list them.
2. Resolve and report the winning layer per contribution: project override, preset, extension, core.
3. Explain how to change it: project override for one repo, preset for reuse.
4. `--raw` prints the content; otherwise the JSON includes layer provenance.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd template list --root .
$sdd template resolve spec-template --root .
$sdd template resolve spec-template --raw --root .
```

## Outputs

- Chat report; no writes

## Verify

- Layer stack reflects installed presets/overrides.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

### `artifact` — Artifact

**Authority:** READ-ONLY — JSON inventory

**In plain terms:** List every command, template, script and hook with provenance.

**Authority:** READ-ONLY — JSON inventory

## Purpose

List every command, template, script and hook with provenance.

## Steps

1. `artifact list` for the full inventory; `artifact info <name>` for one; `artifact lookup <id>`
   for manifest resolution.
2. Report id, kind, description, and the stack (layer, sourceId, strategy, path).
3. Use this when a command looks wrong: identify the winning layer before editing anything.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd artifact list --root .
$sdd artifact info command:speckit.specify --root .
$sdd artifact lookup <LOOKUP_ID> --root .
```

## Outputs

- Chat report; no writes

## Verify

- Stack shows a concrete winning source path.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

### `playbook-start` — Playbook Start

**Authority:** CFG — creates `.specify/playbooks/<id>.json` (or `.sdd/playbooks/` in a plan folder).

**In plain terms:** Start a stage-gated end-to-end playbook and run its first stage.

**Authority:** CFG — creates `.specify/playbooks/<id>.json` (or `.sdd/playbooks/` in a plan folder).

## Purpose

Start a stage-gated end-to-end playbook and run its first stage.

## Steps

1. Run `playbook list --domain <domain>` (or without a domain for all) and present options.
2. Ask which playbook, then ask every required parameter from `playbook show <id>`.
3. Start it with `playbook start <id> --path <project> --param key=value ...`.
4. Read the returned stage, its modes, artifacts and gate criteria.
5. Execute the stage by running each mode in order, following its mode document.
6. When the stage is complete, ask for evidence and run `playbook gate <id> --evidence "<url|path>"`.
7. Run `playbook next <id>` and repeat for the next stage. Stop at any gate the user will not pass.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd playbook list --domain software
$sdd playbook show product-zero-to-one
$sdd playbook start product-zero-to-one --path . --param product="<product>" --param stack="<stack>"
$sdd playbook gate product-zero-to-one --evidence "<proof>"
$sdd playbook next product-zero-to-one
```

## Outputs

- Playbook state file with stage and gate records
- Stage artifacts named by the catalog

## Verify

- `playbook status` shows the expected current stage; gates record evidence or an audited override.

## Rules

- One stage at a time; never start a stage before the previous gate passes.
- Hard evidence per stage gate; overrides require `--reason` verbatim.
- If a mode needs a choice, ask with the `question` tool; do not assume.

### `playbook-resume` — Playbook Resume

**Authority:** CFG — updates existing playbook state only.

**In plain terms:** Resume an in-progress playbook, show progress, and continue from the current stage.

**Authority:** CFG — updates existing playbook state only.

## Purpose

Resume an in-progress playbook, show progress, and continue from the current stage.

## Steps

1. Ask for the playbook id if multiple exist; run `playbook status`.
2. Report each stage and its status (pending/active/passed/done), plus evidence.
3. If the active stage gate is passed, run `playbook next` and continue with the next stage.
4. Otherwise execute the active stage's modes and collect gate evidence.
5. If the user wants to change playbook, start a new one instead of mutating this state.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd playbook status
$sdd playbook gate <id> --evidence "<proof>"
$sdd playbook next <id>
```

## Outputs

- Updated playbook state

## Verify

- `playbook status` reflects the new stage; no stage was skipped.

## Rules

- Do not fabricate evidence; ask for it.
- A rejected gate is a legitimate outcome; record the decision.

### `playbook-compose` — Playbook Compose

**Authority:** CFG — writes a custom playbook definition under `.playbooks/defs/`.

**In plain terms:** Compose a custom stage-gated playbook from the catalog's stage library.

**Authority:** CFG — writes a custom playbook definition under `.playbooks/defs/`.

## Purpose

Compose a custom stage-gated playbook from the catalog's stage library.

## Steps

1. Run `playbook stages` and group the stages by domain.
2. Ask which stages to include, in order (at least two; recommend setup first and closeout last).
3. Ask for a name.
4. Run `playbook compose --name "<name>" --stages a,b,c --path .`.
5. Start it with `playbook start custom-<slug> --path .` and follow its stages/gates.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd playbook stages
$sdd playbook compose --name "My Delivery Flow" --stages setup,specify,build,closeout --path .
$sdd playbook start custom-my-delivery-flow --path .
```

## Outputs

- `.playbooks/defs/custom-<slug>.json` and a normal playbook state

## Verify

- `playbook list` includes the custom playbook; `playbook start` succeeds; gates behave the same.
