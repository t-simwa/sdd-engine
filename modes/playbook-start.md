# Mode: Playbook Start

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
