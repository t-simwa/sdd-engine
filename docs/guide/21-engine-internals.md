# 21. Engine internals

| Module | Responsibility |
|---|---|
| `src/sdd_engine/cli.py` | commands, state, composition, workflows, playbooks, plan, PDF |
| `src/sdd_engine/paths.py` | resolves skill root |
| `scripts/sdd.py` | stable shim |
| `assets/playbooks/catalog.json` | 27 playbooks, 187 stages |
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
