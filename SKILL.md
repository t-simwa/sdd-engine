---
name: sdd-engine
description: >
  Spec-Driven Development engine for Kilo. Runs GitHub Spec Kit's complete feature set locally:
  constitution, specify, clarify, plan, checklist, tasks, analyze, implement, converge; bug
  assess/fix/test; idea assessment intake/research/define/shape/decide; plus project scaffolding,
  integrations, extensions, presets, project overrides, workflows, overlays, workflow steps,
  functions, bundles, catalogs, authentication, air-gapped/offline operation, hooks, artifact
  inventory, upgrade and uninstall. WHEN: /sdd-engine, sdd, spec-driven, speckit, specify,
  constitution, clarify, implementation plan, tasks, converge, bug assess, bug fix, bug test,
  idea assessment, extension, preset, workflow overlay, bundle, catalog, artifact inventory,
  scaffold a project, upgrade specs, uninstall specs, plan execution, daily tasks, weekly review,
  gate review, metrics, plan import, portfolio.
allowed-tools: Read, Glob, Grep, Edit, Write, Bash, question, WebFetch, WebSearch
---

# SDD Engine

A local, dependency-free implementation of GitHub Spec Kit, driven by one Python engine and a set of
mode documents. Everything the upstream `specify` CLI does is available as an engine subcommand; the
processes are executed by you (the agent) following a mode document, with the engine handling state,
composition, installation and validation.

## Fixed paths

- Engine: `$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py`
- Skill root: `$env:USERPROFILE\.config\kilo\skills\sdd-engine`
- Vendored upstream prompts (MIT, Spec Kit commit `f61648d`): `assets/commands/*.md`
- Vendored templates: `assets/templates/*.md`
- Mode documents: `modes/*.md`
- Bundled components: `assets/extensions/`, `assets/presets/`, `assets/workflows/`, `assets/bundles/`

Invoke the engine as:

```powershell
python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py" <command> [--root <project>] [--json]
```

`--root` and `--json` are accepted anywhere in the argument list (they are stripped before parsing).

## How a mode runs

1. Resolve the mode: `sdd.py mode <name>` returns `{ "mode", "path" }`. Read that file.
2. Follow the mode document. It tells you which vendored upstream prompt to read, which engine calls
   to make, what to write, and how to verify.
3. Never skip the engine calls: they create state, compose templates, and validate paths.
4. Report the result: what changed, which files were written, and the next sensible mode.

## Authority levels

- **READ-ONLY**: analyze, status, doctor, artifact, hooks list, template resolve. Do not write files.
- **WRITES ARTIFACTS**: constitution, specify, clarify, plan, checklist, tasks, implement, converge,
  bug, assess. Write only inside the project's `specs/`, `.specify/`, and source files the mode owns.
- **WRITES CONFIG**: init, extension, preset, workflow, overlay, step, function, bundle, catalog,
  auth, integration, upgrade, uninstall. Use exact engine commands; do not hand-edit registries.

## Non-negotiable rules

- Ask with the `question` tool whenever an input is missing or a real fork appears. Never invent a
  description, URL, bug report, idea, stack, or file path.
- Hooks are prompts. Query them with `sdd.py hooks event <event>`; surface every hook and wait for the
  user. Never auto-execute a hook, even when `optional: false`.
- Workflow shell steps require per-run approval: run with `--dry-run` first, show the commands, ask,
  then re-run with `--approve`. Never pass `--approve` without asking.
- No telemetry, no background services, no automatic updates.
- Keep writes inside the project root and this skill directory.
- Do not edit generated files in `.kilo/commands/` or vendored assets; change the source component or
  a project override instead.
- If the engine exits 3 (paused gate), 4 (pending agent step) or 5 (approval required), follow the
  launcher's sentinel handling rather than forcing progress.

## Output contract

- Engine successes print JSON. Read `status`, `run_id`, `step`, `mode`, `installed`, `problems`.
- Engine failures print `{"error": "..."}` and exit non-zero. Report the error; do not work around it.
- Always end with: files written, verification evidence, and the next mode to run.

## Playbooks

27 stage-gated end-to-end workflows (software, business, plan, research, writing, data, security,
career) live in `assets/playbooks/catalog.json` with a readable reference at
`references/playbooks.md`. Select via `/sdd-engine` → **Start a playbook**; the engine records each
stage and gate in `.specify/playbooks/` (or `.sdd/playbooks/`). Every stage gate needs evidence;
overrides require a reason. Each playbook also has a portable `pb-<id>` YAML workflow.

## Plan execution

For long-horizon plan folders (for example `career-research\route-a-plan-2026`), use the plan modes:
plan-init, plan-import, plan-status, today, close, week, month, gate, metrics, portfolio, research,
doc, vault. Read `references/plan-playbook.md` first; it defines the daily/weekly/monthly loop and
the evidence rules. State lives in `<plan>\.sdd\`; the source documents stay authoritative.

## References

- `references/engine-contract.md` — commands, state schema, exit codes, safety model.
- `references/plan-playbook.md` — practical daily/weekly/gate usage
- `references/mode-map.md` — every mode, its authority and what it reads/writes.
- `assets/LICENSE-NOTICE.md` — upstream attribution (MIT).
