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
