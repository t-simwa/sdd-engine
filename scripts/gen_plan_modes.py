"""Generate plan-execution mode docs for sdd-engine."""

from pathlib import Path

MODES = Path(__file__).resolve().parent.parent / "modes"
MODES.mkdir(exist_ok=True)

ENGINE = 'python "$env:USERPROFILE\\.config\\kilo\\skills\\sdd-engine\\scripts\\sdd.py"'
RULES = """- Ask with the `question` tool for any missing folder, phase, task or evidence.
- Hard evidence is required for completion: a URL, file path, screenshot path, or command output.
- Never rewrite plan prose without the engine backup + `--yes` path.
- Do not claim a gate passed without running the gate command."""
ROOT = "C:\\Users\\Ted Simwa\\Desktop\\Vanity\\Education\\career-research"


def page(name, title, authority, purpose, steps, calls, outputs, verify, rules=""):
    body = f"""# Mode: {title}

**Authority:** {authority}

## Purpose

{purpose}

## Steps

{steps}

## Engine calls

```powershell
$sdd = {ENGINE}
{calls}
```

## Outputs

{outputs}

## Verify

{verify}

## Rules

{rules or """- Ask with the `question` tool for any missing folder, phase, task or evidence.
- Hard evidence is required for completion: a URL, file path, screenshot path, or command output.
- Never rewrite plan prose without the engine's backup + `--yes` path.
- Do not claim a gate passed without running the gate command."""}
"""
    (MODES / f"{name}.md").write_text(body, encoding="utf-8")


page(
    "plan-init",
    "Plan Init",
    "CFG — creates `.sdd/` inside a plan folder",
    "Import an existing long-horizon plan folder into an executable workspace.",
    """1. Ask which plan folder (default example: `route-a-plan-2026`) and confirm the vault path
   (`career-research\\career`).
2. Run `plan init`. Report phases, weeks, tasks, checkboxes, portfolio projects, and metrics found.
3. Do not start executing tasks in this mode; end with `plan-status` and `today` as the next step.""",
    f"""$sdd plan "{ROOT}\\route-a-plan-2026" init --vault "{ROOT}\\career"
$sdd plan "{ROOT}\\route-a-plan-2026" status""",
    "- `<plan>\\.sdd\\plan.json`, `.sdd/state.json`",
    "- `status` shows 12 phases and a cursor; `plan.json` lists every week and task.",
)

page(
    "plan-import",
    "Plan Import",
    "CFG — refreshes the model, preserves progress",
    "Re-parse plan documents after edits or gap-closure updates.",
    """1. Ask which plan folder.
2. Warn that import re-parses docs; task completion state is preserved by task id.
3. Run `plan import` and report changed counts.
4. If ids changed because a week was renamed, show the diff and ask before ticking anything.""",
    f"""$sdd plan "{ROOT}\\route-a-plan-2026" import
$sdd plan "{ROOT}\\route-a-plan-2026" status""",
    "- `.sdd/plan.json` refreshed; `.sdd/state.json` task records preserved",
    "- Phase/week/task counts match the documents; no completed task is lost.",
)

page(
    "plan-status",
    "Plan Status",
    "READ-ONLY",
    "Show phase progress, cursor, gate decisions, metrics and projects.",
    """1. Run `plan status`.
2. Report: current phase/week/day, tasks done per phase, gate decisions, evidence count, portfolio.
3. Name the next action: `today` if a phase is active, `gate` if the phase is complete.""",
    f"""$sdd plan "{ROOT}\\route-a-plan-2026" status""",
    "- Chat report only",
    "- Numbers match `.sdd/state.json`; no files changed.",
)

page(
    "today",
    "Today",
    "ART + SRC — executes the day's plan",
    "Produce and execute today's task list from the active phase/week/day.",
    """1. Run `plan today` (optionally `--phase/--week/--day`). Read `.sdd/context/current.md`.
2. Show the tasks and the day-script time guide. Ask which tasks were actually done.
3. For each completed task, tick with hard evidence:
   `plan tick <id> --evidence "<url|path|output>" [--counter N]`.
4. If a task has no evidence, ask; use `--override --reason` only with explicit consent.
5. Run `plan close --shipped "<what exists now>" --note "<one line>"` to write the daily log and
   advance the cursor.""",
    f"""$sdd plan "{ROOT}\\route-a-plan-2026" today
$sdd plan "{ROOT}\\route-a-plan-2026" tick p01-w01-t1 --evidence "https://github.com/..."
$sdd plan "{ROOT}\\route-a-plan-2026" close --shipped "Git, Node, Python installed" --note "Setup day" """,
    "- `.sdd/context/current.md`, `.sdd/daily/YYYY-MM-DD.md`, updated task state",
    "- Every completed task has an evidence entry; the cursor moved one day.",
)

page(
    "close",
    "Close Day",
    "ART — writes the daily log",
    "Close the current day without re-planning it.",
    """1. Ask for one line of shipped evidence and an optional note.
2. Run `plan close`; report completed vs pending and the next cursor day.""",
    f"""$sdd plan "{ROOT}\\route-a-plan-2026" close --shipped "<shipped>" --note "<note>" """,
    "- `.sdd/daily/YYYY-MM-DD.md`",
    "- Daily note exists and lists completed/pending tasks.",
)

page(
    "week",
    "Weekly Review",
    "ART — writes the weekly note",
    "Review the week, record metrics, and set next week's focus.",
    """1. Run `plan week` and show completed/pending/evidence.
2. Ask the four review questions from file 14 (shipped, numbers, learning, constraint).
3. Set each metric the user reported: `plan metrics --set "<name>" --value N`.
4. Append the review text with `plan doc log --text "..."`; export the vault if asked.""",
    f"""$sdd plan "{ROOT}\\route-a-plan-2026" week
$sdd plan "{ROOT}\\route-a-plan-2026" metrics --set "Monthly income" --value 0
$sdd plan "{ROOT}\\route-a-plan-2026" doc log --text "<review>"
$sdd plan "{ROOT}\\route-a-plan-2026" vault""",
    "- `.sdd/weeks/phase-NN-wNN.md`, metrics entries, vault weekly note",
    "- Weekly note exists; metrics updated; next week's tasks identified.",
)

page(
    "month",
    "Monthly Checkpoint",
    "ART",
    "Summarise the phase, metrics and decisions for the month.",
    """1. Run `plan month`.
2. Show phase progress, gate criteria, metric snapshot and any overrides.
3. Ask whether to refresh the vault and which decisions to record.""",
    f"""$sdd plan "{ROOT}\\route-a-plan-2026" month
$sdd plan "{ROOT}\\route-a-plan-2026" vault""",
    "- `.sdd/months/phase-NN-mNN.md`",
    "- Monthly note exists and matches current progress.",
)

page(
    "gate",
    "Gate Review",
    "ART — writes a gate report",
    "Evaluate a phase against its gate criteria and evidence, then record the decision.",
    """1. Ask which phase. Run `plan gate <n>`; show tasks missing, criteria, and evidence gaps.
2. Ask for missing evidence per criterion; add it:
   `plan evidence --task "<id>" --value "<proof>" --note "<criterion text>"`.
3. Re-run `plan gate <n> --decision go`.
4. If evidence is genuinely unavailable, offer `--override --reason`; record the reason verbatim.
5. Decisions: go, hold, recycle, kill. Never advance without running the command.""",
    f"""$sdd plan "{ROOT}\\route-a-plan-2026" gate 1
$sdd plan "{ROOT}\\route-a-plan-2026" gate 1 --decision go
$sdd plan "{ROOT}\\route-a-plan-2026" gate 1 --decision go --override --reason "<reason>" """,
    "- `.sdd/gates/phase-NN.md`, state gate record",
    "- Decision is recorded with counts and evidence; overrides include a reason.",
)

page(
    "metrics",
    "Metrics",
    "ART",
    "Record or inspect the twelve plan metrics.",
    """1. Ask which metric and the value (numbers, plus currency/unit if relevant).
2. Run `plan metrics --set "<name>" --value N --note "<unit/context>"`.
3. To inspect, run `plan metrics` and show the latest value per name.""",
    f"""$sdd plan "{ROOT}\\route-a-plan-2026" metrics
$sdd plan "{ROOT}\\route-a-plan-2026" metrics --set "Monthly income" --value 150000 --note "KES" """,
    "- `.sdd/state.json` metrics entries",
    "- New entry appears in `plan metrics` and in the monthly/weekly notes.",
)

page(
    "portfolio",
    "Portfolio",
    "CFG — initialises production systems",
    "Track F1–F5 systems and start each as its own SDD project.",
    """1. Run `plan portfolio list` and show status/repo.
2. To start one: ask for the target path (default `D:\\Projects\\<slug>`) and confirm explicitly.
3. Only after confirmation run `plan portfolio init --project F1 --path <path> --yes`.
4. Then open that project and run `constitution`, `specify`, `plan`, `tasks`, `implement` with
   gates between phases.""",
    f"""$sdd plan "{ROOT}\\route-a-plan-2026" portfolio list
$sdd plan "{ROOT}\\route-a-plan-2026" portfolio init --project F1 --path "D:\\Projects\\mcp-manifest" --yes""",
    "- New SDD project at the chosen path; `.sdd` records the repo link",
    "- `portfolio list` shows the repo; the target contains `.specify/`.",
)

page(
    "research",
    "Research",
    "ART — stores citations",
    "Collect fresh, cited evidence for a decision, gate or venture.",
    """1. Identify the exact question. Use the `parallel_web_search` tool with 2–3 queries, then fetch the
   highest-value sources with `parallel_web_fetch`.
2. Record each material claim: `plan research --claim "..." --url "..." --title "..." --published "YYYY-MM-DD"`.
3. Report conflicts and confidence; never present inference as fact.""",
    f"""$sdd plan "{ROOT}\\route-a-plan-2026" research --claim "<claim>" --url "<url>" --title "<title>" --published "2026-11-30" """,
    "- `.sdd/state.json` research entries",
    "- Every claim recorded has a URL and date; gaps are named.",
)

page(
    "doc",
    "Plan Documents",
    "CFG — writes with backups",
    "Sync checkboxes, append a progress block, regenerate TXT/PDF.",
    """1. Explain that `sync` changes plan Markdown and always writes a backup under `.sdd/backups/`.
2. Ask for explicit confirmation before running with `--yes`.
3. `doc render` regenerates `.txt` and `.pdf` (reportlab) from the Markdown source.
4. `doc log` appends a dated entry to the engine log (not the plan prose).
5. Never rewrite prose wholesale; use `doc log` or edit manually.""",
    f"""$sdd plan "{ROOT}\\route-a-plan-2026" doc sync --phase 1 --yes
$sdd plan "{ROOT}\\route-a-plan-2026" doc render --phase 1
$sdd plan "{ROOT}\\route-a-plan-2026" doc log --text "<entry>" """,
    "- Backups, updated markdown, regenerated `.txt`/`.pdf`",
    "- Backup path reported; PDF opens and contains the phase content.",
)

page(
    "vault",
    "Vault Export",
    "CFG — writes the Obsidian vault",
    "Export plan state into the career vault structure from file 14.",
    """1. Run `plan vault`; report the path and files written.
2. The export is additive: it never deletes notes.
3. For Obsidian, open the vault folder once (`career-research\\career`).""",
    f"""$sdd plan "{ROOT}\\route-a-plan-2026" vault""",
    "- `career/00-inbox` … `11-decisions`, phase notes, daily/weekly notes",
    "- Vault contains `plan-index.md`, phase notes and the latest daily/weekly files.",
)

print("plan modes written")
