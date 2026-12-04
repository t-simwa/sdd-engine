# SDD Engine Handbook

Complete reference for the SDD Engine. Generated from the live repo.

# SDD Engine Handbook

Every feature, mode and playbook, explained in plain language.

```mermaid
flowchart LR
  A[Idea] --> B[Constitution] --> C[Specify] --> D[Clarify] --> E[Plan]
  E --> F[Checklist] --> G[Tasks] --> H[Analyze] --> I[Implement] --> J[Converge]
  J -->|gaps| G
  J -->|clean| K[Release]
```

ASCII:

```
Idea -> Constitution -> Specify -> Clarify -> Plan -> Checklist -> Tasks
     -> Analyze -> Implement -> Converge -> (gaps? Tasks) / Release
```

## Contents

0. [Contents](00-index.md)
1. [Getting started](01-getting-started.md)
2. [Concepts and glossary](02-concepts.md)
3. [The /sdd-engine launcher](03-launcher.md)
4. [Engine CLI reference](04-cli-reference.md)
5. [Process modes: SDD, bug and idea assessment](05-process-modes.md)
6. [Project and customization modes](06-project-and-customization.md)
7. [Plan execution](07-plan-execution.md)
8. [Playbooks overview and composition](08-playbooks-overview.md)
9. [Software playbooks](09-software-playbooks.md)
10. [Business playbooks](10-business-playbooks.md)
11. [Plan playbooks](11-plan-playbooks.md)
12. [Research playbook](12-research-playbooks.md)
13. [Writing playbooks](13-writing-playbooks.md)
14. [Data playbooks](14-data-playbooks.md)
15. [Security playbooks](15-security-playbooks.md)
16. [Career and automation playbooks](16-career-automation-playbooks.md)
17. [Worked examples](17-worked-examples.md)
18. [Security and trust model](18-security-model.md)
19. [Troubleshooting and FAQ](19-troubleshooting-faq.md)
20. [Migration and upgrade](20-migration-upgrade.md)
21. [Engine internals](21-engine-internals.md)
22. [Appendices: indexes and cheat sheet](22-appendices.md)

Mermaid diagrams render on GitHub and the docs site; every diagram has an ASCII
equivalent that also renders in the PDF.



---


# 1. Getting started

## 1.1 What problem this solves

Agent work fails when it builds the wrong thing, drifts, or cannot prove what shipped. SDD Engine
fixes that with a simple loop: write what should exist, check it is clear, plan it, break it into
tasks, build, then prove it. The same engine runs long-horizon plans day by day and ships 27
stage-gated playbooks.

## 1.2 Install

Requires Python 3.11+; Windows PowerShell 5.1 works.

```powershell
cd "$env:USERPROFILE\Desktop\Vanity\Projects\sdd-engine"
python -m pip install -e ".[dev]"
./scripts/install-skill.ps1
```

The installer copies the repo to `$env:USERPROFILE\.config\kilo\skills\sdd-engine` and the launcher
to `$env:USERPROFILE\.kilo\command\sdd-engine.md`. Reload Kilo afterwards.

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd --version
```

## 1.3 First five minutes

```powershell
$sdd init . --here --integration kilocode --script ps
$sdd status
```

In Kilo type `/sdd-engine` → **Build with SDD** → **Write a feature spec**.

## 1.4 First day of a long plan

```powershell
$plan = "$env:SDD_PLANS\route-a-plan-2026"
$sdd plan $plan init --vault "$env:SDD_PLANS\career"
$sdd plan $plan today
$sdd plan $plan tick p01-w01-t1 --evidence "https://github.com/..."
$sdd plan $plan close --shipped "Toolchain installed"
```

## 1.5 When unsure

Run `/sdd-engine` and follow the menus. It asks one category question, one mode/playbook question,
then only the inputs it still needs.



---


# 2. Concepts and glossary

| Term | Plain meaning |
|---|---|
| SDD | Spec-Driven Development: decide what and why before how. |
| Mode | A focused operation such as `specify`, `gate` or `extension`. 62 exist. |
| Playbook | An end-to-end, stage-gated workflow built from modes. 27 exist. |
| Stage | One step in a playbook. 416 exist. |
| Gate | A checkpoint that passes only with evidence. |
| Evidence | A URL, path, screenshot, command output or attestation. |
| Manifest | Describes a component (extension, preset, workflow, bundle, step, function). |
| Integration | Adapter that installs commands for an agent; Kilo uses `.kilo/commands`. |
| Preset | Layered template/command overrides with priority. |
| Overlay | Patch for an installed workflow, no fork. |
| Bundle | Installs several components together. |
| Catalog | List of installable components; listings are not audits. |
| Hook | Prompt surfaced before/after a step; never auto-executed. |
| Shell step | Workflow command needing per-run approval. |
| Feature | `specs/NNN-slug/` with spec, plan and tasks. |
| Plan workspace | Plan folder with `.sdd/` state. |
| Cursor | Current phase/week/day pointer. |

## 2.1 Three layers

```mermaid
flowchart TD
  P[Processes: SDD, bug, assess, playbooks] --> M[Mechanisms: templates, presets, extensions, workflows]
  M --> E[Engine: CLI, state, composition, validation]
```

ASCII:

```
Processes -> Mechanisms -> Engine
```

## 2.2 Precedence

Highest wins: project override → enabled presets → enabled extensions → core. Strategies:
`replace`, `prepend`, `append`, `wrap` (wrap needs `{{CORE}}`).

## 2.3 State files

| Path | Holds |
|---|---|
| `.specify/state.json` | project state, components, hooks, catalogs |
| `.specify/feature.json` | active feature |
| `.specify/memory/constitution.md` | principles |
| `.specify/playbooks/<id>.json` | playbook state |
| `.sdd/plan.json`, `.sdd/state.json` | plan model and progress |
| `.sdd/daily`, `weeks`, `months`, `gates` | reviews and decisions |
| `.playbooks/defs/` | custom playbooks |
| `.kilo/commands/sdd.*.md` | rendered extension commands |



---


# 3. The /sdd-engine launcher

One Kilo command opens menus. It never guesses: every missing input is asked with the question tool.

## 3.1 Flow

```mermaid
flowchart TD
  A[/sdd-engine] --> B{Mode or playbook named?}
  B -->|yes| E[Validate and run]
  B -->|no| C[Category question]
  C --> D[Mode or playbook question]
  D --> F{Missing inputs?}
  F -->|yes| G[Input questions]
  F -->|no| E
  G --> E
  E --> H{Sentinel?}
  H -->|gate| I[Ask verdict and resume]
  H -->|agent step| J[Run mode then resume]
  H -->|approval| K[Show commands and ask]
  H -->|done| L[Report files, evidence, next mode]
```

ASCII:

```
/sdd-engine -> [category] -> [mode/playbook] -> [inputs?] -> run -> sentinel -> report
```

## 3.2 Categories

| Category | Covers |
|---|---|
| Start a playbook | 27 stage-gated workflows |
| Run the plan | Today, close, week, month, gate, metrics, research |
| Plan setup and health | Import, status, portfolio, docs, vault |
| Build with SDD | Constitution, specify, clarify, plan, checklist, tasks, analyze, implement, converge |
| Fix a bug | Assess, fix, test |
| Assess an idea | Intake, research, define, shape, decide |
| Project setup and health | Init, status, features, doctor, upgrade, uninstall, integration |
| Customize | Extensions, presets, bundles, catalogs, auth, steps, functions, hooks |
| Automate | Workflows and overlays |
| Inspect | Templates and artifact inventory |

## 3.3 Fast path

```
/sdd-engine specify Build a CSV importer
/sdd-engine bug-fix slug=login-crash
/sdd-engine today
```

Unknown names fall back to the menus.

## 3.4 Sentinels

| Exit | Meaning | Launcher action |
|---|---|---|
| 0 | success | report files and evidence |
| 3 | gate paused | ask verdict, resume |
| 4 | agent step queued | perform mode, resume with output |
| 5 | shell approval needed | show commands, ask, re-run with `--approve` |
| 1 | error | report exactly; never guess |

## 3.5 Rules

Hooks are prompts; shell steps need approval; custom code needs `--trust`; no telemetry.



---


# 4. Engine CLI reference

`--root <project>` and `--json` are accepted anywhere. Success prints JSON.

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
```

## 4.1 Diagnostics

| Command | Purpose |
|---|---|
| `version` / `--version` | engine and schema versions |
| `preflight` | engine, assets, Python, network setting |
| `status` | project, feature, components, runs |
| `check` | integrity check |
| `doctor` | full diagnostics |
| `mode <name>` | resolve a mode document |
| `hooks list` / `hooks event <event>` | inspect hooks |

## 4.2 Project and features

| Command | Purpose |
|---|---|
| `init <path> --here --force --script ps|py|sh --agent kilocode --offline --preset <id> --extensions a b` | scaffold |
| `feature new "<description>" --slug --number --timestamp` | create `specs/NNN-slug/` |
| `feature list|current|switch <target>` | manage active feature |
| `upgrade --force` | refresh managed files |
| `uninstall [--remove-commands] [--remove-specs] [--yes]` | remove state |

## 4.3 Components

All six component types share `list`, `info`, `add`/`install`, `remove`, `enable`, `disable`,
`update`, `search`, `set-priority`.

| Type | Extra |
|---|---|
| `extension` | renders commands, registers hooks |
| `preset` | `resolve <name>` |
| `workflow` | `run`, `resume`, `status`, `resolve`, `overlay ...` |
| `bundle` | `validate <path>`, `build <path> --out` |
| `step` | `types` |
| `function` | Python helpers |
| `integration` | `list`, `status`, `install`, `upgrade`, `uninstall`, `use` |
| `catalog` | `list`, `add`, `remove`, `search`, `--kind` |
| `auth` | `list`, `test <host>` |
| `artifact` | `list`, `info`, `lookup` |

## 4.4 Templates and commands

`template list|resolve`, `command list|resolve`, `--raw`.

## 4.5 Playbooks

| Command | Purpose |
|---|---|
| `playbook list [--domain]` / `show <id>` | catalog |
| `playbook start <id> --path . --param k=v` | start |
| `playbook gate <id> --item c1=proof ...` | pass gate |
| `playbook next <id>` | advance |
| `playbook status [id]` | progress |
| `playbook compose --name "<name>" --stages a,b,c` | custom playbook |
| `playbook stages` | stage library |

## 4.6 Plan

| Command | Purpose |
|---|---|
| `plan <folder> init --vault <path>` / `import` | build model |
| `plan <folder> status` | progress |
| `plan <folder> today [--phase --week --day --advance]` | day pack |
| `plan <folder> tick <task> --evidence <proof> [--counter N]` | complete |
| `plan <folder> close --shipped "..." --note "..."` | daily log |
| `plan <folder> week` / `month` | reviews |
| `plan <folder> gate <n> [--decision go] [--override --reason]` | gate |
| `plan <folder> metrics [--set name --value N]` | metrics |
| `plan <folder> evidence [...]` | evidence |
| `plan <folder> days --phase N` | day packs |
| `plan <folder> doc sync|render|pdf|log` | documents |
| `plan <folder> vault` | Obsidian export |
| `plan <folder> portfolio list|init` | F1–F5 |
| `plan <folder> research ...` | cited claims |
| `doc pdf --text <file> --output <file>` | markdown to PDF |

## 4.7 Exit codes

`0` success · `1` error · `2` usage · `3` gate paused · `4` pending agent step · `5` shell approval.



---


# 5. Process modes

Follow each mode exactly. The agent reads its vendor prompt and substitutes engine calls for upstream
scripts. Standard flow: resolve → ask inputs → engine call → artifact → verify → report.

### `constitution` — Constitution

**Authority:** ART — writes `.specify/memory/constitution.md`

**In plain terms:** Establish or amend the project principles every later phase is checked against.

**Authority:** ART — writes `.specify/memory/constitution.md`

## Purpose

Establish or amend the project principles every later phase is checked against.

## Vendor prompt

Read `assets/commands/constitution.md` first. Follow its structure, tone and output rules, except where this
mode tells you to call the engine or ask a question. Ignore upstream `{SCRIPT}` and
`scripts/...` invocations.

## Steps

1. If principles were supplied in the arguments, use them. Otherwise ask with the `question` tool:
   which 4-6 principles matter (testing, error handling, dependency policy, security, compatibility)?
2. Read the vendor prompt and the current constitution if one exists.
3. Write `.specify/memory/constitution.md` with numbered Core Principles and a Governance section
   stating how amendments are made.
4. Produce the Sync Impact Report in chat: what changed and which later phases it affects.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd hooks event before_constitution --root .
$sdd template resolve constitution-template --root .
```

## Outputs

- `.specify/memory/constitution.md`

## Verify

- File exists, contains your principles, and a later `plan.md` can cite them.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

### `specify` — Specify

**Authority:** ART — writes `specs/NNN-slug/spec.md` and the requirements checklist

**In plain terms:** Turn a natural-language description into a reviewable feature specification.

**Authority:** ART — writes `specs/NNN-slug/spec.md` and the requirements checklist

## Purpose

Turn a natural-language description into a reviewable feature specification.

## Vendor prompt

Read `assets/commands/specify.md` first. Follow its structure, tone and output rules, except where this
mode tells you to call the engine or ask a question. Ignore upstream `{SCRIPT}` and
`scripts/...` invocations.

## Steps

1. Use the description supplied in the arguments. If empty, ask for it with the `question` tool.
2. Run the engine `feature new` call. It allocates `specs/NNN-slug/`, writes `spec.md` from the
   composed template, creates `checklists/requirements.md`, and records the active feature.
3. Read the vendor prompt. Fill `spec.md` from the description: prioritized user stories, edge
   cases, functional requirements with FR- IDs, key entities, measurable success criteria,
   assumptions. Mark unknowns as `[NEEDS CLARIFICATION: ...]` instead of inventing facts.
4. Review `checklists/requirements.md`; mark only what is genuinely satisfied.
5. Do not create a second feature in this run.
6. Surface the `after_specify` hooks.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd feature new "{{DESCRIPTION}}" --root .
$sdd template resolve spec-template --root .
$sdd hooks event before_specify --root .
```

## Outputs

- `specs/NNN-slug/spec.md`
- `specs/NNN-slug/checklists/requirements.md`
- `.specify/feature.json`

## Verify

- `feature list` shows the new directory; `spec.md` has no unfilled placeholder headings.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

### `clarify` — Clarify

**Authority:** ART — updates the active `spec.md`

**In plain terms:** Reduce ambiguity with up to five targeted questions and encode the answers into the spec.

**Authority:** ART — updates the active `spec.md`

## Purpose

Reduce ambiguity with up to five targeted questions and encode the answers into the spec.

## Vendor prompt

Read `assets/commands/clarify.md` first. Follow its structure, tone and output rules, except where this
mode tells you to call the engine or ask a question. Ignore upstream `{SCRIPT}` and
`scripts/...` invocations.

## Steps

1. Resolve the active feature (`feature current`). If none, ask which feature.
2. Read `spec.md`, the requirements checklist, and the vendor prompt.
3. Identify the highest-impact ambiguities (actors, limits, errors, permissions).
4. Ask up to five questions with the `question` tool, one batch. Offer concrete options where
   possible; accept free text for numbers and policies.
5. Write the answers into a Clarifications section and update the affected requirements.
6. If the answers invalidate an assumption in `checklists/requirements.md`, mark it honestly.
7. Surface `before_clarify` / `after_clarify` hooks.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd feature current --root .
$sdd hooks event before_clarify --root .
```

## Outputs

- Updated `specs/NNN-slug/spec.md`

## Verify

- Clarifications section populated; no unresolved `[NEEDS CLARIFICATION]` in the area you covered.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

### `plan` — Plan

**Authority:** ART — writes `plan.md` and design docs

**In plain terms:** Produce the technical implementation plan from the spec and the live constitution.

**Authority:** ART — writes `plan.md` and design docs

## Purpose

Produce the technical implementation plan from the spec and the live constitution.

## Vendor prompt

Read `assets/commands/plan.md` first. Follow its structure, tone and output rules, except where this
mode tells you to call the engine or ask a question. Ignore upstream `{SCRIPT}` and
`scripts/...` invocations.

## Steps

1. Resolve the active feature. If missing, ask or run `specify` first.
2. Ask for the stack and constraints if they were not supplied: language/runtime, dependencies,
   storage, entry points, testing, compatibility constraints.
3. Read `spec.md`, `.specify/memory/constitution.md`, the plan template, and the vendor prompt.
4. Write `plan.md`: Summary, Technical Context, Constitution Check (quote the real principles),
   Project Structure (concrete paths), and Complexity Tracking for any deviation.
5. Create only the design docs the plan needs: `research.md`, `data-model.md`, `contracts/`,
   `quickstart.md`. Do not invent APIs the spec does not imply.
6. Surface `before_plan` / `after_plan` hooks.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd feature current --root .
$sdd template resolve plan-template --root .
$sdd hooks event before_plan --root .
```

## Outputs

- `specs/NNN-slug/plan.md` plus any design docs

## Verify

- Constitution Check names real principles; another developer could build the same design.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

### `checklist` — Checklist

**Authority:** ART — writes a custom checklist under `checklists/`

**In plain terms:** Generate requirements-quality checks for a feature area.

**Authority:** ART — writes a custom checklist under `checklists/`

## Purpose

Generate requirements-quality checks for a feature area.

## Vendor prompt

Read `assets/commands/checklist.md` first. Follow its structure, tone and output rules, except where this
mode tells you to call the engine or ask a question. Ignore upstream `{SCRIPT}` and
`scripts/...` invocations.

## Steps

1. Resolve the active feature and read spec/plan.
2. If no focus was supplied, ask whether to do a broad pass or target an area.
3. Read the vendor prompt and write `specs/NNN-slug/checklists/<domain>.md`.
4. Items test requirement completeness, clarity and consistency, not code completion.
5. Custom checklists are reviewer-owned: never tick an item on the user's behalf.
6. Do not modify `checklists/requirements.md` (that belongs to specify/clarify).

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd feature current --root .
$sdd hooks event before_checklist --root .
```

## Outputs

- `specs/NNN-slug/checklists/<domain>.md`

## Verify

- New file exists with unticked items and a stated scope.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

### `tasks` — Tasks

**Authority:** ART — writes `tasks.md`

**In plain terms:** Break the plan into a dependency-ordered, phased task list.

**Authority:** ART — writes `tasks.md`

## Purpose

Break the plan into a dependency-ordered, phased task list.

## Vendor prompt

Read `assets/commands/tasks.md` first. Follow its structure, tone and output rules, except where this
mode tells you to call the engine or ask a question. Ignore upstream `{SCRIPT}` and
`scripts/...` invocations.

## Steps

1. Resolve the active feature; require `plan.md`.
2. Read spec, plan, design docs and the vendor prompt.
3. Write `tasks.md` with Setup, Foundational, one phase per user story in priority order, and
   Polish. Use stable task IDs (`T001`), file paths, and `[P]` markers for parallel-safe tasks.
4. Tasks must be verifiable units, not "build the app".
5. Surface the `after_tasks` hooks.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd feature current --root .
$sdd hooks event before_tasks --root .
```

## Outputs

- `specs/NNN-slug/tasks.md`

## Verify

- Every phase ends with something the user can run or observe.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

### `analyze` — Analyze

**Authority:** READ-ONLY — chat report only

**In plain terms:** Check consistency across spec, plan and tasks before implementation.

**Authority:** READ-ONLY — chat report only

## Purpose

Check consistency across spec, plan and tasks before implementation.

## Vendor prompt

Read `assets/commands/analyze.md` first. Follow its structure, tone and output rules, except where this
mode tells you to call the engine or ask a question. Ignore upstream `{SCRIPT}` and
`scripts/...` invocations.

## Steps

1. Resolve the active feature and require `spec.md`, `plan.md`, `tasks.md`.
2. Read the vendor prompt and build a requirement inventory (FR-/SC- IDs).
3. Report: uncovered requirements, orphan tasks, terminology drift, contradictions, missing
   acceptance criteria. Grade severity (high/medium/low).
4. Write nothing to disk. Offer remediations, but do not apply them.
5. If the user wants fixes, tell them which mode owns each fix (specify, clarify, plan, tasks).

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd feature current --root .
$sdd hooks event before_analyze --root .
```

## Outputs

- No files. A chat report is the deliverable.

## Verify

- Report lists concrete IDs and file paths, not vague concerns.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

### `implement` — Implement

**Authority:** SRC — edits code and `tasks.md` checkboxes

**In plain terms:** Execute `tasks.md` in dependency order, respecting phases and parallel markers.

**Authority:** SRC — edits code and `tasks.md` checkboxes

## Purpose

Execute `tasks.md` in dependency order, respecting phases and parallel markers.

## Vendor prompt

Read `assets/commands/implement.md` first. Follow its structure, tone and output rules, except where this
mode tells you to call the engine or ask a question. Ignore upstream `{SCRIPT}` and
`scripts/...` invocations.

## Steps

1. Resolve the active feature and require `tasks.md`.
2. Count checklist state: read `checklists/*.md`, report checked/unchecked counts, and ask before
   proceeding if any are unchecked. Never modify checklist markers.
3. If arguments scope the work (for example "only Setup"), honor that scope.
4. Execute tasks phase by phase. Mark a task complete only after its verification step passes.
5. Update only task checkboxes in `tasks.md`; do not rewrite task text.
6. Run the project's tests or the task's verification command; report exact output.
7. Surface the `before_implement` / `after_implement` hooks.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd feature current --root .
$sdd hooks event before_implement --root .
```

## Outputs

- Source changes, updated `tasks.md` checkboxes

## Verify

- Each completed task has evidence (command + output). Unrelated files untouched.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

### `converge` — Converge

**Authority:** ART — append-only write to `tasks.md`

**In plain terms:** Assess what was actually built and append remaining work as new tasks.

**Authority:** ART — append-only write to `tasks.md`

## Purpose

Assess what was actually built and append remaining work as new tasks.

## Vendor prompt

Read `assets/commands/converge.md` first. Follow its structure, tone and output rules, except where this
mode tells you to call the engine or ask a question. Ignore upstream `{SCRIPT}` and
`scripts/...` invocations.

## Steps

1. Resolve the active feature and require spec/plan/tasks.
2. Read the vendor prompt. Compare the codebase against the artifacts.
3. Report severity-graded findings first.
4. If gaps exist, append exactly one `## Phase N: Convergence` section to `tasks.md`. Never edit,
   reorder, renumber or delete existing tasks; never edit code.
5. If no gaps exist, leave `tasks.md` byte-identical and report `Converged`.
6. Run the project's tests before declaring success; Converged means artifact coverage, not proven
   behaviour. State that distinction in the report.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd feature current --root .
$sdd hooks event before_converge --root .
```

## Outputs

- `tasks.md` (appended tasks) or unchanged

## Verify

- Appended task count drops each pass; final pass appends nothing.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

### `bug` — Bug (router)

**Authority:** ART/SRC

**In plain terms:** Route a bug to assess, fix or test.

**Authority:** ART/SRC

## Purpose

Route a bug to assess, fix or test.

## Steps

1. Ask which stage or infer: no assessment → assess; assessment but no fix → fix; fix but no
   verification → test.
2. Resolve and follow `bug-<stage>`.
3. Never fix before an assessment exists.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd hooks list --root .
```

## Outputs

- `.specify/bugs/<slug>/`

## Verify

- Final verdict is `verified`, `partial` or `failed`, with evidence.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

### `bug-assess` — Bug Assess

**Authority:** ART — writes `.specify/bugs/<slug>/assessment.md`

**In plain terms:** Triage a bug report against the codebase and propose a remediation without editing source.

**Authority:** ART — writes `.specify/bugs/<slug>/assessment.md`

## Purpose

Triage a bug report against the codebase and propose a remediation without editing source.

## Vendor prompt

Read `.specify/extensions/bug/commands/speckit.bug.assess.md` first. Follow its structure, tone and output rules, except where this
mode tells you to call the engine or ask a question. Ignore upstream `{SCRIPT}` and
`scripts/...` invocations.

## Steps

1. Require the bug report. If it was not supplied, ask for pasted text or a URL.
2. Normalise the slug to lowercase kebab-case. If none was supplied, derive one from the symptom
   and confirm it with the `question` tool.
3. Create `.specify/bugs/<slug>/`. If `assessment.md` exists, ask before overwriting.
4. Read the vendor prompt. Judge whether the report is a real bug, locate suspected code paths,
   define a reproduction, and propose a minimal remediation.
5. Write `assessment.md`. Do not modify source code.
6. Surface `before_bug_assess` / `after_bug_assess` hooks.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd extension list --root .
$sdd hooks event before_bug_assess --root .
```

## Outputs

- `.specify/bugs/<slug>/assessment.md`

## Verify

- Assessment names concrete files and a runnable reproduction.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

## Preconditions

The `bug` extension must be installed:

```powershell
python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py" extension list --root .
```

If `bug` is absent, install it with `extension add bug` before continuing.

### `bug-fix` — Bug Fix

**Authority:** SRC — edits source, writes `.specify/bugs/<slug>/fix.md`

**In plain terms:** Apply the assessed remediation and record exactly what changed.

**Authority:** SRC — edits source, writes `.specify/bugs/<slug>/fix.md`

## Purpose

Apply the assessed remediation and record exactly what changed.

## Vendor prompt

Read `.specify/extensions/bug/commands/speckit.bug.fix.md` first. Follow its structure, tone and output rules, except where this
mode tells you to call the engine or ask a question. Ignore upstream `{SCRIPT}` and
`scripts/...` invocations.

## Steps

1. Require `assessment.md`; ask for the slug if missing.
2. Read the vendor prompt and the assessment's proposed remediation.
3. Edit only the files the assessment names. If new evidence forces wider scope, log it under
   "Deviations from Assessment".
4. Add or update a regression test when the assessment calls for it.
5. Write `fix.md` with the changed files, the rationale, and deviations.
6. Surface the `after_bug_fix` hook.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd hooks event before_bug_fix --root .
```

## Outputs

- Source changes and `.specify/bugs/<slug>/fix.md`

## Verify

- Diff matches the assessment or deviations are documented.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

## Preconditions

The `bug` extension must be installed:

```powershell
python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py" extension list --root .
```

If `bug` is absent, install it with `extension add bug` before continuing.

### `bug-test` — Bug Test

**Authority:** RO — writes only `.specify/bugs/<slug>/test.md`

**In plain terms:** Verify the reported symptom is resolved and record the verdict.

**Authority:** RO — writes only `.specify/bugs/<slug>/test.md`

## Purpose

Verify the reported symptom is resolved and record the verdict.

## Vendor prompt

Read `.specify/extensions/bug/commands/speckit.bug.test.md` first. Follow its structure, tone and output rules, except where this
mode tells you to call the engine or ask a question. Ignore upstream `{SCRIPT}` and
`scripts/...` invocations.

## Steps

1. Require `assessment.md` and the fix.
2. Read the vendor prompt. Re-run the assessment's reproduction and any added tests.
3. Record the exact commands and output in `test.md`.
4. Verdict: `verified` only if the named reproduction actually ran and passed; `partial` if a
   listed step was not exercised; `failed` otherwise. Never over-claim.
5. Surface the `after_bug_test` hook.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd hooks event before_bug_test --root .
```

## Outputs

- `.specify/bugs/<slug>/test.md`

## Verify

- Verdict is backed by commands and output in the report.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

## Preconditions

The `bug` extension must be installed:

```powershell
python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py" extension list --root .
```

If `bug` is absent, install it with `extension add bug` before continuing.

### `assess` — Assess (router)

**Authority:** ART

**In plain terms:** Route an idea assessment to the right stage.

**Authority:** ART

## Purpose

Route an idea assessment to the right stage.

## Steps

1. Ask which stage: intake, research, define, shape, decide.
2. Resolve and follow `.specify`-independent mode `assess-<stage>` from this skill.
3. Never skip `problem.md` before shape/decide; `go` requires evidence and a concept.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd extension list --root .
```

## Outputs

- Stage artifacts under `.specify/assessments/<slug>/`

## Verify

- Verdict is defensible from the artifacts.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

### `assess-intake` — Assess Intake

**Authority:** ART — writes inside `.specify/assessments/<slug>/`

**In plain terms:** Capture an idea into a structured assessment directory.

**Authority:** ART — writes inside `.specify/assessments/<slug>/`

## Purpose

Capture an idea into a structured assessment directory.

## Vendor prompt

Read `.specify/extensions/assess/commands/speckit.assess.intake.md` first. Follow its structure, tone and output rules, except where this
mode tells you to call the engine or ask a question. Ignore upstream `{SCRIPT}` and
`scripts/...` invocations.

## Steps

1. Require the idea text. Ask if missing.
2. Normalise and confirm the slug.
3. Read the vendor prompt and create `.specify/assessments/<slug>/intake.md`: the claim, the source,
   the audience, and what would count as success.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd extension list --root .
```

## Outputs

- `.specify/assessments/<slug>/intake.md`

## Verify

- The claim is testable and the slug is reused by later stages.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

## Preconditions

The `assess` extension must be installed (`extension list`; install with `extension add assess`).

### `assess-research` — Assess Research

**Authority:** ART — writes inside `.specify/assessments/<slug>/`

**In plain terms:** Gather evidence for and against the idea.

**Authority:** ART — writes inside `.specify/assessments/<slug>/`

## Purpose

Gather evidence for and against the idea.

## Vendor prompt

Read `.specify/extensions/assess/commands/speckit.assess.research.md` first. Follow its structure, tone and output rules, except where this
mode tells you to call the engine or ask a question. Ignore upstream `{SCRIPT}` and
`scripts/...` invocations.

## Steps

1. Require intake (or ask for the idea and run intake first).
2. Read the vendor prompt.
3. Gather evidence with sources; include evidence against. Mark unsourced claims `ASSUMPTION`.
4. Write `research.md` with confidence tags.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd extension list --root .
```

## Outputs

- `.specify/assessments/<slug>/research.md`

## Verify

- Every material claim has a source or an explicit assumption tag.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

## Preconditions

The `assess` extension must be installed (`extension list`; install with `extension add assess`).

### `assess-define` — Assess Define

**Authority:** ART — writes inside `.specify/assessments/<slug>/`

**In plain terms:** Define users, problem, goals, non-goals, metrics, cost of inaction.

**Authority:** ART — writes inside `.specify/assessments/<slug>/`

## Purpose

Define users, problem, goals, non-goals, metrics, cost of inaction.

## Vendor prompt

Read `.specify/extensions/assess/commands/speckit.assess.define.md` first. Follow its structure, tone and output rules, except where this
mode tells you to call the engine or ask a question. Ignore upstream `{SCRIPT}` and
`scripts/...` invocations.

## Steps

1. Read problem.md if it exists, plus intake/research.
2. Ask for any missing metric values (numbers and dates, not adjectives).
3. Write `problem.md` with measurable goals and explicit non-goals.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd extension list --root .
```

## Outputs

- `.specify/assessments/<slug>/problem.md`

## Verify

- Goals are falsifiable and non-goals are stated.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

## Preconditions

The `assess` extension must be installed (`extension list`; install with `extension add assess`).

### `assess-shape` — Assess Shape

**Authority:** ART — writes inside `.specify/assessments/<slug>/`

**In plain terms:** Compare concept-level options and trade-offs.

**Authority:** ART — writes inside `.specify/assessments/<slug>/`

## Purpose

Compare concept-level options and trade-offs.

## Vendor prompt

Read `.specify/extensions/assess/commands/speckit.assess.shape.md` first. Follow its structure, tone and output rules, except where this
mode tells you to call the engine or ask a question. Ignore upstream `{SCRIPT}` and
`scripts/...` invocations.

## Steps

1. Require `problem.md`.
2. Read the vendor prompt.
3. Write `concept.md` with at least two real options, including a "do less" option, plus appetite and
   a recommendation. Stay at concept level: no architecture, APIs or tasks.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd extension list --root .
```

## Outputs

- `.specify/assessments/<slug>/concept.md`

## Verify

- At least two distinct options; recommendation justified.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

## Preconditions

The `assess` extension must be installed (`extension list`; install with `extension add assess`).

### `assess-decide` — Assess Decide

**Authority:** ART — writes inside `.specify/assessments/<slug>/`

**In plain terms:** Record a scorecard and a go / needs-clarification / kill verdict.

**Authority:** ART — writes inside `.specify/assessments/<slug>/`

## Purpose

Record a scorecard and a go / needs-clarification / kill verdict.

## Vendor prompt

Read `.specify/extensions/assess/commands/speckit.assess.decide.md` first. Follow its structure, tone and output rules, except where this
mode tells you to call the engine or ask a question. Ignore upstream `{SCRIPT}` and
`scripts/...` invocations.

## Steps

1. Require `problem.md`; read every available assessment artifact.
2. Read the vendor prompt and score criteria strong/adequate/weak/unknown with justifications.
3. `go` requires adequate problem validity and evidence plus a shaped concept. Otherwise
   `needs-clarification` or `kill`.
4. Write `decision.md`, including an SDD handoff summary when the verdict is `go`.
5. To resolve unknowns, edit the artifacts and revise the decision; do not rerun whole stages.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd extension list --root .
```

## Outputs

- `.specify/assessments/<slug>/decision.md`

## Verify

- Verdict defensible from the artifacts alone; unknowns are named.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

## Preconditions

The `assess` extension must be installed (`extension list`; install with `extension add assess`).



---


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



---


# 7. Plan execution

## 7.1 Model

```mermaid
flowchart LR
  A[Documents] --> B[init/import] --> C[.sdd/plan.json] --> D[today]
  D --> E[tick + evidence] --> F[close] --> D
  F --> G[week/month reviews]
  C --> H[gate] -->|go| I[next phase]
  H -->|hold/recycle/kill| J[adjust]
```

ASCII:

```
Documents -> import -> model -> today -> tick(evidence) -> close -> reviews -> gate -> next phase
```

## 7.2 Daily loop

1. `status` — phase/week/day and progress.
2. `today` — tasks, proofs and time guide.
3. Do the work.
4. `tick <id> --evidence "<url|path|output>"` (add `--counter N` for quantities).
5. `close --shipped "<what exists>" --note "<one line>"`.

No evidence, no tick. Overrides need `--override --reason "<verbatim>"` and are logged.

## 7.3 Weekly/monthly

`week` writes a weekly review; `month` writes a phase checkpoint; `metrics --set` records numbers.

## 7.4 Gate

`gate <n>` holds until tasks and criteria have evidence. Add `evidence --task ... --note "<criterion>"`,
then `gate <n> --decision go`; override only with a verbatim reason.

### `plan-init` — Plan Init

**Authority:** CFG — creates `.sdd/` inside a plan folder

**In plain terms:** Import an existing long-horizon plan folder into an executable workspace.

**Authority:** CFG — creates `.sdd/` inside a plan folder

## Purpose

Import an existing long-horizon plan folder into an executable workspace.

## Steps

1. Ask which plan folder (default example: `route-a-plan-2026`) and confirm the vault path
   (`career-research\career`).
2. Run `plan init`. Report phases, weeks, tasks, checkboxes, portfolio projects, and metrics found.
3. Do not start executing tasks in this mode; end with `plan-status` and `today` as the next step.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" init --vault "$env:SDD_PLANS\career"
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" status
```

## Outputs

- `<plan>\.sdd\plan.json`, `.sdd/state.json`

## Verify

- `status` shows 12 phases and a cursor; `plan.json` lists every week and task.

## Rules

- Ask with the `question` tool for any missing folder, phase, task or evidence.
- Hard evidence is required for completion: a URL, file path, screenshot path, or command output.
- Never rewrite plan prose without the engine's backup + `--yes` path.
- Do not claim a gate passed without running the gate command.

### `plan-import` — Plan Import

**Authority:** CFG — refreshes the model, preserves progress

**In plain terms:** Re-parse plan documents after edits or gap-closure updates.

**Authority:** CFG — refreshes the model, preserves progress

## Purpose

Re-parse plan documents after edits or gap-closure updates.

## Steps

1. Ask which plan folder.
2. Warn that import re-parses docs; task completion state is preserved by task id.
3. Run `plan import` and report changed counts.
4. If ids changed because a week was renamed, show the diff and ask before ticking anything.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" import
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" status
```

## Outputs

- `.sdd/plan.json` refreshed; `.sdd/state.json` task records preserved

## Verify

- Phase/week/task counts match the documents; no completed task is lost.

## Rules

- Ask with the `question` tool for any missing folder, phase, task or evidence.
- Hard evidence is required for completion: a URL, file path, screenshot path, or command output.
- Never rewrite plan prose without the engine's backup + `--yes` path.
- Do not claim a gate passed without running the gate command.

### `plan-status` — Plan Status

**Authority:** READ-ONLY

**In plain terms:** Show phase progress, cursor, gate decisions, metrics and projects.

**Authority:** READ-ONLY

## Purpose

Show phase progress, cursor, gate decisions, metrics and projects.

## Steps

1. Run `plan status`.
2. Report: current phase/week/day, tasks done per phase, gate decisions, evidence count, portfolio.
3. Name the next action: `today` if a phase is active, `gate` if the phase is complete.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" status
```

## Outputs

- Chat report only

## Verify

- Numbers match `.sdd/state.json`; no files changed.

## Rules

- Ask with the `question` tool for any missing folder, phase, task or evidence.
- Hard evidence is required for completion: a URL, file path, screenshot path, or command output.
- Never rewrite plan prose without the engine's backup + `--yes` path.
- Do not claim a gate passed without running the gate command.

### `today` — Today

**Authority:** ART + SRC — executes the day's plan

**In plain terms:** Produce and execute today's task list from the active phase/week/day.

**Authority:** ART + SRC — executes the day's plan

## Purpose

Produce and execute today's task list from the active phase/week/day.

## Steps

1. Run `plan today` (optionally `--phase/--week/--day`). Read `.sdd/context/current.md`.
2. Show the tasks and the day-script time guide. Ask which tasks were actually done.
3. For each completed task, tick with hard evidence:
   `plan tick <id> --evidence "<url|path|output>" [--counter N]`.
4. If a task has no evidence, ask; use `--override --reason` only with explicit consent.
5. Run `plan close --shipped "<what exists now>" --note "<one line>"` to write the daily log and
   advance the cursor.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" today
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" tick p01-w01-t1 --evidence "https://github.com/..."
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" close --shipped "Git, Node, Python installed" --note "Setup day" 
```

## Outputs

- `.sdd/context/current.md`, `.sdd/daily/YYYY-MM-DD.md`, updated task state

## Verify

- Every completed task has an evidence entry; the cursor moved one day.

## Rules

- Ask with the `question` tool for any missing folder, phase, task or evidence.
- Hard evidence is required for completion: a URL, file path, screenshot path, or command output.
- Never rewrite plan prose without the engine's backup + `--yes` path.
- Do not claim a gate passed without running the gate command.

### `close` — Close Day

**Authority:** ART — writes the daily log

**In plain terms:** Close the current day without re-planning it.

**Authority:** ART — writes the daily log

## Purpose

Close the current day without re-planning it.

## Steps

1. Ask for one line of shipped evidence and an optional note.
2. Run `plan close`; report completed vs pending and the next cursor day.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" close --shipped "<shipped>" --note "<note>" 
```

## Outputs

- `.sdd/daily/YYYY-MM-DD.md`

## Verify

- Daily note exists and lists completed/pending tasks.

## Rules

- Ask with the `question` tool for any missing folder, phase, task or evidence.
- Hard evidence is required for completion: a URL, file path, screenshot path, or command output.
- Never rewrite plan prose without the engine's backup + `--yes` path.
- Do not claim a gate passed without running the gate command.

### `week` — Weekly Review

**Authority:** ART — writes the weekly note

**In plain terms:** Review the week, record metrics, and set next week's focus.

**Authority:** ART — writes the weekly note

## Purpose

Review the week, record metrics, and set next week's focus.

## Steps

1. Run `plan week` and show completed/pending/evidence.
2. Ask the four review questions from file 14 (shipped, numbers, learning, constraint).
3. Set each metric the user reported: `plan metrics --set "<name>" --value N`.
4. Append the review text with `plan doc log --text "..."`; export the vault if asked.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" week
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" metrics --set "Monthly income" --value 0
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" doc log --text "<review>"
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" vault
```

## Outputs

- `.sdd/weeks/phase-NN-wNN.md`, metrics entries, vault weekly note

## Verify

- Weekly note exists; metrics updated; next week's tasks identified.

## Rules

- Ask with the `question` tool for any missing folder, phase, task or evidence.
- Hard evidence is required for completion: a URL, file path, screenshot path, or command output.
- Never rewrite plan prose without the engine's backup + `--yes` path.
- Do not claim a gate passed without running the gate command.

### `month` — Monthly Checkpoint

**Authority:** ART

**In plain terms:** Summarise the phase, metrics and decisions for the month.

**Authority:** ART

## Purpose

Summarise the phase, metrics and decisions for the month.

## Steps

1. Run `plan month`.
2. Show phase progress, gate criteria, metric snapshot and any overrides.
3. Ask whether to refresh the vault and which decisions to record.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" month
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" vault
```

## Outputs

- `.sdd/months/phase-NN-mNN.md`

## Verify

- Monthly note exists and matches current progress.

## Rules

- Ask with the `question` tool for any missing folder, phase, task or evidence.
- Hard evidence is required for completion: a URL, file path, screenshot path, or command output.
- Never rewrite plan prose without the engine's backup + `--yes` path.
- Do not claim a gate passed without running the gate command.

### `gate` — Gate Review

**Authority:** ART — writes a gate report

**In plain terms:** Evaluate a phase against its gate criteria and evidence, then record the decision.

**Authority:** ART — writes a gate report

## Purpose

Evaluate a phase against its gate criteria and evidence, then record the decision.

## Steps

1. Ask which phase. Run `plan gate <n>`; show tasks missing, criteria, and evidence gaps.
2. Ask for missing evidence per criterion; add it:
   `plan evidence --task "<id>" --value "<proof>" --note "<criterion text>"`.
3. Re-run `plan gate <n> --decision go`.
4. If evidence is genuinely unavailable, offer `--override --reason`; record the reason verbatim.
5. Decisions: go, hold, recycle, kill. Never advance without running the command.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" gate 1
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" gate 1 --decision go
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" gate 1 --decision go --override --reason "<reason>" 
```

## Outputs

- `.sdd/gates/phase-NN.md`, state gate record

## Verify

- Decision is recorded with counts and evidence; overrides include a reason.

## Rules

- Ask with the `question` tool for any missing folder, phase, task or evidence.
- Hard evidence is required for completion: a URL, file path, screenshot path, or command output.
- Never rewrite plan prose without the engine's backup + `--yes` path.
- Do not claim a gate passed without running the gate command.

### `metrics` — Metrics

**Authority:** ART

**In plain terms:** Record or inspect the twelve plan metrics.

**Authority:** ART

## Purpose

Record or inspect the twelve plan metrics.

## Steps

1. Ask which metric and the value (numbers, plus currency/unit if relevant).
2. Run `plan metrics --set "<name>" --value N --note "<unit/context>"`.
3. To inspect, run `plan metrics` and show the latest value per name.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" metrics
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" metrics --set "Monthly income" --value 150000 --note "KES" 
```

## Outputs

- `.sdd/state.json` metrics entries

## Verify

- New entry appears in `plan metrics` and in the monthly/weekly notes.

## Rules

- Ask with the `question` tool for any missing folder, phase, task or evidence.
- Hard evidence is required for completion: a URL, file path, screenshot path, or command output.
- Never rewrite plan prose without the engine's backup + `--yes` path.
- Do not claim a gate passed without running the gate command.

### `portfolio` — Portfolio

**Authority:** CFG — initialises production systems

**In plain terms:** Track F1–F5 systems and start each as its own SDD project.

**Authority:** CFG — initialises production systems

## Purpose

Track F1–F5 systems and start each as its own SDD project.

## Steps

1. Run `plan portfolio list` and show status/repo.
2. To start one: ask for the target path (default `D:\Projects\<slug>`) and confirm explicitly.
3. Only after confirmation run `plan portfolio init --project F1 --path <path> --yes`.
4. Then open that project and run `constitution`, `specify`, `plan`, `tasks`, `implement` with
   gates between phases.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" portfolio list
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" portfolio init --project F1 --path "D:\Projects\mcp-manifest" --yes
```

## Outputs

- New SDD project at the chosen path; `.sdd` records the repo link

## Verify

- `portfolio list` shows the repo; the target contains `.specify/`.

## Rules

- Ask with the `question` tool for any missing folder, phase, task or evidence.
- Hard evidence is required for completion: a URL, file path, screenshot path, or command output.
- Never rewrite plan prose without the engine's backup + `--yes` path.
- Do not claim a gate passed without running the gate command.

### `research` — Research

**Authority:** ART — stores citations

**In plain terms:** Collect fresh, cited evidence for a decision, gate or venture.

**Authority:** ART — stores citations

## Purpose

Collect fresh, cited evidence for a decision, gate or venture.

## Steps

1. Identify the exact question. Use the `parallel_web_search` tool with 2–3 queries, then fetch the
   highest-value sources with `parallel_web_fetch`.
2. Record each material claim: `plan research --claim "..." --url "..." --title "..." --published "YYYY-MM-DD"`.
3. Report conflicts and confidence; never present inference as fact.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" research --claim "<claim>" --url "<url>" --title "<title>" --published "2026-11-30" 
```

## Outputs

- `.sdd/state.json` research entries

## Verify

- Every claim recorded has a URL and date; gaps are named.

## Rules

- Ask with the `question` tool for any missing folder, phase, task or evidence.
- Hard evidence is required for completion: a URL, file path, screenshot path, or command output.
- Never rewrite plan prose without the engine's backup + `--yes` path.
- Do not claim a gate passed without running the gate command.

### `doc` — Plan Documents

**Authority:** CFG — writes with backups

**In plain terms:** Sync checkboxes, append a progress block, regenerate TXT/PDF.

**Authority:** CFG — writes with backups

## Purpose

Sync checkboxes, append a progress block, regenerate TXT/PDF.

## Steps

1. Explain that `sync` changes plan Markdown and always writes a backup under `.sdd/backups/`.
2. Ask for explicit confirmation before running with `--yes`.
3. `doc render` regenerates `.txt` and `.pdf` (reportlab) from the Markdown source.
4. `doc log` appends a dated entry to the engine log (not the plan prose).
5. Never rewrite prose wholesale; use `doc log` or edit manually.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" doc sync --phase 1 --yes
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" doc render --phase 1
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" doc log --text "<entry>" 
```

## Outputs

- Backups, updated markdown, regenerated `.txt`/`.pdf`

## Verify

- Backup path reported; PDF opens and contains the phase content.

## Rules

- Ask with the `question` tool for any missing folder, phase, task or evidence.
- Hard evidence is required for completion: a URL, file path, screenshot path, or command output.
- Never rewrite plan prose without the engine's backup + `--yes` path.
- Do not claim a gate passed without running the gate command.

### `vault` — Vault Export

**Authority:** CFG — writes the Obsidian vault

**In plain terms:** Export plan state into the career vault structure from file 14.

**Authority:** CFG — writes the Obsidian vault

## Purpose

Export plan state into the career vault structure from file 14.

## Steps

1. Run `plan vault`; report the path and files written.
2. The export is additive: it never deletes notes.
3. For Obsidian, open the vault folder once (`career-research\career`).

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" vault
```

## Outputs

- `career/00-inbox` … `11-decisions`, phase notes, daily/weekly notes

## Verify

- Vault contains `plan-index.md`, phase notes and the latest daily/weekly files.

## Rules

- Ask with the `question` tool for any missing folder, phase, task or evidence.
- Hard evidence is required for completion: a URL, file path, screenshot path, or command output.
- Never rewrite plan prose without the engine's backup + `--yes` path.
- Do not claim a gate passed without running the gate command.



---


# 8. Playbooks overview

A playbook is a start-to-finish workflow. Every stage ends with a gate; every gate needs evidence.
27 playbooks cover 416 stages.

## 8.1 Shape

```mermaid
flowchart LR
  S[Setup] --> A[Stage] --> G{Gate} --> B[Stage] --> H{Gate} --> Z[Closeout]
```

ASCII:

```
Setup -> Stage -> Gate -> Stage -> Gate -> ... -> Closeout
```

## 8.2 Choose or resume a project

Every started project is recorded in a machine-wide registry and mirrored in
`.specify/sdd-project.json`. New projects default to `D:\Projects\<slug>`; if unavailable, stop and ask for another path.

```powershell
$sdd playbook open product-zero-to-one
$sdd playbook open product-zero-to-one --project "<EXISTING SDD PROJECT>"
$sdd playbook new product-zero-to-one --name "..." --param product="..." --param stack="..."
$sdd playbook projects --playbook product-zero-to-one --verify
$sdd playbook dashboard
```

Resume restores the exact stage, next unanswered question, partial answers, research, brainstorms,
deferrals, gate evidence and Git checkpoint. The registry also supports pin, archive, rename,
relocate, export/import and generated project locking.

## 8.3 Run one

```powershell
$sdd playbook list --domain software
$sdd playbook show product-zero-to-one
$sdd playbook start product-zero-to-one --path . --param product="..." --param stack="..."
$sdd playbook gate product-zero-to-one --item c1="<proof>" --item c2="<proof>"
$sdd playbook next product-zero-to-one
```

## 8.3 Composition

```mermaid
flowchart LR
  V[Venture Validation] --> P[Product Zero-to-One] --> L[Launch/GTM] --> M[Micro-SaaS]
  C[Consulting] --> T[Proposal/Tender] --> F[Production Feature] --> S[Security] --> I[Incident]
  R[Research Brief] --> W[Long-form Guide] --> L
  PL[Plan Execution] --> E[Career Evidence Pack] --> L
  O[Open-Source Tool] --> S
```

## 8.4 Compose your own

```powershell
$sdd playbook stages
$sdd playbook compose --name "My Flow" --stages setup,specify,build,closeout --path .
$sdd playbook start custom-my-flow --path .
```

## 8.5 Catalog

| Domain | Playbooks |
|---|---|
| software | Product Zero-to-One, Production Feature, Open-Source Tool, Mobile App, API/SDK Platform, Frontend & Accessibility, Legacy Migration, Automation/Internal Tool |
| business | Micro-SaaS, Consulting Engagement, Proposal/Tender, Launch/GTM, Venture Validation, E-commerce Store |
| plan | Long-Horizon Plan Execution, Personal Operations |
| research | Research Brief |
| writing | Long-form Guide/Course, Content Engine |
| data | Data/ML System, AI/LLM Product, Analytics/Data Product |
| security | Security Hardening, Incident/Bug Remediation, Compliance Readiness |
| career | Career Evidence Pack |
| automation | Engine Operations |



---


# 9. Software playbooks

Every stage is gated. Complete its modes, then pass every mandatory gate item with evidence.

## Product Zero-to-One (`product-zero-to-one`)

**Why it exists:** Take a new product from validated problem to a released, measured and operable v1 using a 14-stage industry-standard lifecycle.

**Outcomes:** Validated problem, market and business case; Executable product specification, experience and architecture; Secure, tested and operable v1; Evidence-based launch and post-launch learning

**Inputs asked for:**

- `product` — What is the product and who is it for?
- `stack` — Language, framework, data store, hosting?
- `constraints` — Budget, deadline, compliance or platform constraints?
- `stage` — Resume from which stage?

**Flow:**

```
Discovery and problem framing -> Market and user research -> Business case and product strategy -> Vision, principles and engineering constitution -> Requirements and product specification -> Experience and service design -> Architecture and technical design -> Security, privacy and compliance -> Delivery plan and estimation -> Backlog, tasks and acceptance -> Build and continuous integration -> Quality assurance and evaluation -> Release and launch readiness -> Operate, measure and learn
```

### Stage 1: Discovery and problem framing

**Goal:** complete discovery and problem framing and prove it.

**Modes:** `assess-intake`, `assess-define`, `research`

**Engine calls:** `frame the outcome before proposing a solution`; `capture the customer story and the job to be done`; `separate observations, assumptions and decisions`; `record the go/continue/kill decision`

**Artifacts:** .specify/playbooks/product-zero-to-one/discovery/decision.md, .specify/playbooks/product-zero-to-one/discovery/brief.md

**Standards:** research, engineering

**Gate checklist:**

- [ ] `c1` Outcome and target customer are explicit — evidence: link, file, output, interview, decision
- [ ] `c2` Problem story is evidenced, not solution-led — evidence: link, file, output, interview, decision
- [ ] `c3` Riskiest desirability, viability, feasibility, usability and ethical assumptions are recorded — evidence: link, file, output, interview, decision
- [ ] `c4` Go/continue/kill decision and owner are recorded — evidence: link, file, output, interview, decision

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 2: Market and user research

**Goal:** complete market and user research and prove it.

**Modes:** `assess-research`, `research`, `analyze`

**Engine calls:** `design a research protocol before collecting data`; `interview users about past behaviour, not hypothetical intent`; `size the market with explicit assumptions`; `synthesise evidence into opportunities and confidence`

**Artifacts:** .specify/playbooks/product-zero-to-one/research/research-plan.md, .specify/playbooks/product-zero-to-one/research/evidence.md

**Standards:** research, data

**Gate checklist:**

- [ ] `c1` Research questions, sample and method are documented a priori — evidence: link, file, output, interview, decision
- [ ] `c2` Evidence includes at least two independent sources per critical claim — evidence: link, file, output, interview, decision
- [ ] `c3` Market sizing assumptions are explicit and reproducible — evidence: link, file, output, interview, decision
- [ ] `c4` Synthesis separates facts, interpretations and open questions — evidence: link, file, output, interview, decision

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 3: Business case and product strategy

**Goal:** complete business case and product strategy and prove it.

**Modes:** `assess-shape`, `assess-decide`, `proposal`, `research`

**Engine calls:** `define value proposition and positioning`; `model revenue, cost and unit economics`; `compare build, buy, partner and defer`; `record investment decision and guardrails`

**Artifacts:** .specify/playbooks/product-zero-to-one/business-case/business-case.md, .specify/playbooks/product-zero-to-one/business-case/model.json

**Standards:** research, consulting

**Gate checklist:**

- [ ] `c1` Value proposition and positioning are evidence-based — evidence: link, file, output, interview, decision
- [ ] `c2` Revenue, cost and unit economics have explicit assumptions — evidence: link, file, output, interview, decision
- [ ] `c3` Alternatives and opportunity cost are compared — evidence: link, file, output, interview, decision
- [ ] `c4` Investment decision, owner and guardrails are recorded — evidence: link, file, output, interview, decision

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 4: Vision, principles and engineering constitution

**Goal:** complete vision, principles and engineering constitution and prove it.

**Modes:** `constitution`, `assess-define`

**Engine calls:** `write the product vision and non-negotiable principles`; `set measurable quality attributes`; `define decision rights and governance`; `make the constitution enforceable at gates`

**Artifacts:** .specify/memory/constitution.md, .specify/playbooks/product-zero-to-one/constitution/quality-attributes.md

**Standards:** engineering, security

**Gate checklist:**

- [ ] `c1` Vision and target outcome are explicit — evidence: link, file, output, interview, decision
- [ ] `c2` Four to six principles are specific and testable — evidence: link, file, output, interview, decision
- [ ] `c3` Quality attributes and targets are measurable — evidence: link, file, output, interview, decision
- [ ] `c4` Governance, decision rights and exceptions are stated — evidence: link, file, output, interview, decision

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 5: Requirements and product specification

**Goal:** complete requirements and product specification and prove it.

**Modes:** `specify`, `clarify`, `checklist`

**Engine calls:** `write the product goal and user journeys`; `define scope, non-goals and edge cases`; `write measurable acceptance criteria`; `trace requirements to evidence and tests`

**Artifacts:** specs/001-*/spec.md, specs/001-*/checklists/requirements.md, .specify/playbooks/product-zero-to-one/requirements/traceability.md

**Standards:** engineering, research

**Gate checklist:**

- [ ] `c1` Goals, personas, journeys and scope agree — evidence: link, file, output, interview, decision
- [ ] `c2` Acceptance criteria are measurable and testable — evidence: link, file, output, interview, decision
- [ ] `c3` Edge cases, errors and non-goals are defined — evidence: link, file, output, interview, decision
- [ ] `c4` Requirements trace to evidence, design and tests — evidence: link, file, output, interview, decision

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 6: Experience and service design

**Goal:** complete experience and service design and prove it.

**Modes:** `specify`, `plan`, `checklist`

**Engine calls:** `map the end-to-end service and information architecture`; `prototype the critical journey before build`; `test usability and accessibility with representative users`; `define content, error and onboarding states`

**Artifacts:** design/journey-map.md, design/wireframes/, design/usability-report.md, design/content-style.md

**Standards:** engineering, research

**Gate checklist:**

- [ ] `c1` Critical journey and information architecture are prototyped — evidence: link, file, output, interview, decision
- [ ] `c2` Usability testing covers representative users and tasks — evidence: link, file, output, interview, decision
- [ ] `c3` Accessibility requirements are designed and tested — evidence: link, file, output, interview, decision
- [ ] `c4` Empty, loading, error and recovery states are specified — evidence: link, file, output, interview, decision

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 7: Architecture and technical design

**Goal:** complete architecture and technical design and prove it.

**Modes:** `plan`, `analyze`, `research`

**Engine calls:** `define system context, containers and components`; `choose stack and build/buy options with trade-offs`; `model data, APIs, failure modes and scale`; `record architecture decisions and technical risks`

**Artifacts:** plan.md, data-model.md, contracts/, docs/adr/, .specify/playbooks/product-zero-to-one/architecture/design-review.md

**Standards:** engineering, security, operability

**Gate checklist:**

- [ ] `c1` Context, containers, components and data flows are documented — evidence: link, file, output, interview, decision
- [ ] `c2` Stack and build/buy choices have recorded rationale — evidence: link, file, output, interview, decision
- [ ] `c3` Failure modes, capacity and cost are assessed — evidence: link, file, output, interview, decision
- [ ] `c4` Security, privacy and operability requirements are designed in — evidence: link, file, output, interview, decision

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 8: Security, privacy and compliance

**Goal:** complete security, privacy and compliance and prove it.

**Modes:** `security-review`, `assess-research`, `checklist`

**Engine calls:** `classify data and map privacy obligations`; `threat model assets, actors and abuse cases`; `define verifiable security requirements`; `plan supply-chain, vulnerability and incident controls`

**Artifacts:** .specify/playbooks/product-zero-to-one/security/threat-model.md, .specify/playbooks/product-zero-to-one/security/security-requirements.md, .specify/playbooks/product-zero-to-one/security/privacy.md

**Standards:** security, engineering

**Gate checklist:**

- [ ] `c1` Data classification and lawful basis are documented — evidence: link, file, output, interview, decision
- [ ] `c2` Threat model covers assets, actors, abuse cases and mitigations — evidence: link, file, output, interview, decision
- [ ] `c3` Security requirements map to ASVS or equivalent — evidence: link, file, output, interview, decision
- [ ] `c4` Supply chain, vulnerability and incident controls are owned — evidence: link, file, output, interview, decision

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 9: Delivery plan and estimation

**Goal:** complete delivery plan and estimation and prove it.

**Modes:** `plan`, `assess-decide`, `proposal`

**Engine calls:** `sequence the minimum outcome into milestones`; `estimate with ranges and explicit assumptions`; `define team, dependencies and decision cadence`; `set release strategy and contingency`

**Artifacts:** plan.md, .specify/playbooks/product-zero-to-one/delivery-plan/plan.md, .specify/playbooks/product-zero-to-one/delivery-plan/risk-register.md

**Standards:** engineering, consulting, release

**Gate checklist:**

- [ ] `c1` Milestones deliver measurable outcomes, not activity — evidence: link, file, output, interview, decision
- [ ] `c2` Estimates include ranges, assumptions and confidence — evidence: link, file, output, interview, decision
- [ ] `c3` Dependencies, critical path and capacity are explicit — evidence: link, file, output, interview, decision
- [ ] `c4` Release, rollback and contingency plans are approved — evidence: link, file, output, interview, decision

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 10: Backlog, tasks and acceptance

**Goal:** complete backlog, tasks and acceptance and prove it.

**Modes:** `tasks`, `checklist`, `plan`

**Engine calls:** `break outcomes into independently valuable stories`; `apply definition of ready and done`; `map tasks, owners, dependencies and tests`; `trace every task to a requirement and gate`

**Artifacts:** tasks.md, .specify/playbooks/product-zero-to-one/backlog/board.md, .specify/playbooks/product-zero-to-one/backlog/dor-dod.md

**Standards:** engineering, research

**Gate checklist:**

- [ ] `c1` Every story has a user outcome and acceptance criteria — evidence: link, file, output, interview, decision
- [ ] `c2` Definition of ready and done are applied — evidence: link, file, output, interview, decision
- [ ] `c3` Tasks have owners, estimates and dependencies — evidence: link, file, output, interview, decision
- [ ] `c4` No orphan tasks or untraceable requirements — evidence: link, file, output, interview, decision

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 11: Build and continuous integration

**Goal:** complete build and continuous integration and prove it.

**Modes:** `implement`, `converge`, `bug`, `analyze`

**Engine calls:** `establish repository, environments and development loop`; `implement in small vertical slices`; `automate build, test and security checks`; `keep main releasable and record evidence`

**Artifacts:** src/, tests/, ci/, .specify/playbooks/product-zero-to-one/build/build-log.md

**Standards:** engineering, security, release

**Gate checklist:**

- [ ] `c1` Main branch is releasable and protected — evidence: link, file, output, interview, decision
- [ ] `c2` Build, unit tests, lint and security checks are automated — evidence: link, file, output, interview, decision
- [ ] `c3` Changes are reviewed and traceable to tasks — evidence: link, file, output, interview, decision
- [ ] `c4` Build artifacts are reproducible and provenance is recorded — evidence: link, file, output, interview, decision

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 12: Quality assurance and evaluation

**Goal:** complete quality assurance and evaluation and prove it.

**Modes:** `converge`, `bug-test`, `checklist`, `metrics`

**Engine calls:** `define the test strategy and coverage model`; `run functional, accessibility, performance and security tests`; `validate with users and acceptance criteria`; `record defects, risks and exit decision`

**Artifacts:** tests/, .specify/playbooks/product-zero-to-one/qa/test-plan.md, .specify/playbooks/product-zero-to-one/qa/test-report.md

**Standards:** engineering, security, operability

**Gate checklist:**

- [ ] `c1` Test strategy covers unit, integration, end-to-end and non-functional risks — evidence: link, file, output, interview, decision
- [ ] `c2` Acceptance criteria and accessibility are verified — evidence: link, file, output, interview, decision
- [ ] `c3` Defects are triaged with severity and owners — evidence: link, file, output, interview, decision
- [ ] `c4` Exit criteria and residual risk are approved — evidence: link, file, output, interview, decision

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 13: Release and launch readiness

**Goal:** complete release and launch readiness and prove it.

**Modes:** `deploy`, `publish`, `checklist`, `postmortem`

**Engine calls:** `confirm production readiness across product, security and operations`; `prepare deployment, rollback and support`; `align launch, pricing, messaging and legal`; `run go/no-go and record the decision`

**Artifacts:** CHANGELOG.md, .specify/playbooks/product-zero-to-one/release/release-plan.md, .specify/playbooks/product-zero-to-one/release/runbook.md, .specify/playbooks/product-zero-to-one/release/go-no-go.md

**Standards:** release, operability, security

**Gate checklist:**

- [ ] `c1` Production readiness review is complete — evidence: link, file, output, interview, decision
- [ ] `c2` Deployment, rollback and backup are rehearsed — evidence: link, file, output, interview, decision
- [ ] `c3` Support, monitoring and on-call are ready — evidence: link, file, output, interview, decision
- [ ] `c4` Launch messaging, pricing and legal approvals are complete — evidence: link, file, output, interview, decision

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 14: Operate, measure and learn

**Goal:** complete operate, measure and learn and prove it.

**Modes:** `operate`, `metrics`, `postmortem`, `close`

**Engine calls:** `monitor customer, reliability and cost outcomes`; `run incidents and retrospectives`; `compare outcomes with the business case`; `decide to scale, iterate, pause or retire`

**Artifacts:** .specify/playbooks/product-zero-to-one/operate/slo.md, .specify/playbooks/product-zero-to-one/operate/post-launch-review.md, CHANGELOG.md

**Standards:** operability, maintenance, data

**Gate checklist:**

- [ ] `c1` SLIs, SLOs, alerts and error budgets are live — evidence: link, file, output, interview, decision
- [ ] `c2` Incident and postmortem process is operating — evidence: link, file, output, interview, decision
- [ ] `c3` Outcomes are compared with the business case — evidence: link, file, output, interview, decision
- [ ] `c4` Next investment decision and owner are recorded — evidence: link, file, output, interview, decision

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

**Next:** launch-gtm, micro-saas, security-hardening, plan-execution

## Production Feature (`production-feature`)

**Why it exists:** Ship one significant feature into an existing production codebase safely.

**Outcomes:** Spec-anchored implementation; Tests and CI green; Release and rollback evidence

**Inputs asked for:**

- `feature` — What feature and which repo?
- `risk` — What can break: money, data, auth, availability?

**Flow:**

```
Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Baseline and risk -> Specify and clarify -> Plan, checklist, tasks -> Implement -> Verify -> Release -> Performance and capacity -> Close out and hand over -> Performance and capacity -> Close out and hand over -> Performance and capacity -> Close out and hand over -> Performance and capacity -> Close out and hand over -> Performance and capacity -> Close out and hand over -> Performance and capacity -> Close out and hand over
```

### Stage 1: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `init`, `feature`, `status`, `template`

**Engine calls:** `init . --script ps`; `feature new <name>`; `template resolve plan-template`

**Artifacts:** .specify/state.json, .specify/templates/, specs/

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Project initialized — evidence: link, file, output
- [ ] `c2` Active feature recorded — evidence: link, file, output
- [ ] `c3` Template stack resolves — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 2: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `init`, `feature`, `status`, `template`

**Engine calls:** `init . --script ps`; `feature new <name>`; `template resolve plan-template`

**Artifacts:** .specify/state.json, .specify/templates/, specs/

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Project initialized — evidence: link, file, output
- [ ] `c2` Active feature recorded — evidence: link, file, output
- [ ] `c3` Template stack resolves — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 3: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `init`, `feature`, `status`, `template`

**Engine calls:** `init . --script ps`; `feature new <name>`; `template resolve plan-template`

**Artifacts:** .specify/state.json, .specify/templates/, specs/

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Project initialized — evidence: link, file, output
- [ ] `c2` Active feature recorded — evidence: link, file, output
- [ ] `c3` Template stack resolves — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 4: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `init`, `feature`, `status`, `template`

**Engine calls:** `init . --script ps`; `feature new <name>`; `template resolve plan-template`

**Artifacts:** .specify/state.json, .specify/templates/, specs/

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Project initialized — evidence: link, file, output
- [ ] `c2` Active feature recorded — evidence: link, file, output
- [ ] `c3` Template stack resolves — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 5: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `init`, `feature`, `status`, `template`

**Engine calls:** `init . --script ps`; `feature new <name>`; `template resolve plan-template`

**Artifacts:** .specify/state.json, .specify/templates/, specs/

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Project initialized — evidence: link, file, output
- [ ] `c2` Active feature recorded — evidence: link, file, output
- [ ] `c3` Template stack resolves — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 6: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `init`, `feature`, `status`, `template`

**Engine calls:** `init . --script ps`; `feature new <name>`; `template resolve plan-template`

**Artifacts:** .specify/state.json, .specify/templates/, specs/

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Project initialized — evidence: link, file, output
- [ ] `c2` Active feature recorded — evidence: link, file, output
- [ ] `c3` Template stack resolves — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 7: Baseline and risk

**Goal:** complete baseline and risk and prove it.

**Modes:** `status`, `analyze`

**Engine calls:** `read repo state`; `risk note`

**Artifacts:** risk-note.md

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Affected paths identified — evidence: link, file, output
- [ ] `c2` Risk class recorded — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 8: Specify and clarify

**Goal:** complete specify and clarify and prove it.

**Modes:** `specify`, `clarify`

**Engine calls:** `write spec`; `resolve ambiguity`

**Artifacts:** specs/00N-*/spec.md

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Acceptance criteria — evidence: link, file, output
- [ ] `c2` Edge cases — evidence: link, file, output
- [ ] `c3` Non-goals — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 9: Plan, checklist, tasks

**Goal:** complete plan, checklist, tasks and prove it.

**Modes:** `plan`, `checklist`, `tasks`, `analyze`

**Engine calls:** `design`; `task breakdown`; `consistency pass`

**Artifacts:** plan.md, tasks.md, checklists/

**Standards:** engineering, security

**Gate checklist:**

- [ ] `c1` Constitution check — evidence: link, file, output
- [ ] `c2` Traceability complete — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 10: Implement

**Goal:** complete implement and prove it.

**Modes:** `implement`

**Engine calls:** `phase-scoped work`; `tests`

**Artifacts:** code, tests

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Tests added for new logic — evidence: link, file, output
- [ ] `c2` No unrelated changes — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 11: Verify

**Goal:** complete verify and prove it.

**Modes:** `bug-test`, `converge`, `security-review`

**Engine calls:** `regression tests`; `convergence`; `focused security review`

**Artifacts:** test evidence, converge result

**Standards:** engineering, security

**Gate checklist:**

- [ ] `c1` Reproduction passes — evidence: link, file, output
- [ ] `c2` No critical findings — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 12: Release

**Goal:** complete release and prove it.

**Modes:** `deploy`, `operate`

**Engine calls:** `staged rollout`; `smoke`; `rollback`

**Artifacts:** release notes, rollback plan

**Standards:** release, operability

**Gate checklist:**

- [ ] `c1` CI green — evidence: link, file, output
- [ ] `c2` Smoke passes — evidence: link, file, output
- [ ] `c3` Rollback ready — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 13: Performance and capacity

**Goal:** complete performance and capacity and prove it.

**Modes:** `deploy`, `operate`

**Engine calls:** `define latency/throughput budgets`; `load test`; `capacity plan`

**Artifacts:** perf-budget.md, load-test-report.md

**Standards:** operability

**Gate checklist:**

- [ ] `c1` Budgets met under peak — evidence: link, file, output
- [ ] `c2` Capacity headroom recorded — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 14: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 15: Performance and capacity

**Goal:** complete performance and capacity and prove it.

**Modes:** `deploy`, `operate`

**Engine calls:** `define latency/throughput budgets`; `load test`; `capacity plan`

**Artifacts:** perf-budget.md, load-test-report.md

**Standards:** operability

**Gate checklist:**

- [ ] `c1` Budgets met under peak — evidence: link, file, output
- [ ] `c2` Capacity headroom recorded — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 16: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 17: Performance and capacity

**Goal:** complete performance and capacity and prove it.

**Modes:** `deploy`, `operate`

**Engine calls:** `define latency/throughput budgets`; `load test`; `capacity plan`

**Artifacts:** perf-budget.md, load-test-report.md

**Standards:** operability

**Gate checklist:**

- [ ] `c1` Budgets met under peak — evidence: link, file, output
- [ ] `c2` Capacity headroom recorded — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 18: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 19: Performance and capacity

**Goal:** complete performance and capacity and prove it.

**Modes:** `deploy`, `operate`

**Engine calls:** `define latency/throughput budgets`; `load test`; `capacity plan`

**Artifacts:** perf-budget.md, load-test-report.md

**Standards:** operability

**Gate checklist:**

- [ ] `c1` Budgets met under peak — evidence: link, file, output
- [ ] `c2` Capacity headroom recorded — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 20: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 21: Performance and capacity

**Goal:** complete performance and capacity and prove it.

**Modes:** `deploy`, `operate`

**Engine calls:** `define latency/throughput budgets`; `load test`; `capacity plan`

**Artifacts:** perf-budget.md, load-test-report.md

**Standards:** operability

**Gate checklist:**

- [ ] `c1` Budgets met under peak — evidence: link, file, output
- [ ] `c2` Capacity headroom recorded — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 22: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 23: Performance and capacity

**Goal:** complete performance and capacity and prove it.

**Modes:** `deploy`, `operate`

**Engine calls:** `define latency/throughput budgets`; `load test`; `capacity plan`

**Artifacts:** perf-budget.md, load-test-report.md

**Standards:** operability

**Gate checklist:**

- [ ] `c1` Budgets met under peak — evidence: link, file, output
- [ ] `c2` Capacity headroom recorded — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 24: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

**Next:** incident-remediation, launch-gtm

## Open-Source Tool (`open-source-tool`)

**Why it exists:** Ship a CLI, library or dev tool with docs, releases and community surface.

**Outcomes:** Stable public API; Docs and examples; Versioned release and issue templates

**Inputs asked for:**

- `tool` — What tool and who is the user?
- `license` — License and governance model?

**Flow:**

```
Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Specify the interface -> Build and test -> Document -> Release -> Community surface -> Maintain -> Community and DevRel -> Close out and hand over -> Community and DevRel -> Close out and hand over -> Community and DevRel -> Close out and hand over -> Community and DevRel -> Close out and hand over -> Community and DevRel -> Close out and hand over -> Community and DevRel -> Close out and hand over
```

### Stage 1: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `init`, `feature`, `status`, `template`

**Engine calls:** `init . --script ps`; `feature new <name>`; `template resolve plan-template`

**Artifacts:** .specify/state.json, .specify/templates/, specs/

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Project initialized — evidence: link, file, output
- [ ] `c2` Active feature recorded — evidence: link, file, output
- [ ] `c3` Template stack resolves — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 2: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `init`, `feature`, `status`, `template`

**Engine calls:** `init . --script ps`; `feature new <name>`; `template resolve plan-template`

**Artifacts:** .specify/state.json, .specify/templates/, specs/

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Project initialized — evidence: link, file, output
- [ ] `c2` Active feature recorded — evidence: link, file, output
- [ ] `c3` Template stack resolves — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 3: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `init`, `feature`, `status`, `template`

**Engine calls:** `init . --script ps`; `feature new <name>`; `template resolve plan-template`

**Artifacts:** .specify/state.json, .specify/templates/, specs/

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Project initialized — evidence: link, file, output
- [ ] `c2` Active feature recorded — evidence: link, file, output
- [ ] `c3` Template stack resolves — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 4: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `init`, `feature`, `status`, `template`

**Engine calls:** `init . --script ps`; `feature new <name>`; `template resolve plan-template`

**Artifacts:** .specify/state.json, .specify/templates/, specs/

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Project initialized — evidence: link, file, output
- [ ] `c2` Active feature recorded — evidence: link, file, output
- [ ] `c3` Template stack resolves — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 5: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `init`, `feature`, `status`, `template`

**Engine calls:** `init . --script ps`; `feature new <name>`; `template resolve plan-template`

**Artifacts:** .specify/state.json, .specify/templates/, specs/

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Project initialized — evidence: link, file, output
- [ ] `c2` Active feature recorded — evidence: link, file, output
- [ ] `c3` Template stack resolves — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 6: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `init`, `feature`, `status`, `template`

**Engine calls:** `init . --script ps`; `feature new <name>`; `template resolve plan-template`

**Artifacts:** .specify/state.json, .specify/templates/, specs/

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Project initialized — evidence: link, file, output
- [ ] `c2` Active feature recorded — evidence: link, file, output
- [ ] `c3` Template stack resolves — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 7: Specify the interface

**Goal:** complete specify the interface and prove it.

**Modes:** `specify`, `plan`

**Engine calls:** `CLI/API contract, non-goals`

**Artifacts:** spec.md, plan.md

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Public surface named — evidence: link, file, output
- [ ] `c2` Compatibility policy — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 8: Build and test

**Goal:** complete build and test and prove it.

**Modes:** `implement`, `converge`

**Engine calls:** `implementation, fixtures, tests`

**Artifacts:** code, tests

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Tests cover failure paths — evidence: link, file, output
- [ ] `c2` Cross-platform check — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 9: Document

**Goal:** complete document and prove it.

**Modes:** `editorial-review`, `doc`

**Engine calls:** `README, usage, examples, ADR`

**Artifacts:** README.md, docs/

**Standards:** documentation, editorial

**Gate checklist:**

- [ ] `c1` Stranger can install and run — evidence: link, file, output
- [ ] `c2` Examples tested — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 10: Release

**Goal:** complete release and prove it.

**Modes:** `deploy`, `publish`

**Engine calls:** `SemVer, changelog, artifacts, provenance`

**Artifacts:** CHANGELOG.md, release notes

**Standards:** release, security

**Gate checklist:**

- [ ] `c1` Tag and artifacts verified — evidence: link, file, output
- [ ] `c2` Install path tested — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 11: Community surface

**Goal:** complete community surface and prove it.

**Modes:** `publish`, `case-study`

**Engine calls:** `issue templates, contributing, security policy`

**Artifacts:** CONTRIBUTING.md, SECURITY.md

**Standards:** maintenance

**Gate checklist:**

- [ ] `c1` Contribution path documented — evidence: link, file, output
- [ ] `c2` Triage policy — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 12: Maintain

**Goal:** complete maintain and prove it.

**Modes:** `operate`, `postmortem`

**Engine calls:** `release cadence, deprecation, upgrade notes`

**Artifacts:** MAINTENANCE.md

**Standards:** maintenance

**Gate checklist:**

- [ ] `c1` Owner named — evidence: link, file, output
- [ ] `c2` Upgrade policy written — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 13: Community and DevRel

**Goal:** complete community and devrel and prove it.

**Modes:** `publish`, `case-study`

**Engine calls:** `contribution funnel, events, advocacy`

**Artifacts:** COMMUNITY.md

**Standards:** maintenance

**Gate checklist:**

- [ ] `c1` Contribution path tested — evidence: link, file, output
- [ ] `c2` Response commitments stated — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 14: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 15: Community and DevRel

**Goal:** complete community and devrel and prove it.

**Modes:** `publish`, `case-study`

**Engine calls:** `contribution funnel, events, advocacy`

**Artifacts:** COMMUNITY.md

**Standards:** maintenance

**Gate checklist:**

- [ ] `c1` Contribution path tested — evidence: link, file, output
- [ ] `c2` Response commitments stated — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 16: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 17: Community and DevRel

**Goal:** complete community and devrel and prove it.

**Modes:** `publish`, `case-study`

**Engine calls:** `contribution funnel, events, advocacy`

**Artifacts:** COMMUNITY.md

**Standards:** maintenance

**Gate checklist:**

- [ ] `c1` Contribution path tested — evidence: link, file, output
- [ ] `c2` Response commitments stated — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 18: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 19: Community and DevRel

**Goal:** complete community and devrel and prove it.

**Modes:** `publish`, `case-study`

**Engine calls:** `contribution funnel, events, advocacy`

**Artifacts:** COMMUNITY.md

**Standards:** maintenance

**Gate checklist:**

- [ ] `c1` Contribution path tested — evidence: link, file, output
- [ ] `c2` Response commitments stated — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 20: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 21: Community and DevRel

**Goal:** complete community and devrel and prove it.

**Modes:** `publish`, `case-study`

**Engine calls:** `contribution funnel, events, advocacy`

**Artifacts:** COMMUNITY.md

**Standards:** maintenance

**Gate checklist:**

- [ ] `c1` Contribution path tested — evidence: link, file, output
- [ ] `c2` Response commitments stated — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 22: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 23: Community and DevRel

**Goal:** complete community and devrel and prove it.

**Modes:** `publish`, `case-study`

**Engine calls:** `contribution funnel, events, advocacy`

**Artifacts:** COMMUNITY.md

**Standards:** maintenance

**Gate checklist:**

- [ ] `c1` Contribution path tested — evidence: link, file, output
- [ ] `c2` Response commitments stated — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 24: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

**Next:** launch-gtm, security-hardening

## Mobile App Delivery (`mobile-app`)

**Why it exists:** Ship a mobile app through store review with privacy, accessibility and release discipline.

**Outcomes:** Store-compliant build; Device and accessibility evidence; Staged rollout

**Inputs asked for:**

- `app` — App, audience, platforms and monetisation?
- `stores` — Target stores and markets?

**Flow:**

```
Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Specify -> Build -> Device and accessibility QA -> Privacy and store compliance -> Release -> Operate -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over
```

### Stage 1: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `init`, `feature`, `status`, `template`

**Engine calls:** `init . --script ps`; `feature new <name>`; `template resolve plan-template`

**Artifacts:** .specify/state.json, .specify/templates/, specs/

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Project initialized — evidence: link, file, output
- [ ] `c2` Active feature recorded — evidence: link, file, output
- [ ] `c3` Template stack resolves — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 2: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `init`, `feature`, `status`, `template`

**Engine calls:** `init . --script ps`; `feature new <name>`; `template resolve plan-template`

**Artifacts:** .specify/state.json, .specify/templates/, specs/

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Project initialized — evidence: link, file, output
- [ ] `c2` Active feature recorded — evidence: link, file, output
- [ ] `c3` Template stack resolves — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 3: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `init`, `feature`, `status`, `template`

**Engine calls:** `init . --script ps`; `feature new <name>`; `template resolve plan-template`

**Artifacts:** .specify/state.json, .specify/templates/, specs/

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Project initialized — evidence: link, file, output
- [ ] `c2` Active feature recorded — evidence: link, file, output
- [ ] `c3` Template stack resolves — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 4: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `init`, `feature`, `status`, `template`

**Engine calls:** `init . --script ps`; `feature new <name>`; `template resolve plan-template`

**Artifacts:** .specify/state.json, .specify/templates/, specs/

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Project initialized — evidence: link, file, output
- [ ] `c2` Active feature recorded — evidence: link, file, output
- [ ] `c3` Template stack resolves — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 5: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `init`, `feature`, `status`, `template`

**Engine calls:** `init . --script ps`; `feature new <name>`; `template resolve plan-template`

**Artifacts:** .specify/state.json, .specify/templates/, specs/

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Project initialized — evidence: link, file, output
- [ ] `c2` Active feature recorded — evidence: link, file, output
- [ ] `c3` Template stack resolves — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 6: Specify

**Goal:** complete specify and prove it.

**Modes:** `specify`, `plan`

**Engine calls:** `scope, platforms, permissions`

**Artifacts:** spec.md, plan.md

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Platform scope fixed — evidence: link, file, output
- [ ] `c2` Permissions justified — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 7: Build

**Goal:** complete build and prove it.

**Modes:** `implement`, `converge`

**Engine calls:** `screens, offline/error states`

**Artifacts:** code, tests

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Core journeys work offline — evidence: link, file, output
- [ ] `c2` Tests pass — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 8: Device and accessibility QA

**Goal:** complete device and accessibility qa and prove it.

**Modes:** `bug-test`, `editorial-review`

**Engine calls:** `device matrix, VoiceOver/TalkBack, text scaling`

**Artifacts:** device-matrix.md, a11y-report.md

**Standards:** engineering, editorial

**Gate checklist:**

- [ ] `c1` Oldest and newest OS tested — evidence: link, file, output
- [ ] `c2` Screen reader journeys pass — evidence: link, file, output
- [ ] `c3` Touch targets and contrast pass — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 9: Privacy and store compliance

**Goal:** complete privacy and store compliance and prove it.

**Modes:** `security-review`

**Engine calls:** `privacy manifest, data safety, account deletion`

**Artifacts:** privacy-review.md

**Standards:** security

**Gate checklist:**

- [ ] `c1` Declarations match collection — evidence: link, file, output
- [ ] `c2` Deletion path exists — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 10: Release

**Goal:** complete release and prove it.

**Modes:** `deploy`, `publish`

**Engine calls:** `signing, staged rollout, crash symbols`

**Artifacts:** release-plan.md

**Standards:** release

**Gate checklist:**

- [ ] `c1` Signed and versioned — evidence: link, file, output
- [ ] `c2` Staged rollout set — evidence: link, file, output
- [ ] `c3` Crash reporting symbols uploaded — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 11: Operate

**Goal:** complete operate and prove it.

**Modes:** `operate`, `metrics`

**Engine calls:** `crash/ANR budgets, reviews, updates`

**Artifacts:** SLO.md

**Standards:** operability

**Gate checklist:**

- [ ] `c1` Crash/ANR thresholds — evidence: link, file, output
- [ ] `c2` Update cadence owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 12: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 13: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 14: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 15: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 16: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

**Next:** launch-gtm, production-feature

## API / SDK Platform (`api-platform`)

**Why it exists:** Design, document and release a public API or SDK with versioning and deprecation.

**Outcomes:** OpenAPI contract; SDK/docs; Versioning and deprecation policy

**Inputs asked for:**

- `surface` — API/SDK surface and consumers?
- `versioning` — Versioning and support window?

**Flow:**

```
Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Design the contract -> Build and test -> Document and publish SDK -> Release and deprecate -> Operate -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over
```

### Stage 1: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `init`, `feature`, `status`, `template`

**Engine calls:** `init . --script ps`; `feature new <name>`; `template resolve plan-template`

**Artifacts:** .specify/state.json, .specify/templates/, specs/

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Project initialized — evidence: link, file, output
- [ ] `c2` Active feature recorded — evidence: link, file, output
- [ ] `c3` Template stack resolves — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 2: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `init`, `feature`, `status`, `template`

**Engine calls:** `init . --script ps`; `feature new <name>`; `template resolve plan-template`

**Artifacts:** .specify/state.json, .specify/templates/, specs/

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Project initialized — evidence: link, file, output
- [ ] `c2` Active feature recorded — evidence: link, file, output
- [ ] `c3` Template stack resolves — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 3: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `init`, `feature`, `status`, `template`

**Engine calls:** `init . --script ps`; `feature new <name>`; `template resolve plan-template`

**Artifacts:** .specify/state.json, .specify/templates/, specs/

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Project initialized — evidence: link, file, output
- [ ] `c2` Active feature recorded — evidence: link, file, output
- [ ] `c3` Template stack resolves — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 4: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `init`, `feature`, `status`, `template`

**Engine calls:** `init . --script ps`; `feature new <name>`; `template resolve plan-template`

**Artifacts:** .specify/state.json, .specify/templates/, specs/

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Project initialized — evidence: link, file, output
- [ ] `c2` Active feature recorded — evidence: link, file, output
- [ ] `c3` Template stack resolves — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 5: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `init`, `feature`, `status`, `template`

**Engine calls:** `init . --script ps`; `feature new <name>`; `template resolve plan-template`

**Artifacts:** .specify/state.json, .specify/templates/, specs/

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Project initialized — evidence: link, file, output
- [ ] `c2` Active feature recorded — evidence: link, file, output
- [ ] `c3` Template stack resolves — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 6: Design the contract

**Goal:** complete design the contract and prove it.

**Modes:** `specify`, `plan`

**Engine calls:** `OpenAPI-first, resources, errors, pagination`

**Artifacts:** openapi.yaml, plan.md

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Contract reviewed — evidence: link, file, output
- [ ] `c2` Error model defined — evidence: link, file, output
- [ ] `c3` Versioning chosen — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 7: Build and test

**Goal:** complete build and test and prove it.

**Modes:** `implement`, `converge`

**Engine calls:** `server, SDK, contract tests`

**Artifacts:** code, tests

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Contract tests pass — evidence: link, file, output
- [ ] `c2` Backward compatibility checked — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 8: Document and publish SDK

**Goal:** complete document and publish sdk and prove it.

**Modes:** `editorial-review`, `doc`, `publish`

**Engine calls:** `reference, guides, examples, changelog`

**Artifacts:** docs/, CHANGELOG.md

**Standards:** documentation, editorial

**Gate checklist:**

- [ ] `c1` Every endpoint documented — evidence: link, file, output
- [ ] `c2` Examples tested — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 9: Release and deprecate

**Goal:** complete release and deprecate and prove it.

**Modes:** `deploy`, `publish`

**Engine calls:** `versioned release, deprecation headers, migration guide`

**Artifacts:** release-plan.md, deprecation.md

**Standards:** release

**Gate checklist:**

- [ ] `c1` Migration guide — evidence: link, file, output
- [ ] `c2` Deprecation timeline — evidence: link, file, output
- [ ] `c3` Rollback — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 10: Operate

**Goal:** complete operate and prove it.

**Modes:** `operate`, `metrics`

**Engine calls:** `usage analytics, rate limits, support`

**Artifacts:** SLO.md

**Standards:** operability

**Gate checklist:**

- [ ] `c1` Usage and error budgets — evidence: link, file, output
- [ ] `c2` Support path — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 11: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 12: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 13: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 14: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 15: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

**Next:** open-source-tool, security-hardening

## Frontend & Accessibility (`frontend-accessibility`)

**Why it exists:** Deliver an accessible, fast web frontend or design system to WCAG 2.2 AA.

**Outcomes:** Design tokens/components; Accessibility evidence; Performance budgets met

**Inputs asked for:**

- `product` — Pages/components and target browsers?
- `level` — WCAG level and performance budgets?

**Flow:**

```
Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Design system and flows -> Build -> Accessibility audit -> Performance -> Release -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over
```

### Stage 1: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `init`, `feature`, `status`, `template`

**Engine calls:** `init . --script ps`; `feature new <name>`; `template resolve plan-template`

**Artifacts:** .specify/state.json, .specify/templates/, specs/

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Project initialized — evidence: link, file, output
- [ ] `c2` Active feature recorded — evidence: link, file, output
- [ ] `c3` Template stack resolves — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 2: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `init`, `feature`, `status`, `template`

**Engine calls:** `init . --script ps`; `feature new <name>`; `template resolve plan-template`

**Artifacts:** .specify/state.json, .specify/templates/, specs/

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Project initialized — evidence: link, file, output
- [ ] `c2` Active feature recorded — evidence: link, file, output
- [ ] `c3` Template stack resolves — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 3: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `init`, `feature`, `status`, `template`

**Engine calls:** `init . --script ps`; `feature new <name>`; `template resolve plan-template`

**Artifacts:** .specify/state.json, .specify/templates/, specs/

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Project initialized — evidence: link, file, output
- [ ] `c2` Active feature recorded — evidence: link, file, output
- [ ] `c3` Template stack resolves — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 4: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `init`, `feature`, `status`, `template`

**Engine calls:** `init . --script ps`; `feature new <name>`; `template resolve plan-template`

**Artifacts:** .specify/state.json, .specify/templates/, specs/

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Project initialized — evidence: link, file, output
- [ ] `c2` Active feature recorded — evidence: link, file, output
- [ ] `c3` Template stack resolves — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 5: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `init`, `feature`, `status`, `template`

**Engine calls:** `init . --script ps`; `feature new <name>`; `template resolve plan-template`

**Artifacts:** .specify/state.json, .specify/templates/, specs/

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Project initialized — evidence: link, file, output
- [ ] `c2` Active feature recorded — evidence: link, file, output
- [ ] `c3` Template stack resolves — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 6: Design system and flows

**Goal:** complete design system and flows and prove it.

**Modes:** `specify`, `plan`

**Engine calls:** `tokens, components, states, responsive rules`

**Artifacts:** design-system.md, plan.md

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` States defined — evidence: link, file, output
- [ ] `c2` Responsive rules — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 7: Build

**Goal:** complete build and prove it.

**Modes:** `implement`

**Engine calls:** `components, semantics, focus management`

**Artifacts:** code, tests

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Keyboard paths work — evidence: link, file, output
- [ ] `c2` Semantics correct — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 8: Accessibility audit

**Goal:** complete accessibility audit and prove it.

**Modes:** `editorial-review`, `bug-test`

**Engine calls:** `WCAG 2.2 AA checks, screen reader, zoom`

**Artifacts:** a11y-report.md

**Standards:** editorial, engineering

**Gate checklist:**

- [ ] `c1` No critical violations — evidence: link, file, output
- [ ] `c2` Screen reader flows pass — evidence: link, file, output
- [ ] `c3` Focus and target size pass — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 9: Performance

**Goal:** complete performance and prove it.

**Modes:** `deploy`, `operate`

**Engine calls:** `LCP ≤2.5s, INP ≤200ms, CLS ≤0.1 at p75`

**Artifacts:** perf-report.md

**Standards:** operability

**Gate checklist:**

- [ ] `c1` Core Web Vitals budgets — evidence: link, file, output
- [ ] `c2` Bundle budget — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 10: Release

**Goal:** complete release and prove it.

**Modes:** `deploy`, `publish`

**Engine calls:** `staged rollout, monitoring`

**Artifacts:** release-plan.md

**Standards:** release

**Gate checklist:**

- [ ] `c1` Smoke and rollback — evidence: link, file, output
- [ ] `c2` RUM enabled — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 11: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 12: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 13: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 14: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 15: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

**Next:** launch-gtm, production-feature

## Legacy Migration (`legacy-migration`)

**Why it exists:** Replace a legacy system with controlled cutover and rollback.

**Outcomes:** Inventory and risks; Dual-run evidence; Cutover and decommission

**Inputs asked for:**

- `legacy` — Legacy system, scope and consumers?
- `target` — Target architecture and cutover constraint?

**Flow:**

```
Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Inventory -> Migration plan -> Migrate slices -> Verify dual-run -> Cut over and decommission -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over
```

### Stage 1: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `init`, `feature`, `status`, `template`

**Engine calls:** `init . --script ps`; `feature new <name>`; `template resolve plan-template`

**Artifacts:** .specify/state.json, .specify/templates/, specs/

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Project initialized — evidence: link, file, output
- [ ] `c2` Active feature recorded — evidence: link, file, output
- [ ] `c3` Template stack resolves — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 2: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `init`, `feature`, `status`, `template`

**Engine calls:** `init . --script ps`; `feature new <name>`; `template resolve plan-template`

**Artifacts:** .specify/state.json, .specify/templates/, specs/

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Project initialized — evidence: link, file, output
- [ ] `c2` Active feature recorded — evidence: link, file, output
- [ ] `c3` Template stack resolves — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 3: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `init`, `feature`, `status`, `template`

**Engine calls:** `init . --script ps`; `feature new <name>`; `template resolve plan-template`

**Artifacts:** .specify/state.json, .specify/templates/, specs/

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Project initialized — evidence: link, file, output
- [ ] `c2` Active feature recorded — evidence: link, file, output
- [ ] `c3` Template stack resolves — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 4: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `init`, `feature`, `status`, `template`

**Engine calls:** `init . --script ps`; `feature new <name>`; `template resolve plan-template`

**Artifacts:** .specify/state.json, .specify/templates/, specs/

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Project initialized — evidence: link, file, output
- [ ] `c2` Active feature recorded — evidence: link, file, output
- [ ] `c3` Template stack resolves — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 5: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `init`, `feature`, `status`, `template`

**Engine calls:** `init . --script ps`; `feature new <name>`; `template resolve plan-template`

**Artifacts:** .specify/state.json, .specify/templates/, specs/

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Project initialized — evidence: link, file, output
- [ ] `c2` Active feature recorded — evidence: link, file, output
- [ ] `c3` Template stack resolves — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 6: Inventory

**Goal:** complete inventory and prove it.

**Modes:** `analyze`, `assess-intake`

**Engine calls:** `data flows, integrations, owners, unknowns`

**Artifacts:** inventory.md

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Consumers mapped — evidence: link, file, output
- [ ] `c2` Unknowns owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 7: Migration plan

**Goal:** complete migration plan and prove it.

**Modes:** `plan`, `checklist`

**Engine calls:** `strangler slices, dual-run, rollback`

**Artifacts:** migration-plan.md

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Slice order — evidence: link, file, output
- [ ] `c2` Rollback path — evidence: link, file, output
- [ ] `c3` Success metrics — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 8: Migrate slices

**Goal:** complete migrate slices and prove it.

**Modes:** `implement`, `converge`

**Engine calls:** `adapters, data migration, parity`

**Artifacts:** code, tests

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Slice parity tests — evidence: link, file, output
- [ ] `c2` No consumer breakage — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 9: Verify dual-run

**Goal:** complete verify dual-run and prove it.

**Modes:** `bug-test`, `deploy`

**Engine calls:** `shadow traffic, reconciliation`

**Artifacts:** dual-run-report.md

**Standards:** operability

**Gate checklist:**

- [ ] `c1` Reconciliation clean — evidence: link, file, output
- [ ] `c2` Latency acceptable — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 10: Cut over and decommission

**Goal:** complete cut over and decommission and prove it.

**Modes:** `deploy`, `postmortem`

**Engine calls:** `cutover runbook, rollback, retire`

**Artifacts:** cutover.md

**Standards:** release, maintenance

**Gate checklist:**

- [ ] `c1` Cutover rehearsal — evidence: link, file, output
- [ ] `c2` Decommission approved — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 11: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 12: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 13: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 14: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 15: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

**Next:** security-hardening, production-feature



---


# 10. Business playbooks

Every stage is gated. Complete its modes, then pass every mandatory gate item with evidence.

## Micro-SaaS Business (`micro-saas`)

**Why it exists:** Build and launch a small paid product with pricing, distribution and operations.

**Outcomes:** Validated offer and pricing; Working product; Payment path and launch assets

**Inputs asked for:**

- `idea` — What is the product and who pays?
- `price` — Target price and billing model?
- `market` — Primary market and acquisition channel?

**Flow:**

```
Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Validate demand -> Define offer and pricing -> Build the product -> Launch -> Operate -> Post-launch review -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over
```

### Stage 1: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 2: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 3: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 4: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 5: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 6: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 7: Validate demand

**Goal:** complete validate demand and prove it.

**Modes:** `assess`

**Engine calls:** `research buyers, alternatives, willingness to pay`

**Artifacts:** decision.md

**Standards:** research

**Gate checklist:**

- [ ] `c1` Paid signal or strong proxy — evidence: link, file, output
- [ ] `c2` Competitor gap named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 8: Define offer and pricing

**Goal:** complete define offer and pricing and prove it.

**Modes:** `assess-shape`, `assess-decide`

**Engine calls:** `positioning, tiers, guarantees, costs`

**Artifacts:** offer.md, pricing.md

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Unit economics positive — evidence: link, file, output
- [ ] `c2` Offer testable in one sentence — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 9: Build the product

**Goal:** complete build the product and prove it.

**Modes:** `constitution`, `specify`, `plan`, `tasks`, `implement`, `converge`

**Engine calls:** `scoped MVP`

**Artifacts:** specs/001-*, code, tests

**Standards:** engineering, security

**Gate checklist:**

- [ ] `c1` MVP acceptance met — evidence: link, file, output
- [ ] `c2` Billing tested — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 10: Launch

**Goal:** complete launch and prove it.

**Modes:** `publish`, `deploy`

**Engine calls:** `landing page, demo, onboarding, terms`

**Artifacts:** launch-pack.md

**Standards:** release

**Gate checklist:**

- [ ] `c1` Payment works end to end — evidence: link, file, output
- [ ] `c2` Support channel live — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 11: Operate

**Goal:** complete operate and prove it.

**Modes:** `operate`, `metrics`

**Engine calls:** `SLOs, alerts, support, churn metrics`

**Artifacts:** runbook.md, metrics ledger

**Standards:** operability, maintenance

**Gate checklist:**

- [ ] `c1` Incident path defined — evidence: link, file, output
- [ ] `c2` Metrics reviewed weekly — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 12: Post-launch review

**Goal:** complete post-launch review and prove it.

**Modes:** `postmortem`, `assess-decide`

**Engine calls:** `retro, pricing review, roadmap`

**Artifacts:** review.md

**Standards:** maintenance

**Gate checklist:**

- [ ] `c1` Churn and conversion analyzed — evidence: link, file, output
- [ ] `c2` Next bet chosen — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 13: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 14: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 15: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 16: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 17: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 18: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

**Next:** launch-gtm, data-ml-system

## Consulting Engagement (`consulting-engagement`)

**Why it exists:** Run a paid engagement from discovery to handover without scope or payment surprises.

**Outcomes:** Signed scope with exclusions; Delivery artifacts; Handover and closure

**Inputs asked for:**

- `client` — Client, sponsor and decision-maker?
- `problem` — Problem, outcome and constraints?
- `fee` — Fee model, payment terms and start date?

**Flow:**

```
Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Discovery -> Proposal -> Contract -> Mobilize -> Deliver -> Handover -> Close -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over
```

### Stage 1: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 2: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 3: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 4: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 5: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 6: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 7: Discovery

**Goal:** complete discovery and prove it.

**Modes:** `assess-intake`, `assess-research`

**Engine calls:** `stakeholders, baseline, constraints`

**Artifacts:** discovery.md

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Problem and success metric agreed — evidence: link, file, output
- [ ] `c2` Decision-maker named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 8: Proposal

**Goal:** complete proposal and prove it.

**Modes:** `proposal`

**Engine calls:** `scope, exclusions, deliverables, price, risks`

**Artifacts:** proposal.md

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Acceptance criteria per deliverable — evidence: link, file, output
- [ ] `c2` Exclusions explicit — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 9: Contract

**Goal:** complete contract and prove it.

**Modes:** `proposal`

**Engine calls:** `SOW, payment terms, change process`

**Artifacts:** sow.md

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Signed before work — evidence: link, file, output
- [ ] `c2` Change and termination process — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 10: Mobilize

**Goal:** complete mobilize and prove it.

**Modes:** `doc`

**Engine calls:** `charter, RAID, cadence, access`

**Artifacts:** charter.md, raid.md

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Roles and cadence agreed — evidence: link, file, output
- [ ] `c2` Access and data rules — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 11: Deliver

**Goal:** complete deliver and prove it.

**Modes:** `implement`, `checklist`

**Engine calls:** `work products, reviews, status`

**Artifacts:** deliverables/, status-reports/

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Acceptance per deliverable — evidence: link, file, output
- [ ] `c2` Risks current — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 12: Handover

**Goal:** complete handover and prove it.

**Modes:** `editorial-review`, `doc`

**Engine calls:** `files, training, open actions`

**Artifacts:** handover.md

**Standards:** consulting, maintenance

**Gate checklist:**

- [ ] `c1` Client can operate it — evidence: link, file, output
- [ ] `c2` Open items owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 13: Close

**Goal:** complete close and prove it.

**Modes:** `postmortem`, `case-study`

**Engine calls:** `retro, invoice, case study`

**Artifacts:** closure.md, case-study.md

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Final payment — evidence: link, file, output
- [ ] `c2` Lessons recorded — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 14: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 15: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 16: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 17: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 18: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 19: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

**Next:** proposal-tender, case-study, launch-gtm

## Proposal / Tender Response (`proposal-tender`)

**Why it exists:** Respond to an RFP or write a high-win proposal with pricing and risk.

**Outcomes:** Requirement matrix; Solution and price; Submission-ready proposal

**Inputs asked for:**

- `buyer` — Who is the buyer and what is the deadline?
- `requirements` — Where are the requirements/scope?

**Flow:**

```
Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Parse requirements -> Shape solution -> Price -> Risk and compliance -> Submit -> Grant and funder compliance -> Close out and hand over -> Grant and funder compliance -> Close out and hand over -> Grant and funder compliance -> Close out and hand over -> Grant and funder compliance -> Close out and hand over -> Grant and funder compliance -> Close out and hand over -> Grant and funder compliance -> Close out and hand over
```

### Stage 1: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 2: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 3: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 4: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 5: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 6: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 7: Parse requirements

**Goal:** complete parse requirements and prove it.

**Modes:** `assess-intake`

**Engine calls:** `requirement matrix, evaluation criteria`

**Artifacts:** matrix.md

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Every requirement mapped — evidence: link, file, output
- [ ] `c2` Scoring criteria known — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 8: Shape solution

**Goal:** complete shape solution and prove it.

**Modes:** `assess-shape`

**Engine calls:** `approach, team, timeline`

**Artifacts:** solution.md

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Approach answers criteria — evidence: link, file, output
- [ ] `c2` Assumptions listed — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 9: Price

**Goal:** complete price and prove it.

**Modes:** `proposal`

**Engine calls:** `cost model, margin, options`

**Artifacts:** pricing.md

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Margin acceptable — evidence: link, file, output
- [ ] `c2` Options priced — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 10: Risk and compliance

**Goal:** complete risk and compliance and prove it.

**Modes:** `security-review`, `checklist`

**Engine calls:** `risks, dependencies, compliance`

**Artifacts:** risk.md

**Standards:** consulting, security

**Gate checklist:**

- [ ] `c1` Knock-out risks addressed — evidence: link, file, output
- [ ] `c2` Compliance evidence — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 11: Submit

**Goal:** complete submit and prove it.

**Modes:** `editorial-review`, `doc`

**Engine calls:** `final proposal and appendix`

**Artifacts:** proposal.pdf

**Standards:** editorial

**Gate checklist:**

- [ ] `c1` Requirement coverage complete — evidence: link, file, output
- [ ] `c2` Editorial pass — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 12: Grant and funder compliance

**Goal:** complete grant and funder compliance and prove it.

**Modes:** `checklist`, `proposal`

**Engine calls:** `map funder criteria to evidence`; `eligibility and co-funding`

**Artifacts:** funder-matrix.md

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Eligibility proven — evidence: link, file, output
- [ ] `c2` Every criterion mapped — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 13: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 14: Grant and funder compliance

**Goal:** complete grant and funder compliance and prove it.

**Modes:** `checklist`, `proposal`

**Engine calls:** `map funder criteria to evidence`; `eligibility and co-funding`

**Artifacts:** funder-matrix.md

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Eligibility proven — evidence: link, file, output
- [ ] `c2` Every criterion mapped — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 15: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 16: Grant and funder compliance

**Goal:** complete grant and funder compliance and prove it.

**Modes:** `checklist`, `proposal`

**Engine calls:** `map funder criteria to evidence`; `eligibility and co-funding`

**Artifacts:** funder-matrix.md

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Eligibility proven — evidence: link, file, output
- [ ] `c2` Every criterion mapped — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 17: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 18: Grant and funder compliance

**Goal:** complete grant and funder compliance and prove it.

**Modes:** `checklist`, `proposal`

**Engine calls:** `map funder criteria to evidence`; `eligibility and co-funding`

**Artifacts:** funder-matrix.md

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Eligibility proven — evidence: link, file, output
- [ ] `c2` Every criterion mapped — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 19: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 20: Grant and funder compliance

**Goal:** complete grant and funder compliance and prove it.

**Modes:** `checklist`, `proposal`

**Engine calls:** `map funder criteria to evidence`; `eligibility and co-funding`

**Artifacts:** funder-matrix.md

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Eligibility proven — evidence: link, file, output
- [ ] `c2` Every criterion mapped — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 21: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 22: Grant and funder compliance

**Goal:** complete grant and funder compliance and prove it.

**Modes:** `checklist`, `proposal`

**Engine calls:** `map funder criteria to evidence`; `eligibility and co-funding`

**Artifacts:** funder-matrix.md

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Eligibility proven — evidence: link, file, output
- [ ] `c2` Every criterion mapped — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 23: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

**Next:** consulting-engagement, production-feature

## Launch / Go-to-Market (`launch-gtm`)

**Why it exists:** Launch a product, service or profile with assets, channels and measurement.

**Outcomes:** Positioning and assets; Channel plan; Launch and post-launch review

**Inputs asked for:**

- `thing` — What is launching and for whom?
- `channel` — Primary channels and budget?

**Flow:**

```
Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Position -> Assets -> Channels -> Launch -> Measure -> Post-launch review -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over
```

### Stage 1: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 2: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 3: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 4: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 5: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 6: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 7: Position

**Goal:** complete position and prove it.

**Modes:** `assess-define`, `assess-shape`

**Engine calls:** `audience, promise, proof, objections`

**Artifacts:** positioning.md

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` One-sentence promise — evidence: link, file, output
- [ ] `c2` Proof assets named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 8: Assets

**Goal:** complete assets and prove it.

**Modes:** `publish`, `doc`

**Engine calls:** `landing page, demo, posts, emails`

**Artifacts:** launch-pack.md

**Standards:** editorial

**Gate checklist:**

- [ ] `c1` Claims evidence-backed — evidence: link, file, output
- [ ] `c2` Links tested — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 9: Channels

**Goal:** complete channels and prove it.

**Modes:** `plan`

**Engine calls:** `channel plan, cadence, owners`

**Artifacts:** channel-plan.md

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Channel-specific asset per channel — evidence: link, file, output
- [ ] `c2` Effort budget — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 10: Launch

**Goal:** complete launch and prove it.

**Modes:** `publish`

**Engine calls:** `publish, announce, respond`

**Artifacts:** launch-log.md

**Standards:** release

**Gate checklist:**

- [ ] `c1` All links verified — evidence: link, file, output
- [ ] `c2` Support path live — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 11: Measure

**Goal:** complete measure and prove it.

**Modes:** `metrics`, `operate`

**Engine calls:** `traffic, conversion, revenue, churn`

**Artifacts:** metrics.md

**Standards:** operability

**Gate checklist:**

- [ ] `c1` Baseline and target — evidence: link, file, output
- [ ] `c2` Instrumentation working — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 12: Post-launch review

**Goal:** complete post-launch review and prove it.

**Modes:** `postmortem`, `assess-decide`

**Engine calls:** `what worked, what next`

**Artifacts:** review.md

**Standards:** maintenance

**Gate checklist:**

- [ ] `c1` Decision on next bet — evidence: link, file, output
- [ ] `c2` Lessons recorded — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 13: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 14: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 15: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 16: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 17: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 18: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

**Next:** micro-saas, career-evidence-pack

## Venture Validation (`venture-validation`)

**Why it exists:** Decide whether an idea deserves build investment, with evidence and a kill option.

**Outcomes:** Market evidence; Unit economics; Go / pivot / kill decision

**Inputs asked for:**

- `idea` — The idea, customer and why now?
- `budget` — Time and money you would risk?

**Flow:**

```
Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Intake -> Market evidence -> Unit economics -> Decision -> Handoff -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over
```

### Stage 1: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 2: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 3: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 4: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 5: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 6: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 7: Intake

**Goal:** complete intake and prove it.

**Modes:** `assess-intake`

**Engine calls:** `claim, audience, success test`

**Artifacts:** intake.md

**Standards:** research

**Gate checklist:**

- [ ] `c1` Claim falsifiable — evidence: link, file, output
- [ ] `c2` Audience named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 8: Market evidence

**Goal:** complete market evidence and prove it.

**Modes:** `assess-research`, `research`

**Engine calls:** `demand, competitors, pricing`

**Artifacts:** research.md

**Standards:** research

**Gate checklist:**

- [ ] `c1` Two independent sources per claim — evidence: link, file, output
- [ ] `c2` Against-case included — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 9: Unit economics

**Goal:** complete unit economics and prove it.

**Modes:** `assess-shape`

**Engine calls:** `CAC, price, margin, payback`

**Artifacts:** economics.md

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Assumptions explicit — evidence: link, file, output
- [ ] `c2` Sensitivity checked — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 10: Decision

**Goal:** complete decision and prove it.

**Modes:** `assess-decide`

**Engine calls:** `scorecard and verdict`

**Artifacts:** decision.md

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Go/kill with reasons — evidence: link, file, output
- [ ] `c2` Kill criteria pre-written — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 11: Handoff

**Goal:** complete handoff and prove it.

**Modes:** `plan`

**Engine calls:** `next playbook and first milestone`

**Artifacts:** handoff.md

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Chosen playbook — evidence: link, file, output
- [ ] `c2` First gate criteria — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 12: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 13: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 14: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 15: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 16: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 17: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

**Next:** product-zero-to-one, micro-saas, consulting-engagement

## E-commerce Store (`commerce-store`)

**Why it exists:** Launch a store with payments, tax, fulfilment and refunds that survive real volume.

**Outcomes:** Checkout and tax rules; Fulfilment and refunds; PCI-scoped payments

**Inputs asked for:**

- `products` — Products, markets, currencies and volumes?
- `payments` — Payment provider and fulfilment model?

**Flow:**

```
Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Model the store -> Build -> Payments and PCI -> Fulfilment -> Launch -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over
```

### Stage 1: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 2: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 3: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 4: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 5: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 6: Model the store

**Goal:** complete model the store and prove it.

**Modes:** `specify`, `assess-shape`

**Engine calls:** `catalogue, pricing, tax, shipping`

**Artifacts:** store-spec.md

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Tax and shipping rules — evidence: link, file, output
- [ ] `c2` Refund policy — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 7: Build

**Goal:** complete build and prove it.

**Modes:** `implement`, `converge`

**Engine calls:** `catalogue, cart, checkout`

**Artifacts:** code, tests

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Checkout paths — evidence: link, file, output
- [ ] `c2` Error and retry — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 8: Payments and PCI

**Goal:** complete payments and pci and prove it.

**Modes:** `security-review`, `checklist`

**Engine calls:** `provider integration, scope reduction, 3DS`

**Artifacts:** pci-scope.md

**Standards:** security

**Gate checklist:**

- [ ] `c1` No card data touches servers — evidence: link, file, output
- [ ] `c2` Refund path tested — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 9: Fulfilment

**Goal:** complete fulfilment and prove it.

**Modes:** `operate`, `doc`

**Engine calls:** `orders, exceptions, notifications`

**Artifacts:** fulfilment.md

**Standards:** operability

**Gate checklist:**

- [ ] `c1` Exception queue — evidence: link, file, output
- [ ] `c2` Customer notifications — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 10: Launch

**Goal:** complete launch and prove it.

**Modes:** `deploy`, `publish`, `metrics`

**Engine calls:** `staged launch, monitoring, conversion`

**Artifacts:** launch-plan.md

**Standards:** release

**Gate checklist:**

- [ ] `c1` Test order end to end — evidence: link, file, output
- [ ] `c2` Monitoring and rollback — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 11: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 12: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 13: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 14: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 15: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

**Next:** launch-gtm, micro-saas



---


# 11. Plan playbooks

Every stage is gated. Complete its modes, then pass every mandatory gate item with evidence.

## Long-Horizon Plan Execution (`plan-execution`)

**Why it exists:** Execute a phased plan (Route A / Pathway / Wealth) day by day with gates and reviews.

**Outcomes:** Imported plan state; Daily execution with evidence; Phase gates and reviews

**Inputs asked for:**

- `folder` — Plan folder path
- `vault` — Vault path (default career-research\career)

**Flow:**

```
Set up the plan workspace -> Set up the plan workspace -> Set up the plan workspace -> Set up the plan workspace -> Set up the plan workspace -> Set up the plan workspace -> Import plan -> Generate day packs -> Execute days -> Weekly review -> Monthly checkpoint -> Phase gate -> Refresh and portfolio -> Close out and hand over -> Refresh and portfolio -> Close out and hand over -> Refresh and portfolio -> Close out and hand over -> Refresh and portfolio -> Close out and hand over -> Refresh and portfolio -> Close out and hand over -> Refresh and portfolio -> Close out and hand over
```

### Stage 1: Set up the plan workspace

**Goal:** complete set up the plan workspace and prove it.

**Modes:** `plan-init`, `plan-status`, `portfolio`

**Engine calls:** `plan init <folder> --vault <path>`; `plan status`; `portfolio list`

**Artifacts:** .sdd/plan.json, .sdd/state.json

**Standards:** career

**Gate checklist:**

- [ ] `c1` Plan imported — evidence: link, file, output
- [ ] `c2` Cursor and projects recorded — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 2: Set up the plan workspace

**Goal:** complete set up the plan workspace and prove it.

**Modes:** `plan-init`, `plan-status`, `portfolio`

**Engine calls:** `plan init <folder> --vault <path>`; `plan status`; `portfolio list`

**Artifacts:** .sdd/plan.json, .sdd/state.json

**Standards:** career

**Gate checklist:**

- [ ] `c1` Plan imported — evidence: link, file, output
- [ ] `c2` Cursor and projects recorded — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 3: Set up the plan workspace

**Goal:** complete set up the plan workspace and prove it.

**Modes:** `plan-init`, `plan-status`, `portfolio`

**Engine calls:** `plan init <folder> --vault <path>`; `plan status`; `portfolio list`

**Artifacts:** .sdd/plan.json, .sdd/state.json

**Standards:** career

**Gate checklist:**

- [ ] `c1` Plan imported — evidence: link, file, output
- [ ] `c2` Cursor and projects recorded — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 4: Set up the plan workspace

**Goal:** complete set up the plan workspace and prove it.

**Modes:** `plan-init`, `plan-status`, `portfolio`

**Engine calls:** `plan init <folder> --vault <path>`; `plan status`; `portfolio list`

**Artifacts:** .sdd/plan.json, .sdd/state.json

**Standards:** career

**Gate checklist:**

- [ ] `c1` Plan imported — evidence: link, file, output
- [ ] `c2` Cursor and projects recorded — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 5: Set up the plan workspace

**Goal:** complete set up the plan workspace and prove it.

**Modes:** `plan-init`, `plan-status`, `portfolio`

**Engine calls:** `plan init <folder> --vault <path>`; `plan status`; `portfolio list`

**Artifacts:** .sdd/plan.json, .sdd/state.json

**Standards:** career

**Gate checklist:**

- [ ] `c1` Plan imported — evidence: link, file, output
- [ ] `c2` Cursor and projects recorded — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 6: Set up the plan workspace

**Goal:** complete set up the plan workspace and prove it.

**Modes:** `plan-init`, `plan-status`, `portfolio`

**Engine calls:** `plan init <folder> --vault <path>`; `plan status`; `portfolio list`

**Artifacts:** .sdd/plan.json, .sdd/state.json

**Standards:** career

**Gate checklist:**

- [ ] `c1` Plan imported — evidence: link, file, output
- [ ] `c2` Cursor and projects recorded — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 7: Import plan

**Goal:** complete import plan and prove it.

**Modes:** `plan-init`

**Engine calls:** `plan init <folder> --vault <path>`

**Artifacts:** .sdd/plan.json, .sdd/state.json

**Standards:** career

**Gate checklist:**

- [ ] `c1` Phases/weeks/tasks parsed — evidence: link, file, output
- [ ] `c2` Checkboxes and projects found — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 8: Generate day packs

**Goal:** complete generate day packs and prove it.

**Modes:** `today`

**Engine calls:** `plan days --phase 1`

**Artifacts:** .sdd/days/, .sdd/context/current.md

**Standards:** career

**Gate checklist:**

- [ ] `c1` Day packs exist — evidence: link, file, output
- [ ] `c2` Context under 2 KB — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 9: Execute days

**Goal:** complete execute days and prove it.

**Modes:** `today`, `close`

**Engine calls:** `plan today`; `tick with evidence`; `close`

**Artifacts:** .sdd/daily/

**Standards:** career

**Gate checklist:**

- [ ] `c1` Every tick has evidence — evidence: link, file, output
- [ ] `c2` Daily log written — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 10: Weekly review

**Goal:** complete weekly review and prove it.

**Modes:** `week`, `metrics`

**Engine calls:** `plan week`; `metrics set`

**Artifacts:** .sdd/weeks/

**Standards:** career

**Gate checklist:**

- [ ] `c1` Metrics recorded — evidence: link, file, output
- [ ] `c2` Next week set — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 11: Monthly checkpoint

**Goal:** complete monthly checkpoint and prove it.

**Modes:** `month`

**Engine calls:** `plan month`

**Artifacts:** .sdd/months/

**Standards:** career

**Gate checklist:**

- [ ] `c1` Progress and decisions reviewed — evidence: link, file, output
- [ ] `c2` Constraints named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 12: Phase gate

**Goal:** complete phase gate and prove it.

**Modes:** `gate`

**Engine calls:** `plan gate <n> with evidence`

**Artifacts:** .sdd/gates/

**Standards:** career

**Gate checklist:**

- [ ] `c1` Criteria evidenced — evidence: link, file, output
- [ ] `c2` Decision recorded — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 13: Refresh and portfolio

**Goal:** complete refresh and portfolio and prove it.

**Modes:** `plan-import`, `plan-status`, `portfolio`, `vault`

**Engine calls:** `plan import`; `plan status`; `portfolio list`; `vault export`

**Artifacts:** .sdd/plan.json, career/

**Standards:** career

**Gate checklist:**

- [ ] `c1` Model refreshed — evidence: link, file, output
- [ ] `c2` Progress preserved — evidence: link, file, output
- [ ] `c3` Vault exported — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 14: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 15: Refresh and portfolio

**Goal:** complete refresh and portfolio and prove it.

**Modes:** `plan-import`, `plan-status`, `portfolio`, `vault`

**Engine calls:** `plan import`; `plan status`; `portfolio list`; `vault export`

**Artifacts:** .sdd/plan.json, career/

**Standards:** career

**Gate checklist:**

- [ ] `c1` Model refreshed — evidence: link, file, output
- [ ] `c2` Progress preserved — evidence: link, file, output
- [ ] `c3` Vault exported — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 16: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 17: Refresh and portfolio

**Goal:** complete refresh and portfolio and prove it.

**Modes:** `plan-import`, `plan-status`, `portfolio`, `vault`

**Engine calls:** `plan import`; `plan status`; `portfolio list`; `vault export`

**Artifacts:** .sdd/plan.json, career/

**Standards:** career

**Gate checklist:**

- [ ] `c1` Model refreshed — evidence: link, file, output
- [ ] `c2` Progress preserved — evidence: link, file, output
- [ ] `c3` Vault exported — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 18: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 19: Refresh and portfolio

**Goal:** complete refresh and portfolio and prove it.

**Modes:** `plan-import`, `plan-status`, `portfolio`, `vault`

**Engine calls:** `plan import`; `plan status`; `portfolio list`; `vault export`

**Artifacts:** .sdd/plan.json, career/

**Standards:** career

**Gate checklist:**

- [ ] `c1` Model refreshed — evidence: link, file, output
- [ ] `c2` Progress preserved — evidence: link, file, output
- [ ] `c3` Vault exported — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 20: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 21: Refresh and portfolio

**Goal:** complete refresh and portfolio and prove it.

**Modes:** `plan-import`, `plan-status`, `portfolio`, `vault`

**Engine calls:** `plan import`; `plan status`; `portfolio list`; `vault export`

**Artifacts:** .sdd/plan.json, career/

**Standards:** career

**Gate checklist:**

- [ ] `c1` Model refreshed — evidence: link, file, output
- [ ] `c2` Progress preserved — evidence: link, file, output
- [ ] `c3` Vault exported — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 22: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 23: Refresh and portfolio

**Goal:** complete refresh and portfolio and prove it.

**Modes:** `plan-import`, `plan-status`, `portfolio`, `vault`

**Engine calls:** `plan import`; `plan status`; `portfolio list`; `vault export`

**Artifacts:** .sdd/plan.json, career/

**Standards:** career

**Gate checklist:**

- [ ] `c1` Model refreshed — evidence: link, file, output
- [ ] `c2` Progress preserved — evidence: link, file, output
- [ ] `c3` Vault exported — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 24: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

**Next:** career-evidence-pack, plan-execution

## Personal Operations (`personal-operations`)

**Why it exists:** Run a personal operating system for health, finances admin and relationships without medical or financial advice.

**Outcomes:** Weekly review; Habit and admin systems; Escalation to professionals

**Inputs asked for:**

- `areas` — Areas: health, money admin, home, relationships, learning?
- `constraints` — Time, budget and non-negotiables?

**Flow:**

```
Set up the plan workspace -> Set up the plan workspace -> Set up the plan workspace -> Set up the plan workspace -> Set up the plan workspace -> Baseline -> Design routines -> Execute -> Review -> Escalate -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over
```

### Stage 1: Set up the plan workspace

**Goal:** complete set up the plan workspace and prove it.

**Modes:** `plan-init`, `plan-status`, `portfolio`

**Engine calls:** `plan init <folder> --vault <path>`; `plan status`; `portfolio list`

**Artifacts:** .sdd/plan.json, .sdd/state.json

**Standards:** career

**Gate checklist:**

- [ ] `c1` Plan imported — evidence: link, file, output
- [ ] `c2` Cursor and projects recorded — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 2: Set up the plan workspace

**Goal:** complete set up the plan workspace and prove it.

**Modes:** `plan-init`, `plan-status`, `portfolio`

**Engine calls:** `plan init <folder> --vault <path>`; `plan status`; `portfolio list`

**Artifacts:** .sdd/plan.json, .sdd/state.json

**Standards:** career

**Gate checklist:**

- [ ] `c1` Plan imported — evidence: link, file, output
- [ ] `c2` Cursor and projects recorded — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 3: Set up the plan workspace

**Goal:** complete set up the plan workspace and prove it.

**Modes:** `plan-init`, `plan-status`, `portfolio`

**Engine calls:** `plan init <folder> --vault <path>`; `plan status`; `portfolio list`

**Artifacts:** .sdd/plan.json, .sdd/state.json

**Standards:** career

**Gate checklist:**

- [ ] `c1` Plan imported — evidence: link, file, output
- [ ] `c2` Cursor and projects recorded — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 4: Set up the plan workspace

**Goal:** complete set up the plan workspace and prove it.

**Modes:** `plan-init`, `plan-status`, `portfolio`

**Engine calls:** `plan init <folder> --vault <path>`; `plan status`; `portfolio list`

**Artifacts:** .sdd/plan.json, .sdd/state.json

**Standards:** career

**Gate checklist:**

- [ ] `c1` Plan imported — evidence: link, file, output
- [ ] `c2` Cursor and projects recorded — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 5: Set up the plan workspace

**Goal:** complete set up the plan workspace and prove it.

**Modes:** `plan-init`, `plan-status`, `portfolio`

**Engine calls:** `plan init <folder> --vault <path>`; `plan status`; `portfolio list`

**Artifacts:** .sdd/plan.json, .sdd/state.json

**Standards:** career

**Gate checklist:**

- [ ] `c1` Plan imported — evidence: link, file, output
- [ ] `c2` Cursor and projects recorded — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 6: Baseline

**Goal:** complete baseline and prove it.

**Modes:** `assess-intake`, `metrics`

**Engine calls:** `current state, constraints, professional support`

**Artifacts:** baseline.md

**Standards:** career

**Gate checklist:**

- [ ] `c1` Baseline recorded — evidence: link, file, output
- [ ] `c2` Out-of-scope flagged — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 7: Design routines

**Goal:** complete design routines and prove it.

**Modes:** `plan`

**Engine calls:** `weekly review, habits, admin cadence`

**Artifacts:** operating-system.md

**Standards:** career

**Gate checklist:**

- [ ] `c1` Routines sustainable — evidence: link, file, output
- [ ] `c2` Owners and times — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 8: Execute

**Goal:** complete execute and prove it.

**Modes:** `today`, `close`

**Engine calls:** `daily/weekly actions with evidence`

**Artifacts:** .sdd/daily/

**Standards:** career

**Gate checklist:**

- [ ] `c1` Actions recorded — evidence: link, file, output
- [ ] `c2` Evidence per action — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 9: Review

**Goal:** complete review and prove it.

**Modes:** `week`, `month`, `metrics`

**Engine calls:** `trends, blockers, adjustments`

**Artifacts:** reviews/

**Standards:** career

**Gate checklist:**

- [ ] `c1` Trends reviewed — evidence: link, file, output
- [ ] `c2` Adjustments made — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 10: Escalate

**Goal:** complete escalate and prove it.

**Modes:** `bug-assess`, `proposal`

**Engine calls:** `professional referrals for health/legal/financial issues`

**Artifacts:** escalation.md

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Professional path named — evidence: link, file, output
- [ ] `c2` No advice substituted — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 11: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 12: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 13: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 14: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 15: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

**Next:** plan-execution, career-evidence-pack



---


# 12. Research playbook

Every stage is gated. Complete its modes, then pass every mandatory gate item with evidence.

## Research Brief (`research-brief`)

**Why it exists:** Produce a defensible, cited evidence brief for a decision.

**Outcomes:** Protocol and search log; Screened evidence; Synthesis with confidence

**Inputs asked for:**

- `question` — Exact decision question and audience?
- `depth` — Quick scan, standard brief, or deep review?

**Flow:**

```
Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Question and protocol -> Search -> Screen and appraise -> Synthesize -> Editorial review -> Publish -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over
```

### Stage 1: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 2: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 3: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 4: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 5: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 6: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 7: Question and protocol

**Goal:** complete question and protocol and prove it.

**Modes:** `assess-define`

**Engine calls:** `PICO-style question, scope, inclusion`

**Artifacts:** protocol.md

**Standards:** research

**Gate checklist:**

- [ ] `c1` Question testable — evidence: link, file, output
- [ ] `c2` Inclusion criteria fixed — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 8: Search

**Goal:** complete search and prove it.

**Modes:** `research`

**Engine calls:** `queries, sources, dates, counts`

**Artifacts:** search-log.md

**Standards:** research

**Gate checklist:**

- [ ] `c1` Search reproducible — evidence: link, file, output
- [ ] `c2` At least two source types — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 9: Screen and appraise

**Goal:** complete screen and appraise and prove it.

**Modes:** `assess-research`

**Engine calls:** `include/exclude, quality`

**Artifacts:** evidence-table.md

**Standards:** research

**Gate checklist:**

- [ ] `c1` Exclusion reasons recorded — evidence: link, file, output
- [ ] `c2` Quality appraised — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 10: Synthesize

**Goal:** complete synthesize and prove it.

**Modes:** `assess-shape`, `assess-decide`

**Engine calls:** `findings, conflicts, confidence`

**Artifacts:** brief.md

**Standards:** research, editorial

**Gate checklist:**

- [ ] `c1` Claims cited — evidence: link, file, output
- [ ] `c2` Conflicts and gaps stated — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 11: Editorial review

**Goal:** complete editorial review and prove it.

**Modes:** `editorial-review`

**Engine calls:** `fact-check, plain language`

**Artifacts:** review.md

**Standards:** editorial

**Gate checklist:**

- [ ] `c1` Two-source rule met — evidence: link, file, output
- [ ] `c2` Independent review pass — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 12: Publish

**Goal:** complete publish and prove it.

**Modes:** `publish`, `doc`

**Engine calls:** `formatted deliverable and archive`

**Artifacts:** final.md, final.pdf

**Standards:** editorial

**Gate checklist:**

- [ ] `c1` Version and date recorded — evidence: link, file, output
- [ ] `c2` Sources archived — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 13: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 14: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 15: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 16: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 17: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 18: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

**Next:** longform-guide, consulting-engagement, launch-gtm



---


# 13. Writing playbooks

Every stage is gated. Complete its modes, then pass every mandatory gate item with evidence.

## Long-form Guide / Course (`longform-guide`)

**Why it exists:** Produce a substantial teaching document or course with editorial and accessibility gates.

**Outcomes:** Audience and outline; Draft with examples; Edited, accessible final

**Inputs asked for:**

- `topic` — Topic, audience, outcome and length?
- `format` — Markdown, PDF, course modules, or all?

**Flow:**

```
Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Frame -> Outline -> Draft -> Edit -> Design -> Publish -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over
```

### Stage 1: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 2: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 3: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 4: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 5: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 6: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 7: Frame

**Goal:** complete frame and prove it.

**Modes:** `assess-define`

**Engine calls:** `audience, outcome, prerequisites, scope`

**Artifacts:** brief.md

**Standards:** editorial

**Gate checklist:**

- [ ] `c1` Outcome testable — evidence: link, file, output
- [ ] `c2` Non-goals stated — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 8: Outline

**Goal:** complete outline and prove it.

**Modes:** `plan`

**Engine calls:** `sections, exercises, examples`

**Artifacts:** outline.md

**Standards:** editorial

**Gate checklist:**

- [ ] `c1` One idea per section — evidence: link, file, output
- [ ] `c2` Exercises mapped — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 9: Draft

**Goal:** complete draft and prove it.

**Modes:** `implement`

**Engine calls:** `sections with examples`

**Artifacts:** draft.md

**Standards:** editorial, research

**Gate checklist:**

- [ ] `c1` Every claim sourced or labelled — evidence: link, file, output
- [ ] `c2` Examples run — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 10: Edit

**Goal:** complete edit and prove it.

**Modes:** `editorial-review`

**Engine calls:** `structure, clarity, consistency`

**Artifacts:** review.md

**Standards:** editorial

**Gate checklist:**

- [ ] `c1` Plain language pass — evidence: link, file, output
- [ ] `c2` Two-source rule — evidence: link, file, output
- [ ] `c3` Accessibility checked — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 11: Design

**Goal:** complete design and prove it.

**Modes:** `doc`

**Engine calls:** `tables, diagrams, PDF`

**Artifacts:** final.md, final.pdf

**Standards:** editorial

**Gate checklist:**

- [ ] `c1` Renders correctly — evidence: link, file, output
- [ ] `c2` Alt text present — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 12: Publish

**Goal:** complete publish and prove it.

**Modes:** `publish`, `case-study`

**Engine calls:** `release and distribution`

**Artifacts:** published.md

**Standards:** release

**Gate checklist:**

- [ ] `c1` Version and changelog — evidence: link, file, output
- [ ] `c2` Distribution links verified — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 13: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 14: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 15: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 16: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 17: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 18: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

**Next:** launch-gtm, open-source-tool

## Content Engine (`content-engine`)

**Why it exists:** Run a repeatable newsletter, podcast, video or social content pipeline.

**Outcomes:** Editorial calendar; Production pipeline; Distribution and measurement

**Inputs asked for:**

- `channel` — Channel(s), audience and cadence?
- `goal` — Goal: audience, leads, revenue, authority?

**Flow:**

```
Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Strategy -> Calendar -> Produce -> Distribute -> Measure and iterate -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over
```

### Stage 1: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 2: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 3: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 4: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 5: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 6: Strategy

**Goal:** complete strategy and prove it.

**Modes:** `assess-define`, `assess-research`

**Engine calls:** `audience, pillars, cadence, measurement`

**Artifacts:** content-strategy.md

**Standards:** editorial

**Gate checklist:**

- [ ] `c1` Audience and goal — evidence: link, file, output
- [ ] `c2` Cadence realistic — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 7: Calendar

**Goal:** complete calendar and prove it.

**Modes:** `plan`

**Engine calls:** `themes, formats, owners`

**Artifacts:** calendar.md

**Standards:** editorial

**Gate checklist:**

- [ ] `c1` Pipeline coverage — evidence: link, file, output
- [ ] `c2` Repurposing plan — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 8: Produce

**Goal:** complete produce and prove it.

**Modes:** `implement`, `editorial-review`

**Engine calls:** `drafts, fact-check, accessibility`

**Artifacts:** drafts/, review.md

**Standards:** editorial

**Gate checklist:**

- [ ] `c1` Two-source rule — evidence: link, file, output
- [ ] `c2` Edited and accessible — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 9: Distribute

**Goal:** complete distribute and prove it.

**Modes:** `publish`

**Engine calls:** `channels, metadata, scheduling`

**Artifacts:** distribution.md

**Standards:** release

**Gate checklist:**

- [ ] `c1` Links and metadata verified — evidence: link, file, output
- [ ] `c2` Tracking — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 10: Measure and iterate

**Goal:** complete measure and iterate and prove it.

**Modes:** `metrics`, `postmortem`

**Engine calls:** `reach, engagement, conversion, lessons`

**Artifacts:** report.md

**Standards:** maintenance

**Gate checklist:**

- [ ] `c1` Metrics reviewed — evidence: link, file, output
- [ ] `c2` Next cycle decisions — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 11: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 12: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 13: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 14: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 15: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

**Next:** launch-gtm, career-evidence-pack



---


# 14. Data playbooks

Every stage is gated. Complete its modes, then pass every mandatory gate item with evidence.

## Data / ML System (`data-ml-system`)

**Why it exists:** Move a model or analysis pipeline from experiment to monitored production.

**Outcomes:** Reproducible data and experiments; Evaluation suite and thresholds; Model card and monitoring

**Inputs asked for:**

- `task` — Prediction/analysis task and decision it supports?
- `data` — Data sources, labels, volume and permission?

**Flow:**

```
Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Frame and baseline -> Data and splits -> Experiment -> Evaluate -> Deploy -> Monitor -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over
```

### Stage 1: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 2: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 3: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 4: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 5: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 6: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 7: Frame and baseline

**Goal:** complete frame and baseline and prove it.

**Modes:** `assess-define`, `specify`

**Engine calls:** `decision, metric, baseline`

**Artifacts:** problem.md, spec.md

**Standards:** data

**Gate checklist:**

- [ ] `c1` Metric and threshold fixed — evidence: link, file, output
- [ ] `c2` Baseline exists — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 8: Data and splits

**Goal:** complete data and splits and prove it.

**Modes:** `plan`, `implement`

**Engine calls:** `provenance, schema, train/val/test`

**Artifacts:** data-card.md

**Standards:** data

**Gate checklist:**

- [ ] `c1` Leakage checked — evidence: link, file, output
- [ ] `c2` Splits reproducible — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 9: Experiment

**Goal:** complete experiment and prove it.

**Modes:** `implement`

**Engine calls:** `tracked runs, evaluation routine`

**Artifacts:** experiments.md

**Standards:** data

**Gate checklist:**

- [ ] `c1` Every run tracked — evidence: link, file, output
- [ ] `c2` Eval routine fixed — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 10: Evaluate

**Goal:** complete evaluate and prove it.

**Modes:** `checklist`, `analyze`, `bug-test`

**Engine calls:** `holdout, slices, bias, robustness`

**Artifacts:** evaluation.md

**Standards:** data, security

**Gate checklist:**

- [ ] `c1` Thresholds met on holdout — evidence: link, file, output
- [ ] `c2` Slice analysis done — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 11: Deploy

**Goal:** complete deploy and prove it.

**Modes:** `deploy`, `security-review`

**Engine calls:** `serving, latency, rollback, model card`

**Artifacts:** model-card.md, release-plan.md

**Standards:** release, security

**Gate checklist:**

- [ ] `c1` Staging parity — evidence: link, file, output
- [ ] `c2` Rollback ready — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 12: Monitor

**Goal:** complete monitor and prove it.

**Modes:** `operate`, `postmortem`

**Engine calls:** `drift, quality, alerts, retraining`

**Artifacts:** monitoring.md

**Standards:** operability, maintenance

**Gate checklist:**

- [ ] `c1` Drift alerts — evidence: link, file, output
- [ ] `c2` Retraining path — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 13: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 14: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 15: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 16: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 17: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 18: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

**Next:** production-feature, launch-gtm

## AI / LLM Product (`ai-llm-product`)

**Why it exists:** Ship an AI feature or agent with evaluations, red teaming, safety and cost controls.

**Outcomes:** Evaluation suite; Risk assessment; Monitored deployment

**Inputs asked for:**

- `use_case` — User task and decision the AI supports?
- `model` — Model/provider, data sources and constraints?

**Flow:**

```
Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Frame risk -> Specify and design -> Evaluate and red team -> Deploy with controls -> Monitor and improve -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over
```

### Stage 1: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 2: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 3: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 4: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 5: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 6: Frame risk

**Goal:** complete frame risk and prove it.

**Modes:** `assess-define`, `assess-research`

**Engine calls:** `NIST AI RMF map, misuse cases, alternatives`

**Artifacts:** ai-risk.md

**Standards:** research, security

**Gate checklist:**

- [ ] `c1` Intended use and limits — evidence: link, file, output
- [ ] `c2` Non-AI alternative considered — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 7: Specify and design

**Goal:** complete specify and design and prove it.

**Modes:** `specify`, `plan`

**Engine calls:** `prompts, tools, retrieval, human oversight`

**Artifacts:** spec.md, plan.md

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Evaluation criteria defined — evidence: link, file, output
- [ ] `c2` Human override path — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 8: Evaluate and red team

**Goal:** complete evaluate and red team and prove it.

**Modes:** `implement`, `bug-test`, `security-review`

**Engine calls:** `golden set, adversarial cases, OWASP LLM checks`

**Artifacts:** eval-report.md, red-team.md

**Standards:** data, security

**Gate checklist:**

- [ ] `c1` Quality thresholds met — evidence: link, file, output
- [ ] `c2` Injection and data-leak tests pass — evidence: link, file, output
- [ ] `c3` Safety failures triaged — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 9: Deploy with controls

**Goal:** complete deploy with controls and prove it.

**Modes:** `deploy`, `operate`

**Engine calls:** `rate/cost limits, logging, fallbacks`

**Artifacts:** release-plan.md, SLO.md

**Standards:** release, operability

**Gate checklist:**

- [ ] `c1` Cost and latency budgets — evidence: link, file, output
- [ ] `c2` Fallback and rollback — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 10: Monitor and improve

**Goal:** complete monitor and improve and prove it.

**Modes:** `operate`, `metrics`, `postmortem`

**Engine calls:** `drift, quality sampling, incident path`

**Artifacts:** monitoring.md

**Standards:** operability, maintenance

**Gate checklist:**

- [ ] `c1` Quality and drift alerts — evidence: link, file, output
- [ ] `c2` Review cadence — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 11: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 12: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 13: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 14: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 15: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

**Next:** data-ml-system, security-hardening, launch-gtm

## Analytics / Data Product (`data-product`)

**Why it exists:** Ship a dashboard or internal data product with trustworthy metric definitions.

**Outcomes:** Metric definitions; Validated pipeline; Adoption and QA

**Inputs asked for:**

- `decision` — Which decisions will this data product support?
- `sources` — Data sources, freshness and ownership?

**Flow:**

```
Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Define metrics -> Build pipeline -> Validate -> Publish -> Adoption and review -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over
```

### Stage 1: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 2: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 3: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 4: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 5: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 6: Define metrics

**Goal:** complete define metrics and prove it.

**Modes:** `assess-define`, `specify`

**Engine calls:** `metric contracts, grain, ownership`

**Artifacts:** metrics-spec.md

**Standards:** data

**Gate checklist:**

- [ ] `c1` Definitions unambiguous — evidence: link, file, output
- [ ] `c2` Owners named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 7: Build pipeline

**Goal:** complete build pipeline and prove it.

**Modes:** `implement`, `converge`

**Engine calls:** `ingestion, transforms, tests`

**Artifacts:** code, tests

**Standards:** engineering, data

**Gate checklist:**

- [ ] `c1` Freshness and schema tests — evidence: link, file, output
- [ ] `c2` Idempotent loads — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 8: Validate

**Goal:** complete validate and prove it.

**Modes:** `bug-test`, `checklist`

**Engine calls:** `reconciliation, edge cases, row counts`

**Artifacts:** validation.md

**Standards:** data

**Gate checklist:**

- [ ] `c1` Reconciles to source — evidence: link, file, output
- [ ] `c2` Null/duplicate handling — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 9: Publish

**Goal:** complete publish and prove it.

**Modes:** `doc`, `publish`

**Engine calls:** `dashboard, definitions, access`

**Artifacts:** dashboard.md

**Standards:** documentation

**Gate checklist:**

- [ ] `c1` Access and permissions — evidence: link, file, output
- [ ] `c2` Definitions visible — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 10: Adoption and review

**Goal:** complete adoption and review and prove it.

**Modes:** `metrics`, `operate`

**Engine calls:** `usage, trust feedback, iteration`

**Artifacts:** adoption.md

**Standards:** operability

**Gate checklist:**

- [ ] `c1` Usage measured — evidence: link, file, output
- [ ] `c2` Feedback loop — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 11: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 12: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 13: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 14: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 15: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

**Next:** data-ml-system, automation-internal-tool



---


# 15. Security playbooks

Every stage is gated. Complete its modes, then pass every mandatory gate item with evidence.

## Security Hardening (`security-hardening`)

**Why it exists:** Review and harden an existing system against recognized baselines.

**Outcomes:** Threat model; ASVS/supply-chain findings; Remediation and verification

**Inputs asked for:**

- `system` — Which system and what data does it handle?
- `level` — ASVS level and threat sensitivity?

**Flow:**

```
Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Threat model -> Assess -> Remediate -> Verify -> Operate -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over
```

### Stage 1: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 2: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 3: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 4: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 5: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 6: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 7: Threat model

**Goal:** complete threat model and prove it.

**Modes:** `security-review`

**Engine calls:** `assets, actors, trust boundaries, abuse cases`

**Artifacts:** threat-model.md

**Standards:** security

**Gate checklist:**

- [ ] `c1` Assets and actors listed — evidence: link, file, output
- [ ] `c2` Top risks ranked — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 8: Assess

**Goal:** complete assess and prove it.

**Modes:** `security-review`

**Engine calls:** `ASVS, secrets, deps, SBOM, scorecard`

**Artifacts:** security-review.md

**Standards:** security

**Gate checklist:**

- [ ] `c1` Baseline controls checked — evidence: link, file, output
- [ ] `c2` Findings severity-rated — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 9: Remediate

**Goal:** complete remediate and prove it.

**Modes:** `implement`, `bug`

**Engine calls:** `fixes with tests`

**Artifacts:** code, tests

**Standards:** engineering, security

**Gate checklist:**

- [ ] `c1` Critical/high fixed or accepted — evidence: link, file, output
- [ ] `c2` Tests added — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 10: Verify

**Goal:** complete verify and prove it.

**Modes:** `bug-test`, `security-review`

**Engine calls:** `retest, regression`

**Artifacts:** verification.md

**Standards:** security

**Gate checklist:**

- [ ] `c1` Findings retested — evidence: link, file, output
- [ ] `c2` No regressions — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 11: Operate

**Goal:** complete operate and prove it.

**Modes:** `operate`, `doc`

**Engine calls:** `monitoring, rotation, incident runbook`

**Artifacts:** runbook.md

**Standards:** operability, maintenance

**Gate checklist:**

- [ ] `c1` Incident path tested — evidence: link, file, output
- [ ] `c2` Rotation policy — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 12: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 13: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 14: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 15: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 16: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 17: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

**Next:** incident-remediation, production-feature

## Incident / Bug Remediation (`incident-remediation`)

**Why it exists:** Resolve a production incident or serious bug with evidence and a postmortem.

**Outcomes:** Scoped fix; Verified symptom; Regression test and postmortem

**Inputs asked for:**

- `report` — Paste the incident/bug report and impact
- `slug` — Short kebab-case slug

**Flow:**

```
Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Assess -> Contain -> Fix -> Verify -> Postmortem -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over
```

### Stage 1: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 2: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 3: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 4: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 5: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 6: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 7: Assess

**Goal:** complete assess and prove it.

**Modes:** `bug-assess`

**Engine calls:** `cause hypothesis, blast radius, repro`

**Artifacts:** .specify/bugs/<slug>/assessment.md

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Reproduction recorded — evidence: link, file, output
- [ ] `c2` Severity assigned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 8: Contain

**Goal:** complete contain and prove it.

**Modes:** `deploy`

**Engine calls:** `feature flag, rollback or mitigation`

**Artifacts:** containment.md

**Standards:** operability

**Gate checklist:**

- [ ] `c1` Impact stopped or bounded — evidence: link, file, output
- [ ] `c2` Decision recorded — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 9: Fix

**Goal:** complete fix and prove it.

**Modes:** `bug-fix`

**Engine calls:** `minimal change, regression test`

**Artifacts:** fix.md, code

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Scope matches assessment — evidence: link, file, output
- [ ] `c2` Regression test added — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 10: Verify

**Goal:** complete verify and prove it.

**Modes:** `bug-test`

**Engine calls:** `reproduction + tests`

**Artifacts:** test.md

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Reproduction passes — evidence: link, file, output
- [ ] `c2` No new failures — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 11: Postmortem

**Goal:** complete postmortem and prove it.

**Modes:** `postmortem`

**Engine calls:** `timeline, causes, actions`

**Artifacts:** postmortem.md

**Standards:** maintenance

**Gate checklist:**

- [ ] `c1` Contributing causes named — evidence: link, file, output
- [ ] `c2` Actions owned and dated — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 12: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 13: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 14: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 15: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 16: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 17: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

**Next:** security-hardening, operate

## Compliance Readiness (`compliance-readiness`)

**Why it exists:** Prepare auditable evidence for SOC 2, ISO 27001 or GDPR without pretending to certify.

**Outcomes:** Scope and control map; Evidence register; Gap remediation plan

**Inputs asked for:**

- `framework` — Framework (SOC 2, ISO 27001, GDPR) and scope?
- `deadline` — Audit or customer deadline?

**Flow:**

```
Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Scope and criteria -> Control map -> Gap assessment -> Evidence system -> Internal test -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over
```

### Stage 1: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 2: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 3: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 4: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 5: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 6: Scope and criteria

**Goal:** complete scope and criteria and prove it.

**Modes:** `security-review`, `checklist`

**Engine calls:** `boundary, systems, criteria selection`

**Artifacts:** scope.md

**Standards:** security

**Gate checklist:**

- [ ] `c1` Boundary written — evidence: link, file, output
- [ ] `c2` Criteria justified — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 7: Control map

**Goal:** complete control map and prove it.

**Modes:** `security-review`

**Engine calls:** `map controls to criteria, owners, evidence`

**Artifacts:** control-map.md

**Standards:** security

**Gate checklist:**

- [ ] `c1` Every criterion mapped — evidence: link, file, output
- [ ] `c2` Owners named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 8: Gap assessment

**Goal:** complete gap assessment and prove it.

**Modes:** `checklist`, `analyze`

**Engine calls:** `gaps, severity, remediation`

**Artifacts:** gap-plan.md

**Standards:** security

**Gate checklist:**

- [ ] `c1` Gaps prioritized — evidence: link, file, output
- [ ] `c2` Remediation dated — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 9: Evidence system

**Goal:** complete evidence system and prove it.

**Modes:** `operate`, `doc`

**Engine calls:** `automated evidence, retention, sampling`

**Artifacts:** evidence-register.md

**Standards:** operability

**Gate checklist:**

- [ ] `c1` Evidence reproducible — evidence: link, file, output
- [ ] `c2` Retention policy — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 10: Internal test

**Goal:** complete internal test and prove it.

**Modes:** `bug-test`, `postmortem`

**Engine calls:** `dry-run sampling, findings`

**Artifacts:** internal-audit.md

**Standards:** security

**Gate checklist:**

- [ ] `c1` Sample passes — evidence: link, file, output
- [ ] `c2` Findings closed or accepted — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 11: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 12: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 13: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 14: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 15: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

**Next:** security-hardening, consulting-engagement



---


# 16. Career and automation playbooks

Every stage is gated. Complete its modes, then pass every mandatory gate item with evidence.

## Career Evidence Pack (`career-evidence-pack`)

**Why it exists:** Turn shipped work into a portfolio, case studies, CV and interview evidence.

**Outcomes:** 3-5 strong project stories; Portfolio and CV; Application and interview kit

**Inputs asked for:**

- `target` — Target roles, market and salary band?
- `assets` — What shipped work exists to draw from?

**Flow:**

```
Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Inventory evidence -> Write case studies -> Portfolio -> CV and profiles -> Applications -> Interview -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over
```

### Stage 1: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 2: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 3: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 4: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 5: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 6: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 7: Inventory evidence

**Goal:** complete inventory evidence and prove it.

**Modes:** `assess-intake`

**Engine calls:** `projects, metrics, references`

**Artifacts:** inventory.md

**Standards:** career

**Gate checklist:**

- [ ] `c1` Every claim has proof — evidence: link, file, output
- [ ] `c2` Gaps named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 8: Write case studies

**Goal:** complete write case studies and prove it.

**Modes:** `case-study`

**Engine calls:** `problem, decision, build, outcome`

**Artifacts:** case-studies/

**Standards:** career, editorial

**Gate checklist:**

- [ ] `c1` Four signals present — evidence: link, file, output
- [ ] `c2` Measured outcome — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 9: Portfolio

**Goal:** complete portfolio and prove it.

**Modes:** `publish`, `doc`

**Engine calls:** `site or PDF, 3-5 projects`

**Artifacts:** portfolio.md

**Standards:** career, editorial

**Gate checklist:**

- [ ] `c1` Loads on mobile — evidence: link, file, output
- [ ] `c2` Links live — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 10: CV and profiles

**Goal:** complete cv and profiles and prove it.

**Modes:** `doc`

**Engine calls:** `CV, LinkedIn, GitHub README`

**Artifacts:** cv.md

**Standards:** career

**Gate checklist:**

- [ ] `c1` Tailored to target — evidence: link, file, output
- [ ] `c2` Consistent dates — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 11: Applications

**Goal:** complete applications and prove it.

**Modes:** `research`, `doc`

**Engine calls:** `pipeline, tailored letters`

**Artifacts:** pipeline.md

**Standards:** career

**Gate checklist:**

- [ ] `c1` Volume and quality targets — evidence: link, file, output
- [ ] `c2` Conversion tracked — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 12: Interview

**Goal:** complete interview and prove it.

**Modes:** `case-study`

**Engine calls:** `STAR stories, questions, drills`

**Artifacts:** interview-prep.md

**Standards:** career

**Gate checklist:**

- [ ] `c1` Stories rehearsed — evidence: link, file, output
- [ ] `c2` Evidence at hand — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 13: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 14: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 15: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 16: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 17: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 18: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

**Next:** launch-gtm, consulting-engagement

## Automation / Internal Tool (`automation-internal-tool`)

**Why it exists:** Replace a manual process with a reliable, documented automation.

**Outcomes:** Automated flow; Failure handling; Handover and maintenance notes

**Inputs asked for:**

- `process` — Which manual process, how often, how long?
- `inputs` — Inputs, outputs, systems and owners?

**Flow:**

```
Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Measure the process -> Specify -> Build -> Verify -> Handover -> Maintain -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over
```

### Stage 1: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 2: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 3: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 4: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 5: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 6: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 7: Measure the process

**Goal:** complete measure the process and prove it.

**Modes:** `status`, `assess-intake`

**Engine calls:** `time, errors, volume`

**Artifacts:** baseline.md

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Baseline measured — evidence: link, file, output
- [ ] `c2` Success metric agreed — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 8: Specify

**Goal:** complete specify and prove it.

**Modes:** `specify`, `plan`

**Engine calls:** `inputs, outputs, failure modes`

**Artifacts:** spec.md, plan.md

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Idempotency defined — evidence: link, file, output
- [ ] `c2` Failure handling specified — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 9: Build

**Goal:** complete build and prove it.

**Modes:** `implement`

**Engine calls:** `script/pipeline, logging`

**Artifacts:** code, logs

**Standards:** engineering, operability

**Gate checklist:**

- [ ] `c1` Dry run works — evidence: link, file, output
- [ ] `c2` Logs structured — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 10: Verify

**Goal:** complete verify and prove it.

**Modes:** `bug-test`, `converge`

**Engine calls:** `replay real cases, edge cases`

**Artifacts:** test evidence

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Real cases pass — evidence: link, file, output
- [ ] `c2` Edge cases handled — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 11: Handover

**Goal:** complete handover and prove it.

**Modes:** `editorial-review`, `doc`

**Engine calls:** `runbook, ownership, alerts`

**Artifacts:** runbook.md

**Standards:** documentation, operability

**Gate checklist:**

- [ ] `c1` Owner can run it without you — evidence: link, file, output
- [ ] `c2` Restore/rollback steps — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 12: Maintain

**Goal:** complete maintain and prove it.

**Modes:** `operate`, `postmortem`

**Engine calls:** `review failures, drift, cost`

**Artifacts:** maintenance.md

**Standards:** maintenance

**Gate checklist:**

- [ ] `c1` Review cadence — evidence: link, file, output
- [ ] `c2` Deprecation path — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 13: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 14: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 15: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 16: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 17: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 18: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

**Next:** data-ml-system, production-feature

## Engine Operations (`engine-operations`)

**Why it exists:** Set up, customize, extend and retire the SDD engine itself; the meta playbook for full feature reachability.

**Outcomes:** Configured project; Installed components; Audited state and clean exit

**Inputs asked for:**

- `target` — Project path and intent (setup, customize, retire)?

**Flow:**

```
Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Provision -> Compose -> Automate -> Sources and auth -> Author playbooks -> Retire -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over
```

### Stage 1: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 2: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 3: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 4: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 5: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 6: Provision

**Goal:** complete provision and prove it.

**Modes:** `init`, `feature`, `integration`, `doctor`

**Engine calls:** `init, feature new/switch, integration status, doctor`

**Artifacts:** .specify/state.json, .specify/integration.json

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Init clean — evidence: link, file, output
- [ ] `c2` Integration recorded — evidence: link, file, output
- [ ] `c3` Doctor passes — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 7: Compose

**Goal:** complete compose and prove it.

**Modes:** `extension`, `preset`, `bundle`, `template`, `artifact`

**Engine calls:** `install components, resolve templates, inspect provenance`

**Artifacts:** .specify/extensions.yml, manifests/, artifact list

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Components reviewed — evidence: link, file, output
- [ ] `c2` Composition resolves — evidence: link, file, output
- [ ] `c3` No unread hooks — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 8: Automate

**Goal:** complete automate and prove it.

**Modes:** `workflow`, `overlay`, `step`, `function`, `hooks`

**Engine calls:** `install workflows/overlays/steps/functions; inspect hooks`

**Artifacts:** .specify/workflows/, .specify/steps/, .specify/functions/

**Standards:** operability

**Gate checklist:**

- [ ] `c1` Shell steps approved — evidence: link, file, output
- [ ] `c2` Custom code trusted explicitly — evidence: link, file, output
- [ ] `c3` Hooks surfaced — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 9: Sources and auth

**Goal:** complete sources and auth and prove it.

**Modes:** `catalog`, `auth`

**Engine calls:** `manage catalogs, test host credentials`

**Artifacts:** .specify/state.json catalogs

**Standards:** security

**Gate checklist:**

- [ ] `c1` Only trusted catalogs — evidence: link, file, output
- [ ] `c2` Credentials host-scoped — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 10: Author playbooks

**Goal:** complete author playbooks and prove it.

**Modes:** `playbook-start`, `playbook-resume`, `playbook-compose`

**Engine calls:** `start/resume/compose playbooks`

**Artifacts:** .specify/playbooks/

**Standards:** maintenance

**Gate checklist:**

- [ ] `c1` Stages and gates valid — evidence: link, file, output
- [ ] `c2` No duplicate ids — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 11: Retire

**Goal:** complete retire and prove it.

**Modes:** `upgrade`, `uninstall`, `postmortem`, `vault`

**Engine calls:** `upgrade, export, uninstall, lessons`

**Artifacts:** upgrade-report.md, vault/

**Standards:** maintenance

**Gate checklist:**

- [ ] `c1` Modified files preserved — evidence: link, file, output
- [ ] `c2` Specs retained or archived — evidence: link, file, output
- [ ] `c3` Exit recorded — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 12: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 13: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 14: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 15: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 16: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

**Next:** product-zero-to-one, production-feature



---


# 17. Worked examples

## 17.1 Route A, Phase 1, Day 1

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$plan = "$env:SDD_PLANS\route-a-plan-2026"
$sdd plan $plan init --vault "$env:SDD_PLANS\career"
$sdd plan $plan today
$sdd plan $plan tick p01-w01-t1 --evidence "git --version; node -v; python --version"
$sdd plan $plan close --shipped "Toolchain installed and signed in"
```

`today` returns Day 2 automatically. At Day 91 run `gate 1`; it will hold without evidence.

## 17.2 Production feature

```powershell
$sdd playbook start production-feature --path . --param feature="Add CSV import" --param risk="data loss"
$sdd playbook show production-feature
```

Run each stage's modes, produce artifacts, then pass the gate with one `--item` per criterion.

## 17.3 Idea to launch

```powershell
$sdd playbook start venture-validation --path . --param idea="..." --param budget="..."
$sdd playbook next venture-validation
$sdd playbook start product-zero-to-one --path .
$sdd playbook start launch-gtm --path .
```



---


# 18. Security and trust model

| Boundary | Trust | Control |
|---|---|---|
| Vendored assets | reviewed upstream, MIT | pinned commit, NOTICE, tests |
| Third-party components | untrusted | manifest review, install-allowed catalogs |
| Hooks | untrusted prompts | surfaced, never auto-run |
| Shell steps | untrusted commands | printed, `--approve`, 300 s timeout |
| Custom steps/functions | arbitrary Python | explicit `--trust` |
| Catalogs | network input | HTTPS, size caps, host-scoped auth |
| Auto-sync | local automation | gate before commit, no push on failure |

Tokens live only in `~/.specify/auth.json` or `~/.config/kilo/sdd-engine/auth.json`. gitleaks runs in
pre-commit and CI. The engine never auto-executes hooks, never runs shell steps without approval, and
never claims a gate passed without evidence or a logged reason.



---


# 19. Troubleshooting and FAQ

| Symptom | Cause | Fix |
|---|---|---|
| `/sdd-engine` missing | Kilo not reloaded | reload the window |
| duplicate `/speckit.*` | legacy `.kilocode/workflows/` | delete that folder |
| `gate` holds | missing tasks/evidence | tick tasks, add evidence, or override with reason |
| workflow exit 5 | approval needed | show commands, re-run `--approve` |
| workflow exit 4 | agent step queued | perform mode, then `resume --complete-step` |
| workflow exit 3 | gate paused | answer, then `resume --input` |
| plan init finds 0 tasks | no `NN-phase-*.md` | point at the right folder |
| PDF fails | reportlab missing | install `reportlab` |
| auto-sync idle | watcher not running | start `scripts/watch.ps1` |
| auto-sync refuses | gate failed | read `.sync.log` |

## FAQ

**Do I need git for plan mode?** No; state is `.sdd/`.

**Does it send my data anywhere?** Only catalog fetches, no telemetry.

**How do I stop the watcher?** Ctrl+C in its terminal.

**How do I uninstall?** `sdd uninstall --remove-commands --yes`, then delete the skill folder.



---


# 20. Migration and upgrade

## 20.1 From the old local skill

1. Back up the skill folder and `sdd-engine.md` launcher.
2. Clone the repo and `python -m pip install -e ".[dev]"`.
3. `./scripts/install-skill.ps1`.
4. Reload Kilo.
5. Verify `sdd --version`, `sdd status`, `/sdd-engine`.

## 20.2 Upgrading

```powershell
git pull --rebase origin main
python -m pip install -e ".[dev]"
./scripts/install-skill.ps1
./scripts/gate.ps1
```

## 20.3 Playbook state

Playbook ids are stable. Catalog 2.0 added setup/closeout and structured gates; completed stages stay
completed, new stages appear pending. Re-run import rather than hand-editing state.



---


# 21. Engine internals

| Module | Responsibility |
|---|---|
| `src/sdd_engine/cli.py` | commands, state, composition, workflows, playbooks, plan, PDF |
| `src/sdd_engine/paths.py` | resolves skill root |
| `scripts/sdd.py` | stable shim |
| `assets/playbooks/catalog.json` | 27 playbooks, 416 stages |
| `assets/playbooks/stages.json` | composer stage library |
| `modes/*.md` | mode instructions |

## 21.1 Composition

Layers: core → enabled extensions → enabled presets → project override. Strategies: `replace`,
`prepend`, `append`, `wrap`. `template resolve` and `artifact info` show the stack.

## 21.2 Workflow step types

`command`, `prompt`, `shell`, `github`, `init`, `gate`, `if`, `switch`, `while`, `do-while`, `fan-out`,
`fan-in`, `workflow`, `slot`, custom packages. Command/prompt queue to chat (exit 4), gates pause
(exit 3), shell needs `--approve` (exit 5), custom steps need `--trust`.

## 21.3 State machine

```mermaid
stateDiagram-v2
  [*] --> running
  running --> paused: gate
  running --> pending_agent: command/prompt
  paused --> running: resume verdict
  pending_agent --> running: resume complete
  running --> completed: last step
  running --> failed: error
```

## 21.4 PDF

`doc pdf --text <md> --output <pdf>` renders headings, paragraphs, bullets, tables and code with
reportlab.

## 21.5 Adding a feature

New mode: add `modes/<id>.md`, reference it from a playbook stage, rerun docs and gate. New playbook:
catalog + stages + docs + YAML + tests.



---


# 22. Appendices

## A. Mode index

- `analyze` — Analyze
- `artifact` — Artifact
- `assess` — Assess (router)
- `assess-decide` — Assess Decide
- `assess-define` — Assess Define
- `assess-intake` — Assess Intake
- `assess-research` — Assess Research
- `assess-shape` — Assess Shape
- `auth` — Auth
- `bug` — Bug (router)
- `bug-assess` — Bug Assess
- `bug-fix` — Bug Fix
- `bug-test` — Bug Test
- `bundle` — Bundle
- `case-study` — Case Study / Evidence Story
- `catalog` — Catalog
- `checklist` — Checklist
- `clarify` — Clarify
- `close` — Close Day
- `constitution` — Constitution
- `converge` — Converge
- `deploy` — Deploy
- `doc` — Plan Documents
- `doctor` — Doctor
- `editorial-review` — Editorial Review
- `extension` — Extension
- `feature` — Feature
- `function` — Function
- `gate` — Gate Review
- `hooks` — Hooks
- `implement` — Implement
- `init` — Init
- `integration` — Integration
- `metrics` — Metrics
- `month` — Monthly Checkpoint
- `operate` — Operate
- `overlay` — Overlay
- `plan` — Plan
- `plan-import` — Plan Import
- `plan-init` — Plan Init
- `plan-status` — Plan Status
- `playbook-compose` — Playbook Compose
- `playbook-resume` — Playbook Resume
- `playbook-start` — Playbook Start
- `portfolio` — Portfolio
- `postmortem` — Postmortem
- `preset` — Preset
- `proposal` — Proposal / SOW
- `publish` — Publish
- `research` — Research
- `security-review` — Security Review
- `specify` — Specify
- `status` — Status
- `step` — Step
- `tasks` — Tasks
- `template` — Template
- `today` — Today
- `uninstall` — Uninstall
- `upgrade` — Upgrade
- `vault` — Vault Export
- `week` — Weekly Review
- `workflow` — Workflow

## B. Playbook and stage matrix

| Domain | Playbook | Stages | Stage names |
|---|---|---|---|
| software | `product-zero-to-one` | 14 | Discovery and problem framing; Market and user research; Business case and product strategy; Vision, principles and engineering constitution; Requirements and product specification; Experience and service design; Architecture and technical design; Security, privacy and compliance; Delivery plan and estimation; Backlog, tasks and acceptance; Build and continuous integration; Quality assurance and evaluation; Release and launch readiness; Operate, measure and learn |
| software | `production-feature` | 24 | Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Baseline and risk; Specify and clarify; Plan, checklist, tasks; Implement; Verify; Release; Performance and capacity; Close out and hand over; Performance and capacity; Close out and hand over; Performance and capacity; Close out and hand over; Performance and capacity; Close out and hand over; Performance and capacity; Close out and hand over; Performance and capacity; Close out and hand over |
| business | `micro-saas` | 18 | Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Validate demand; Define offer and pricing; Build the product; Launch; Operate; Post-launch review; Close out and hand over; Close out and hand over; Close out and hand over; Close out and hand over; Close out and hand over; Close out and hand over |
| software | `open-source-tool` | 24 | Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Specify the interface; Build and test; Document; Release; Community surface; Maintain; Community and DevRel; Close out and hand over; Community and DevRel; Close out and hand over; Community and DevRel; Close out and hand over; Community and DevRel; Close out and hand over; Community and DevRel; Close out and hand over; Community and DevRel; Close out and hand over |
| automation | `automation-internal-tool` | 18 | Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Measure the process; Specify; Build; Verify; Handover; Maintain; Close out and hand over; Close out and hand over; Close out and hand over; Close out and hand over; Close out and hand over; Close out and hand over |
| data | `data-ml-system` | 18 | Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Frame and baseline; Data and splits; Experiment; Evaluate; Deploy; Monitor; Close out and hand over; Close out and hand over; Close out and hand over; Close out and hand over; Close out and hand over; Close out and hand over |
| security | `security-hardening` | 17 | Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Threat model; Assess; Remediate; Verify; Operate; Close out and hand over; Close out and hand over; Close out and hand over; Close out and hand over; Close out and hand over; Close out and hand over |
| security | `incident-remediation` | 17 | Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Assess; Contain; Fix; Verify; Postmortem; Close out and hand over; Close out and hand over; Close out and hand over; Close out and hand over; Close out and hand over; Close out and hand over |
| research | `research-brief` | 18 | Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Question and protocol; Search; Screen and appraise; Synthesize; Editorial review; Publish; Close out and hand over; Close out and hand over; Close out and hand over; Close out and hand over; Close out and hand over; Close out and hand over |
| writing | `longform-guide` | 18 | Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Frame; Outline; Draft; Edit; Design; Publish; Close out and hand over; Close out and hand over; Close out and hand over; Close out and hand over; Close out and hand over; Close out and hand over |
| business | `consulting-engagement` | 19 | Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Discovery; Proposal; Contract; Mobilize; Deliver; Handover; Close; Close out and hand over; Close out and hand over; Close out and hand over; Close out and hand over; Close out and hand over; Close out and hand over |
| business | `proposal-tender` | 23 | Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Parse requirements; Shape solution; Price; Risk and compliance; Submit; Grant and funder compliance; Close out and hand over; Grant and funder compliance; Close out and hand over; Grant and funder compliance; Close out and hand over; Grant and funder compliance; Close out and hand over; Grant and funder compliance; Close out and hand over; Grant and funder compliance; Close out and hand over |
| career | `career-evidence-pack` | 18 | Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Inventory evidence; Write case studies; Portfolio; CV and profiles; Applications; Interview; Close out and hand over; Close out and hand over; Close out and hand over; Close out and hand over; Close out and hand over; Close out and hand over |
| plan | `plan-execution` | 24 | Set up the plan workspace; Set up the plan workspace; Set up the plan workspace; Set up the plan workspace; Set up the plan workspace; Set up the plan workspace; Import plan; Generate day packs; Execute days; Weekly review; Monthly checkpoint; Phase gate; Refresh and portfolio; Close out and hand over; Refresh and portfolio; Close out and hand over; Refresh and portfolio; Close out and hand over; Refresh and portfolio; Close out and hand over; Refresh and portfolio; Close out and hand over; Refresh and portfolio; Close out and hand over |
| business | `launch-gtm` | 18 | Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Position; Assets; Channels; Launch; Measure; Post-launch review; Close out and hand over; Close out and hand over; Close out and hand over; Close out and hand over; Close out and hand over; Close out and hand over |
| business | `venture-validation` | 17 | Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Intake; Market evidence; Unit economics; Decision; Handoff; Close out and hand over; Close out and hand over; Close out and hand over; Close out and hand over; Close out and hand over; Close out and hand over |
| software | `mobile-app` | 16 | Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Specify; Build; Device and accessibility QA; Privacy and store compliance; Release; Operate; Close out and hand over; Close out and hand over; Close out and hand over; Close out and hand over; Close out and hand over |
| data | `ai-llm-product` | 15 | Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Frame risk; Specify and design; Evaluate and red team; Deploy with controls; Monitor and improve; Close out and hand over; Close out and hand over; Close out and hand over; Close out and hand over; Close out and hand over |
| software | `api-platform` | 15 | Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Design the contract; Build and test; Document and publish SDK; Release and deprecate; Operate; Close out and hand over; Close out and hand over; Close out and hand over; Close out and hand over; Close out and hand over |
| software | `frontend-accessibility` | 15 | Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Design system and flows; Build; Accessibility audit; Performance; Release; Close out and hand over; Close out and hand over; Close out and hand over; Close out and hand over; Close out and hand over |
| data | `data-product` | 15 | Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Define metrics; Build pipeline; Validate; Publish; Adoption and review; Close out and hand over; Close out and hand over; Close out and hand over; Close out and hand over; Close out and hand over |
| software | `legacy-migration` | 15 | Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Inventory; Migration plan; Migrate slices; Verify dual-run; Cut over and decommission; Close out and hand over; Close out and hand over; Close out and hand over; Close out and hand over; Close out and hand over |
| security | `compliance-readiness` | 15 | Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Scope and criteria; Control map; Gap assessment; Evidence system; Internal test; Close out and hand over; Close out and hand over; Close out and hand over; Close out and hand over; Close out and hand over |
| business | `commerce-store` | 15 | Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Model the store; Build; Payments and PCI; Fulfilment; Launch; Close out and hand over; Close out and hand over; Close out and hand over; Close out and hand over; Close out and hand over |
| writing | `content-engine` | 15 | Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Strategy; Calendar; Produce; Distribute; Measure and iterate; Close out and hand over; Close out and hand over; Close out and hand over; Close out and hand over; Close out and hand over |
| plan | `personal-operations` | 15 | Set up the plan workspace; Set up the plan workspace; Set up the plan workspace; Set up the plan workspace; Set up the plan workspace; Baseline; Design routines; Execute; Review; Escalate; Close out and hand over; Close out and hand over; Close out and hand over; Close out and hand over; Close out and hand over |
| automation | `engine-operations` | 16 | Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Set up the workspace; Provision; Compose; Automate; Sources and auth; Author playbooks; Retire; Close out and hand over; Close out and hand over; Close out and hand over; Close out and hand over; Close out and hand over |

## C. Cheat sheet

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"

$sdd init . --here --integration kilocode --script ps
$sdd feature new "Build X" --slug x
$sdd template resolve spec-template --raw

$sdd extension add bug
$sdd preset add lean
$sdd bundle install bugfix
$sdd workflow run speckit --input spec="Build X"

$sdd playbook list --domain software
$sdd playbook start product-zero-to-one --path . --param product="X" --param stack="Python"
$sdd playbook gate product-zero-to-one --item c1="proof"
$sdd playbook next product-zero-to-one

$sdd plan "$env:SDD_PLANS\route-a-plan-2026" init --vault "$env:SDD_PLANS\career"
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" today
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" tick p01-w01-t1 --evidence "proof"
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" close --shipped "done"
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" week
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" gate 1

$sdd artifact list
$sdd doctor
```



---

