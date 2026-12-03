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
