"""Generate the full handbook (Markdown + PDF) from live modes and catalog."""

from __future__ import annotations

import json
import re
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
DOCS = REPO / "docs" / "guide"
DOCS.mkdir(parents=True, exist_ok=True)
(DOCS / "pdf").mkdir(exist_ok=True)

CAT = json.loads((REPO / "assets/playbooks/catalog.json").read_text(encoding="utf-8"))
MODES: dict[str, dict] = {}
for path in sorted((REPO / "modes").glob("*.md")):
    text = path.read_text(encoding="utf-8")
    title = re.search(r"^# Mode: (.+)$", text, re.M)
    auth = re.search(r"\*\*Authority:\*\* (.+)", text)
    purpose = re.search(r"## Purpose\n\n(.+?)(?:\n\n|$)", text, re.S)
    MODES[path.stem] = {
        "title": title.group(1).strip() if title else path.stem,
        "authority": auth.group(1).strip() if auth else "",
        "purpose": re.sub(r"\s+", " ", purpose.group(1)).strip() if purpose else "",
        "body": text.split("\n", 1)[1].strip() if "\n" in text else text,
    }

GROUPS = {
    "SDD processes": [
        "constitution",
        "specify",
        "clarify",
        "plan",
        "checklist",
        "tasks",
        "analyze",
        "implement",
        "converge",
    ],
    "Bug processes": ["bug", "bug-assess", "bug-fix", "bug-test"],
    "Idea assessment": [
        "assess",
        "assess-intake",
        "assess-research",
        "assess-define",
        "assess-shape",
        "assess-decide",
    ],
    "Project and setup": [
        "init",
        "status",
        "feature",
        "doctor",
        "upgrade",
        "uninstall",
        "integration",
    ],
    "Customize": [
        "extension",
        "preset",
        "bundle",
        "catalog",
        "auth",
        "hooks",
        "workflow",
        "overlay",
        "step",
        "function",
        "template",
        "artifact",
    ],
    "Playbook control": ["playbook-start", "playbook-resume", "playbook-compose"],
    "Plan execution": [
        "plan-init",
        "plan-import",
        "plan-status",
        "today",
        "close",
        "week",
        "month",
        "gate",
        "metrics",
        "portfolio",
        "research",
        "doc",
        "vault",
    ],
}

CHAPTERS = [
    ("00-index.md", "Contents"),
    ("01-getting-started.md", "Getting started"),
    ("02-concepts.md", "Concepts and glossary"),
    ("03-launcher.md", "The /sdd-engine launcher"),
    ("04-cli-reference.md", "Engine CLI reference"),
    ("05-process-modes.md", "Process modes: SDD, bug and idea assessment"),
    ("06-project-and-customization.md", "Project and customization modes"),
    ("07-plan-execution.md", "Plan execution"),
    ("08-playbooks-overview.md", "Playbooks overview and composition"),
    ("09-software-playbooks.md", "Software playbooks"),
    ("10-business-playbooks.md", "Business playbooks"),
    ("11-plan-playbooks.md", "Plan playbooks"),
    ("12-research-playbooks.md", "Research playbook"),
    ("13-writing-playbooks.md", "Writing playbooks"),
    ("14-data-playbooks.md", "Data playbooks"),
    ("15-security-playbooks.md", "Security playbooks"),
    ("16-career-automation-playbooks.md", "Career and automation playbooks"),
    ("17-worked-examples.md", "Worked examples"),
    ("18-security-model.md", "Security and trust model"),
    ("19-troubleshooting-faq.md", "Troubleshooting and FAQ"),
    ("20-migration-upgrade.md", "Migration and upgrade"),
    ("21-engine-internals.md", "Engine internals"),
    ("22-appendices.md", "Appendices: indexes and cheat sheet"),
]


def write(name: str, text: str) -> None:
    (DOCS / name).write_text(text.rstrip() + "\n", encoding="utf-8")


def mode_card(mid: str) -> str:
    m = MODES[mid]
    return (
        f"### `{mid}` — {m['title']}\n\n"
        f"**Authority:** {m['authority']}\n\n"
        f"**In plain terms:** {m['purpose']}\n\n"
        f"{m['body']}\n"
    )


def index() -> str:
    lines = [
        "# SDD Engine Handbook",
        "",
        "Every feature, mode and playbook, explained in plain language.",
        "",
        "```mermaid",
        "flowchart LR",
        "  A[Idea] --> B[Constitution] --> C[Specify] --> D[Clarify] --> E[Plan]",
        "  E --> F[Checklist] --> G[Tasks] --> H[Analyze] --> I[Implement] --> J[Converge]",
        "  J -->|gaps| G",
        "  J -->|clean| K[Release]",
        "```",
        "",
        "ASCII:",
        "",
        "```",
        "Idea -> Constitution -> Specify -> Clarify -> Plan -> Checklist -> Tasks",
        "     -> Analyze -> Implement -> Converge -> (gaps? Tasks) / Release",
        "```",
        "",
        "## Contents",
        "",
    ]
    for i, (f, t) in enumerate(CHAPTERS):
        lines.append(f"{i}. [{t}]({f})")
    lines += [
        "",
        "Mermaid diagrams render on GitHub and the docs site; every diagram has an ASCII",
        "equivalent that also renders in the PDF.",
        "",
    ]
    return "\n".join(lines)


def getting_started() -> str:
    return """# 1. Getting started

## 1.1 What problem this solves

Agent work fails when it builds the wrong thing, drifts, or cannot prove what shipped. SDD Engine
fixes that with a simple loop: write what should exist, check it is clear, plan it, break it into
tasks, build, then prove it. The same engine runs long-horizon plans day by day and ships 27
stage-gated playbooks.

## 1.2 Install

Requires Python 3.11+; Windows PowerShell 5.1 works.

```powershell
cd "$env:USERPROFILE\\Desktop\\Vanity\\Projects\\sdd-engine"
python -m pip install -e ".[dev]"
./scripts/install-skill.ps1
```

The installer copies the repo to `$env:USERPROFILE\\.config\\kilo\\skills\\sdd-engine` and the launcher
to `$env:USERPROFILE\\.kilo\\command\\sdd-engine.md`. Reload Kilo afterwards.

```powershell
$sdd = python "$env:USERPROFILE\\.config\\kilo\\skills\\sdd-engine\\scripts\\sdd.py"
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
$plan = "$env:SDD_PLANS\\route-a-plan-2026"
$sdd plan $plan init --vault "$env:SDD_PLANS\\career"
$sdd plan $plan today
$sdd plan $plan tick p01-w01-t1 --evidence "https://github.com/..."
$sdd plan $plan close --shipped "Toolchain installed"
```

## 1.5 When unsure

Run `/sdd-engine` and follow the menus. It asks one category question, one mode/playbook question,
then only the inputs it still needs.
"""


def concepts() -> str:
    return """# 2. Concepts and glossary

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
"""


def launcher() -> str:
    return """# 3. The /sdd-engine launcher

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
"""


def cli_reference() -> str:
    return """# 4. Engine CLI reference

`--root <project>` and `--json` are accepted anywhere. Success prints JSON.

```powershell
$sdd = python "$env:USERPROFILE\\.config\\kilo\\skills\\sdd-engine\\scripts\\sdd.py"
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
"""


def process_modes() -> str:
    intro = """# 5. Process modes

Follow each mode exactly. The agent reads its vendor prompt and substitutes engine calls for upstream
scripts. Standard flow: resolve → ask inputs → engine call → artifact → verify → report.

"""
    mids = GROUPS["SDD processes"] + GROUPS["Bug processes"] + GROUPS["Idea assessment"]
    return intro + "\n".join(mode_card(m) for m in mids)


def project_modes() -> str:
    intro = """# 6. Project and customization modes

Scaffolding, integrations, components, catalogs, credentials, hooks, workflows, overlays, steps,
functions and introspection. Engine Operations uses them in one gated flow.

"""
    mids = GROUPS["Project and setup"] + GROUPS["Customize"] + GROUPS["Playbook control"]
    return intro + "\n".join(mode_card(m) for m in mids)


def plan_execution() -> str:
    intro = """# 7. Plan execution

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

"""
    return intro + "\n".join(mode_card(m) for m in GROUPS["Plan execution"])


def playbooks_overview() -> str:
    lines = [
        """# 8. Playbooks overview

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
`.specify/sdd-project.json`. New projects default to `D:\\Projects\\<slug>`; if unavailable, stop and ask for another path.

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
"""
    ]
    return "\n".join(lines)


def domain_docs() -> None:
    mapping = {
        "software": ("09-software-playbooks.md", "9. Software playbooks"),
        "business": ("10-business-playbooks.md", "10. Business playbooks"),
        "plan": ("11-plan-playbooks.md", "11. Plan playbooks"),
        "research": ("12-research-playbooks.md", "12. Research playbook"),
        "writing": ("13-writing-playbooks.md", "13. Writing playbooks"),
        "data": ("14-data-playbooks.md", "14. Data playbooks"),
        "security": ("15-security-playbooks.md", "15. Security playbooks"),
        "career": ("16-career-automation-playbooks.md", "16. Career and automation playbooks"),
    }
    for domain, (fname, title) in mapping.items():
        lines = [
            f"# {title}",
            "",
            "Every stage is gated. Complete its modes, then pass every mandatory gate item with evidence.",
            "",
        ]
        books = [p for p in CAT["playbooks"] if p["domain"] == domain]
        if domain == "career":
            books += [p for p in CAT["playbooks"] if p["domain"] == "automation"]
        for pb in books:
            lines += [
                f"## {pb['name']} (`{pb['id']}`)",
                "",
                f"**Why it exists:** {pb['purpose']}",
                "",
                f"**Outcomes:** {'; '.join(pb['outcomes'])}",
                "",
            ]
            if pb.get("parameters"):
                lines += ["**Inputs asked for:**", ""]
                lines += [f"- `{p['key']}` — {p['question']}" for p in pb["parameters"]]
                lines.append("")
            lines += [
                "**Flow:**",
                "",
                "```",
                " -> ".join(s["name"] for s in pb["stages"]),
                "```",
                "",
            ]
            for i, stage in enumerate(pb["stages"], 1):
                lines += [
                    f"### Stage {i}: {stage['name']}",
                    "",
                    f"**Goal:** complete {stage['name'].lower()} and prove it.",
                    "",
                    f"**Modes:** {', '.join('`' + m + '`' for m in stage['modes'])}",
                    "",
                    f"**Engine calls:** {'; '.join('`' + c + '`' for c in stage['engine'])}",
                    "",
                    f"**Artifacts:** {', '.join(stage['artifacts'])}",
                    "",
                    f"**Standards:** {', '.join(stage['standards'])}",
                    "",
                    "**Gate checklist:**",
                    "",
                ]
                for item in stage["gate"]["items"]:
                    lines.append(
                        f"- [ ] `{item['id']}` {item['criterion']} — evidence: "
                        f"{', '.join(item['evidence'])}"
                    )
                lines += [
                    "",
                    "**How to complete:** run the modes in order, produce the artifacts, then pass",
                    "each mandatory item with a link, path or command output. Do not skip ahead.",
                    "",
                ]
            lines += [f"**Next:** {', '.join(pb.get('next', [])) or 'end of chain'}", ""]
        write(fname, "\n".join(lines))


def rest() -> None:
    write(
        "17-worked-examples.md",
        """# 17. Worked examples

## 17.1 Route A, Phase 1, Day 1

```powershell
$sdd = python "$env:USERPROFILE\\.config\\kilo\\skills\\sdd-engine\\scripts\\sdd.py"
$plan = "$env:SDD_PLANS\\route-a-plan-2026"
$sdd plan $plan init --vault "$env:SDD_PLANS\\career"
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
""",
    )
    write(
        "18-security-model.md",
        """# 18. Security and trust model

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
""",
    )
    write(
        "19-troubleshooting-faq.md",
        """# 19. Troubleshooting and FAQ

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
""",
    )
    write(
        "20-migration-upgrade.md",
        """# 20. Migration and upgrade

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
""",
    )
    write(
        "21-engine-internals.md",
        """# 21. Engine internals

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
""",
    )
    mode_index = "\n".join(f"- `{m}` — {MODES[m]['title']}" for m in sorted(MODES))
    matrix = "\n".join(
        f"| {p['domain']} | `{p['id']}` | {len(p['stages'])} | "
        + "; ".join(s["name"] for s in p["stages"])
        + " |"
        for p in CAT["playbooks"]
    )
    write(
        "22-appendices.md",
        f"""# 22. Appendices

## A. Mode index

{mode_index}

## B. Playbook and stage matrix

| Domain | Playbook | Stages | Stage names |
|---|---|---|---|
{matrix}

## C. Cheat sheet

```powershell
$sdd = python "$env:USERPROFILE\\.config\\kilo\\skills\\sdd-engine\\scripts\\sdd.py"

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

$sdd plan "$env:SDD_PLANS\\route-a-plan-2026" init --vault "$env:SDD_PLANS\\career"
$sdd plan "$env:SDD_PLANS\\route-a-plan-2026" today
$sdd plan "$env:SDD_PLANS\\route-a-plan-2026" tick p01-w01-t1 --evidence "proof"
$sdd plan "$env:SDD_PLANS\\route-a-plan-2026" close --shipped "done"
$sdd plan "$env:SDD_PLANS\\route-a-plan-2026" week
$sdd plan "$env:SDD_PLANS\\route-a-plan-2026" gate 1

$sdd artifact list
$sdd doctor
```
""",
    )


def main() -> None:
    write("00-index.md", index())
    write("01-getting-started.md", getting_started())
    write("02-concepts.md", concepts())
    write("03-launcher.md", launcher())
    write("04-cli-reference.md", cli_reference())
    write("05-process-modes.md", process_modes())
    write("06-project-and-customization.md", project_modes())
    write("07-plan-execution.md", plan_execution())
    write("08-playbooks-overview.md", playbooks_overview())
    domain_docs()
    rest()

    combined = [
        "# SDD Engine Handbook",
        "",
        "Complete reference for the SDD Engine. Generated from the live repo.",
        "",
    ]
    for fname, _title in CHAPTERS:
        combined.append((DOCS / fname).read_text(encoding="utf-8"))
        combined.append("\n\n---\n\n")
    guide = REPO / "guide"
    guide.mkdir(exist_ok=True)
    (guide / "sdd-engine-handbook.md").write_text("\n".join(combined), encoding="utf-8")
    print(f"chapters={len(CHAPTERS)} words={len(' '.join(combined).split())}")


if __name__ == "__main__":
    main()
