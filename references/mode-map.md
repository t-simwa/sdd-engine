# SDD Engine Mode Map

How each mode is exposed through `/sdd-engine <mode>`, what it may read and write, and which
vendor prompt it follows.

Legend: **RO** read-only · **ART** writes feature artifacts · **CFG** writes project configuration ·
**SRC** may edit source code.

## Build with SDD

| Mode | Authority | Reads | Writes | Vendor prompt |
|---|---|---|---|---|
| `constitution` | ART | `assets/templates/constitution-template.md`, existing constitution | `.specify/memory/constitution.md` | `assets/commands/constitution.md` |
| `specify` | ART | spec template, constitution | `specs/NNN-slug/spec.md`, `checklists/requirements.md`, `.specify/feature.json` | `assets/commands/specify.md` |
| `clarify` | ART | `spec.md`, requirements checklist | `spec.md` (clarifications + requirements) | `assets/commands/clarify.md` |
| `plan` | ART | `spec.md`, constitution, plan template | `plan.md`, `research.md`, `data-model.md`, `contracts/`, `quickstart.md` as needed | `assets/commands/plan.md` |
| `checklist` | ART | spec/plan | `specs/NNN-slug/checklists/<domain>.md` | `assets/commands/checklist.md` |
| `tasks` | ART | spec/plan/design docs | `tasks.md` | `assets/commands/tasks.md` |
| `analyze` | RO | spec/plan/tasks | chat report only | `assets/commands/analyze.md` |
| `implement` | SRC | `tasks.md`, spec/plan, checklists | source code, `tasks.md` checkboxes | `assets/commands/implement.md` |
| `converge` | ART | spec/plan/tasks, codebase | `tasks.md` (append-only `## Phase N: Convergence`) | `assets/commands/converge.md` |

## Fix a bug (`bug` extension required)

| Mode | Authority | Reads | Writes | Vendor prompt |
|---|---|---|---|---|
| `bug-assess` | ART | bug report, codebase | `.specify/bugs/<slug>/assessment.md` | `.specify/extensions/bug/commands/speckit.bug.assess.md` |
| `bug-fix` | SRC | `assessment.md` | code, `.specify/bugs/<slug>/fix.md` | `.specify/extensions/bug/commands/speckit.bug.fix.md` |
| `bug-test` | RO | `assessment.md`, fixed code | `.specify/bugs/<slug>/test.md` | `.specify/extensions/bug/commands/speckit.bug.test.md` |

## Assess an idea (`assess` extension required)

| Mode | Authority | Writes |
|---|---|---|
| `assess-intake` | ART | `.specify/assessments/<slug>/intake.md` |
| `assess-research` | ART | `.specify/assessments/<slug>/research.md` |
| `assess-define` | ART | `.specify/assessments/<slug>/problem.md` |
| `assess-shape` | ART | `.specify/assessments/<slug>/concept.md` |
| `assess-decide` | ART | `.specify/assessments/<slug>/decision.md` |

Vendor prompts: `.specify/extensions/assess/commands/speckit.assess.<stage>.md`.

## Project setup and health

| Mode | Authority | Purpose |
|---|---|---|
| `init` | CFG | Scaffold `.specify/`, templates, scripts, default workflow |
| `status` | RO | State, feature, components, runs |
| `feature` | ART | List, create, or switch the active feature |
| `doctor` | RO | Integrity check and diagnostics |
| `upgrade` | CFG | Refresh scaffold/components, preserve modified files |
| `uninstall` | CFG | Remove engine state and components (specs preserved by default) |
| `integration` | CFG | Install/switch/upgrade the Kilo integration marker |

## Customize

| Mode | Authority | Purpose |
|---|---|---|
| `extension` | CFG | Add/remove/enable/update extensions; renders commands |
| `preset` | CFG | Layered template/command overrides with priority |
| `bundle` | CFG | Install/validate/build sets of components |
| `catalog` | CFG | Manage discovery sources per component type |
| `auth` | CFG | Inspect credential entries and test host coverage |
| `step` | CFG | Install custom workflow step packages |
| `function` | CFG | Install expression helper functions |
| `hooks` | RO | Inspect hooks registered for an event |

## Automate

| Mode | Authority | Purpose |
|---|---|---|
| `workflow` | CFG | Run/resume/inspect workflows; agent steps queued to chat |
| `overlay` | CFG | Patch installed workflows without forking |

## Inspect

| Mode | Authority | Purpose |
|---|---|---|
| `template` | RO | Resolve composed template and show its layer stack |
| `artifact` | RO | List/info/lookup every command, template, script and hook |

## Blocked actions

The engine never executes hooks, never auto-approves shell steps, and never installs a component from
a catalog source that is not marked install-allowed. Blocked outcomes are reported, not bypassed.


## Run the plan

Plan modes operate on a plan folder (one workspace per plan). State is `<plan>\.sdd\`.

| Mode | Authority | Purpose |
|---|---|---|
| `plan-init` | CFG | Import an existing plan folder into an executable workspace |
| `plan-import` | CFG | Re-parse plan documents, preserving task progress by id |
| `plan-status` | RO | Phase progress, cursor, gates, evidence, portfolio |
| `today` | ART+SRC | Execute the current day; evidence required per task |
| `close` | ART | Write the daily log and advance the cursor |
| `week` | ART | Weekly review, metrics, next-week tasks |
| `month` | ART | Monthly checkpoint for the active phase |
| `gate` | ART | Stage-gate review with evidence and an audited decision |
| `metrics` | ART | Record or inspect the twelve metrics |
| `portfolio` | CFG | Track F1–F5 and start one as its own SDD project |
| `research` | ART | Cited evidence stored with the plan |
| `doc` | CFG | Checkbox sync, progress block, TXT/PDF regeneration with backups |
| `vault` | CFG | Export the Obsidian-compatible vault |


## Playbooks

| Mode | Authority | Purpose |
|---|---|---|
| `playbook-start` | CFG | Start a catalog playbook, ask parameters, run the first stage |
| `playbook-resume` | CFG | Resume a playbook from its recorded stage and gate |

Catalog: `assets/playbooks/catalog.json` · Reference: `references/playbooks.md` · 16 playbooks,
94 stages, each with a gate and evidence requirements.
