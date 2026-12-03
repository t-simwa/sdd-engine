# 2. Concepts and glossary

| Term | Plain meaning |
|---|---|
| SDD | Spec-Driven Development: decide what and why before how. |
| Mode | A focused operation such as `specify`, `gate` or `extension`. 62 exist. |
| Playbook | An end-to-end, stage-gated workflow built from modes. 27 exist. |
| Stage | One step in a playbook. 187 exist. |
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
