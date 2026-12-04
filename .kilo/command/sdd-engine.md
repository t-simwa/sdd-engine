---
description: SDD engine — spec-driven delivery, bug triage, idea assessment, and the full Spec Kit toolchain locally
---

Use the `sdd-engine` skill. Engine:
`$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py`

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
```

## Step 0 — Open the menu

If `$ARGUMENTS` already names a valid mode (for example `/sdd-engine specify Build X`, or
`/sdd-engine bug-fix slug=login-crash`), validate it first:

```powershell
$sdd mode <mode>
```

If it resolves, skip the menu and go to Step 1c. Otherwise load the engine-backed menu:

```powershell
$sdd menu
```

Ask with the `question` tool, using exactly these two options from `root`:

Header: `SDD engine`
Question: "What should the SDD engine do?"
Options:

| Label | Description |
|---|---|
| Start a playbook | Browse stage-gated workflows, then resume or start a project |
| Explore all features | Browse or search every individual SDD feature, inspect it and run it |

Wait for the answer. Do not pick an option yourself.

## Step 1 — Route the choice

### Start a playbook

Playbooks are end-to-end workflows where **every stage ends with a gate**. The catalog lives in
`assets/playbooks/catalog.json`; the full reference is `references/playbooks.md`.

1. Ask for the domain (single select):

| Domain | Covers |
|---|---|
| Software | Product Zero-to-One, Production Feature, Open-Source Tool, Mobile App, API/SDK Platform, Frontend & Accessibility, Legacy Migration, Automation/Internal Tool |
| Business | Micro-SaaS, Consulting Engagement, Proposal/Tender (incl. grants), Launch/GTM, Venture Validation, E-commerce Store |
| Plan | Long-Horizon Plan Execution (Route A, Pathway, Wealth), Personal Operations |
| Research | Research Brief |
| Writing | Long-form Guide / Course, Content Engine |
| Data | Data / ML System, AI/LLM Product, Analytics/Data Product |
| Security | Security Hardening, Incident/Bug Remediation, Compliance Readiness |
| Career | Career Evidence Pack |
| Automation | Engine Operations (meta: extensions, presets, bundles, catalogs, auth, hooks, workflows, overlays, steps, functions, upgrade, uninstall) |

2. Run `playbook list --domain <domain>` and present the returned playbooks (id, name, purpose).
   Ask which one. If the user names one directly, skip this question.
3. Run `$sdd playbook open <id>` and present its `next_question`:
   - resume a known project from the returned list;
   - open another existing SDD project with `$sdd playbook open <id> --project "<PATH>"`;
   - start a new project with `$sdd playbook new <id> --name "<NAME>" --param key="value"`.
   New projects default to `D:\Projects\<slug>` unless the user supplies `--path`. If `D:\Projects` is missing or unavailable, stop and ask for another path.
   The project is registered globally and mirrored in `.specify/sdd-project.json` immediately.
4. If the user chose an existing project, run:
   `$sdd playbook resume <id> --path "<PROJECT>"` (or the `--stage` they name).
   If new, ask every required parameter from `playbook show <id>` and run `playbook new`.
   Never invent parameters.

5. Execute the returned stage: run its modes in the listed order, following each mode document.
   Produce the artifacts the stage names.
6. Ask for the stage evidence, then `$sdd playbook gate <id> --path "<PROJECT>" --evidence "<proof>"`.
   If the user will not provide evidence, use `--override --reason "<verbatim>"`.
7. `$sdd playbook next <id>` and repeat. Stop when the user stops; report the current stage, the
   evidence recorded, and the next gate.

**Resume** an existing playbook with `playbook open <id>` or `playbook projects --playbook <id>`;
choose a project and continue from the exact stage, question and saved answer. Use
`playbook projects --verify` to detect changed state, `playbook relocate` for moved folders,
`playbook project` for pin/archive/rename, `playbook dashboard` for portfolio progress, and
`playbook export` / `playbook import` for portable state bundles.

**Compose a custom playbook**: choose *Engine Operations* → `playbook-compose` (or run
`playbook stages`, pick an ordered set, then `playbook compose --name "..." --stages a,b,c`).
Custom playbooks live in `.playbooks/defs/` and use the same gates and evidence rules. Portable YAML versions are installed as `pb-<id>` workflows for agents with CLI
dispatch; on Kilo prefer the playbook commands above.



### Explore all features

Use the engine-backed catalog from `$sdd menu`; never invent features or descriptions.

1. Ask with the `question` tool. Header: `Explore features`. Question: "How do you want to explore?"
   Options: `Browse by category`, `Search all features`, `Back to main menu`, `Exit`.
2. Browse: present `categories` as options using each category's name and description. On choice,
   run `$sdd menu --category <id>` and present its features (name + purpose). Header: `Choose feature`.
3. Search: ask "What feature are you looking for?" then run `$sdd menu --search "<query>"`.
   Present matching features (name + purpose + category). If none, say so and offer Back/Exit.
4. On feature selection, show a detail screen:
   - Name
   - Purpose
   - Required inputs
   - Example command (`usage`)
   - Related features
   Ask with the `question` tool: `Run feature`, `Back`, `Search again`, `Exit`.
5. If `Run feature` is selected:
   - For `playbook-start`, route to the Start a playbook flow above.
   - Otherwise continue to Step 1c with the selected mode and its required inputs.
6. Always include Back and Exit; never trap the user in a submenu.

## Step 1c — Ask for the input source, then missing inputs

For every stage, including stage 1, ask the engine-backed input-source prompt **before** any stage
question:

```powershell
# Use an existing plan, engine research, or both
$sdd playbook intake <id> --stage <stage> --source both --plan "<FILE>" --source-url "<URL>" --plan-text "<TEXT>" --plan-folder "<FOLDER>" --repo "<URL>" --path "<PROJECT>"
```

Present `intake_question` / `input_source_prompt` with every option and description. Every option must
show its recommendation, rationale and confidence. If the user selects `Select all recommended`, pass
`--select-all-recommended` to `playbook answer`.

If the source is `existing` or `both`, ingest the plan with `playbook intake`. If the source is
`research` or `both`, perform cited Parallel research for that stage before asking any question. If
the existing plan and research disagree, show the conflict and ask the user to choose with evidence.
Record the source on every answer with `--provenance plan|user|research|brainstorm`.

Never invent a description, path, URL, slug, bug report, idea, stack or file name. If the chosen mode
needs an input that was not supplied, ask with the `question` tool before Step 2.

| Mode | Required input | Ask |
|---|---|---|
| `specify` | Feature description | "Describe the feature in one paragraph" |
| `clarify` | optional focus area | "Focus on which area, or do a broad pass?" |
| `plan` | Stack and constraints | "Language/runtime, dependencies, storage, testing?" |
| `constitution` | Principles | "Which 4–6 principles should govern this project?" |
| `bug-assess` | Bug report text or URL + slug | "Paste the report/URL; what slug should I use?" |
| `bug-fix`, `bug-test` | Slug | "Which bug slug?" |
| `assess-intake` | Idea text + slug | "Describe the idea and give it a short slug" |
| `assess-*` | Slug (and problem for shape/decide) | "Which assessment slug?" |
| `init` | Target directory and script variant | "Where, and `ps`, `py`, or `sh`?" |
| `uninstall` | Scope | "Components only, plus commands, or everything including specs?" |
| `overlay` add | Overlay file | "Which overlay YAML file?" |
| `workflow` run | Workflow id and declared inputs | "Which workflow and inputs?" |
| `catalog` add | URL and component type | "Which URL and for which component type?" |
| Playbook compose | Stage ids in order and a name | "Which stages, in what order, and what should it be called?" |
| Playbook start/resume | Playbook id and its required parameters | "Which playbook, and what are the required inputs?" |
| `plan-init`, `plan-import`, `plan-status`, `today`, `close`, `week`, `month`, `gate`, `metrics`, `portfolio`, `research`, `doc`, `vault` | Plan folder (unless already inside one) | "Which plan folder?" |
| `gate` | Phase number and evidence | "Which phase, and what proves each criterion?" |
| `portfolio` init | Project id and target path | "Which F1–F5 system, and where should the repo live?" |
| Everything else | Usually nothing | Ask only if the user's prompt needs a choice |

Offer concrete options where possible, and let free-text carry pasted content.

### Playbook question protocol (mandatory)

Every playbook question is a structured interview, not a blank text box. Follow this protocol exactly.

1. Run `$sdd playbook interview <id> --stage <stage> --path "<PROJECT>"` before asking anything.
2. Read `next_interview_question`. If `research_required` is true, perform deep research **before**
   presenting options:
   - use `parallel_web_search` with the request's `queries` and `source_types`;
   - fetch the highest-value sources with `parallel_web_fetch` and a focused objective;
   - record the cited findings and researched options with
     `$sdd playbook research <id> --stage <stage> --question <question> --status complete --option "Label|Description" --finding "..." --source "URL" --title "..." --path "<PROJECT>"`.
3. Never ask a question with free text only. Ask with the `question` tool using the
   `question_tool` object from the interview response, or the matching batch in `question_batches`.
4. Include every option returned by the engine, including `Research and recommend options`,
   `Brainstorm with me`, and `Defer to discovery`. Never silently drop options or collapse them
   into "Other". These three are separate actions, not normal answer values.
5. Set `multiple: true` when the engine marks the question multiple; allow several selections.
   Questions marked single choice must remain single. Action options are exclusive: selecting one
   overrides normal values for that answer.
6. Every option label must be accompanied by its description. If a description is missing, do not
   ask the question; research first and add the missing description.
7. If the user chooses `Research and recommend options`, perform the research, show the cited
   recommendations, rebuild the options, and ask again.
8. If the user chooses `Brainstorm with me`, pause the question and ask the returned
   `brainstorm_request.question_tool` questions. Return a shortlist of 4–8 options with
   descriptions, offer optional Parallel research, then ask the original question again.
9. If the user chooses `Defer to discovery`, record it with
   `--defer-to-discovery --note "<assumption>"`. It becomes an open discovery item, and the stage
   gate stays blocked until it is resolved or explicitly overridden with `--override --reason`.
10. After every gate pass, gate failure, stage completion, or resume, present the `next_question` menu.
    Never stop after a stage and never advance silently.

**Resume** an existing playbook with `playbook status` (choose an id if several) and continue from
the active stage. `playbook resume <id> --stage <stage>` can jump to any stage and preserves all
captured answers and research.

## Step 1d — Stage execution protocol

### Stage todo list

At the start of every stage, create one Kilo todo list from `stage_todos`:

```text
research → intake → every stage question → artifact → gate → navigator
```

Mark each item completed immediately after it is actually done. Do not batch completions. Clear the
todo list only after the stage is gated and the navigator is presented.

### Stage navigator, before and after every stage

Before asking any stage question and again after the gate, present `stage_navigator` with the
`question` tool. It lists all stages with their status and gate state. Provide:

- `Skip a stage` → `$sdd playbook stage <id> --stage <n> --action skip`
- `Redo a stage` → `$sdd playbook stage <id> --stage <n> --action redo` (archives the old attempt)
- `Return to interview` → continue normally

Skipping invalidates dependent downstream gates. Redoing archives previous answers and research.

### Research before each stage

Before presenting any stage question, run `stage_research_request` with Parallel search and fetch.
Compile recommended options from the project details and the cited findings. Record them with
`$sdd playbook research <id> --stage <stage> --question <qid> ...` or at stage level.

If the research contradicts the project details, create one change at a time:

```powershell
$sdd playbook change <id> --stage <stage> --aspect "<aspect>" `
  --current "<current detail>" --proposed "<research-backed detail>" `
  --reason "<evidence>" --source "<URL>" --path "<PROJECT>"
```

Ask `Approve change`, `Reject change` or `Defer change` for each change. Approve updates the
project brief; reject records an exception; defer retains the original and revisits it later.

### Brainstorm research

When the user chooses `Brainstorm with me`, research `brainstorm_request.research_request` with
Parallel search and fetch **before** asking the brainstorming questions. Present every recommended
option with a specific reason and cited source. All recommended brainstorm options carry the
`(Recommended)` tag.

## Step 2 — Preflight

**Plan modes first.** If the chosen mode is one of: `plan-init`, `plan-import`, `plan-status`,
`today`, `close`, `week`, `month`, `gate`, `metrics`, `portfolio`, `research`, `doc`, `vault` — skip
the `.specify` preflight entirely and use the plan workspace:

```powershell
$sdd plan "<PLAN_FOLDER>" status
```

If `.sdd/` does not exist, say so and offer `plan-init` (ask for the folder and vault path). If it
does exist, continue to Step 3.

**Code modes.** Otherwise:

```powershell
$sdd preflight --root .
$sdd status --root .
```

If the project has no `.specify/`, offer `init` first (ask). If preflight fails, report the failing
check and stop.

## Step 3 — Resolve the mode and follow it

```powershell
$sdd mode <mode>
```

Read the returned `path` and follow it exactly. It names the vendor prompt to read, the engine calls
to make, the outputs, and the verification.

For plan modes, the first engine call is always `plan <folder> status` (or `plan init`); if it fails
because `.sdd/` is missing, ask for the folder and offer `plan-init`.

## Step 4 — Report the result

Report: mode, files written, verification evidence (commands and output), and the next sensible mode.
For workflow runs, report the run id and status. Do not claim success without an observable check.

## Sentinel handling

| Engine exit | Meaning | Ask |
|---|---|---|
| 3 | Gate paused | Use the `question` tool for the gate message/options, then `workflow resume <run> --input <verdict_input or choice>=<answer>` |
| 4 | Pending agent step | Perform `mode` in chat, then `workflow resume <run> --complete-step <step> --output "<summary>"` |
| 5 | Shell approval required | Show `shell_steps`, ask, then re-run with `--approve` |
| 1 | Error | Report the exact JSON error; do not retry blindly |

Any engine `needs_approval`/`pending` JSON is part of the contract. Never force progress by editing
`.specify/runs/*.json`.

## Rules

- Hooks are prompts: query with `$sdd hooks event <event>` and wait. Never auto-execute, even when
  `optional: false`.
- Shell steps run with the user's privileges: always show the commands and get per-run approval.
- Custom steps/functions execute Python: require explicit approval before `--trust`.
- No telemetry, no background processes, no auto-update.
- Keep writes inside the project and the `sdd-engine` skill directory.
- Do not hand-edit `.specify/state.json`, `.kilo/commands/`, or vendored assets; use the engine or a
  project override.
