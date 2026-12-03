# Plan Execution Playbook

How to use `sdd-engine` on a long-horizon plan such as `route-a-plan-2026`. The plan documents stay
the source of truth; `.sdd/` holds state, evidence, day packs and reviews.

## The model

| Layer | Where | What it means |
|---|---|---|
| Source plan | `route-a-plan-2026\NN-*.md` | Phases, weeks, day scripts, gates, projects |
| State | `<plan>\.sdd\` | Cursor, task completion, evidence, metrics, gate decisions |
| Day packs | `.sdd\context\current.md`, `.sdd\days\` | What to do now, sliced so the agent reads 1–2 KB, not 120 KB |
| Reviews | `.sdd\daily\`, `.sdd\weeks\`, `.sdd\months\` | Dated records |
| Vault | `career-research\career\` | Obsidian view: daily, weekly, phases, metrics, decisions |
| Portfolio | `D:\Projects\<F1–F5>` | Each shipped system is its own SDD project |

One plan folder = one workspace. Route A, Pathway and Wealth Pathway are separate workspaces with
separate `.sdd/` state.

## First-time setup

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$plan = "$env:SDD_PLANS\route-a-plan-2026"

$sdd plan $plan init --vault "$env:SDD_PLANS\career"
$sdd plan $plan status
$sdd plan $plan days --phase 1      # build day packs for the first phase
```

What the import produces: 12 phases, 114 weeks, ~1,300 scheduled tasks, 147 existing checkboxes,
F1–F5 projects and the twelve metrics. No dates are imposed; the cursor moves by week/day.

## The daily loop (10–30 minutes total)

1. **Plan the day** — `/sdd-engine today`. The engine selects the current phase/week/day, writes
   `.sdd/context/current.md`, and lists the day's tasks with their proof line.
2. **Do the work** — the agent executes or prepares the tasks you approve (writing, research, code,
   outreach drafts, applications).
3. **Record proof** — for each finished task:
   `plan tick <id> --evidence "<URL|path|command output>"`.
   No evidence, no tick; an override needs `--override --reason` and is logged permanently.
4. **Close** — `/sdd-engine close` writes the daily note and advances one day.

Tip: `today` is canonical. Day scripts from the plan supply the time blocks; week tables supply the
checkable tasks. That keeps gate counts honest and avoids double-counting.

## Weekly loop

1. `/sdd-engine week` — completed, pending, evidence.
2. Answer file 14's four questions; record metrics:
   `plan metrics --set "Monthly income" --value 0 --note KES`.
3. `plan doc log --text "<review>"`; `plan vault` if you want the Obsidian copy updated.

## Monthly loop

1. `/sdd-engine month` — phase progress, gate criteria, metric snapshot, overrides.
2. Close stale work; re-read the phase's kill criteria.
3. `plan vault` to refresh the monthly view.

## Gate review (the part that keeps the plan honest)

Gates follow stage-gate practice: deliverables + criteria + evidence + a decision.

1. `/sdd-engine gate` and choose the phase.
2. The engine lists missing tasks and criteria without matching evidence.
3. For each criterion add evidence whose note quotes the criterion:
   `plan evidence --task p01-c014 --value "https://..." --note "Four systems live at public URLs"`.
4. Re-run `plan gate 1 --decision go`. If evidence is genuinely unavailable, use
   `--override --reason "<verbatim reason>"`; the report keeps the gap.
5. Decisions are `go`, `hold`, `recycle`, `kill`. A `go` is recorded in `.sdd/gates/phase-01.md`.

## Portfolio systems (F1–F5)

`/sdd-engine portfolio` lists them. Starting one asks for a path (default `D:\Projects\<slug>`),
confirms, then scaffolds a full SDD project there. Inside that repo you use the normal loop:
`constitution → specify → clarify → plan → tasks → implement → converge`, with a gate after each
artifact before the next begins.

## Documents and the vault

- `plan doc sync --phase N --yes` ticks existing checkboxes and appends a managed progress block.
  Every write first copies the file to `.sdd/backups/<timestamp>/`.
- `plan doc render --phase N` regenerates `.txt` and `.pdf` (reportlab) from the Markdown source.
- `plan vault` writes the Obsidian structure (`00-inbox` … `11-decisions`) additively.

## Worked example — Route A, Phase 1, Week 1, Day 1

```powershell
$sdd plan $plan today
# shows: Install VS Code/Git/Node/Python; install an AI coding agent; day-script time guide

$sdd plan $plan tick p01-w01-t1 --evidence "git --version; node -v; python --version"
$sdd plan $plan tick p01-w01-t2 --evidence "screenshot: copilot-signin.png"
$sdd plan $plan close --shipped "Toolchain installed and signed in" --note "First day done"
```

Tomorrow, `today` returns Day 2. At the end of Week 1, `week` writes the review. At Week 13,
`gate 1` refuses to pass until the four systems, the paid engagement (or role) and the outreach
numbers have evidence.

## Anti-patterns

- Ticking tasks without a link, path or output. The gate will not accept it.
- Reading a 120 KB phase file every session; use the context pack the engine writes.
- Running SDD on a one-line task; the plan's own week tables already handle those.
- Letting the vault become the source of truth; it is an export.
- Editing plan prose directly and then re-importing without checking ids. Use `doc sync`/`doc log`.
