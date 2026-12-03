# Mode: Playbook Compose

**Authority:** CFG — writes a custom playbook definition under `.playbooks/defs/`.

## Purpose

Compose a custom stage-gated playbook from the catalog's stage library.

## Steps

1. Run `playbook stages` and group the stages by domain.
2. Ask which stages to include, in order (at least two; recommend setup first and closeout last).
3. Ask for a name.
4. Run `playbook compose --name "<name>" --stages a,b,c --path .`.
5. Start it with `playbook start custom-<slug> --path .` and follow its stages/gates.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd playbook stages
$sdd playbook compose --name "My Delivery Flow" --stages setup,specify,build,closeout --path .
$sdd playbook start custom-my-delivery-flow --path .
```

## Outputs

- `.playbooks/defs/custom-<slug>.json` and a normal playbook state

## Verify

- `playbook list` includes the custom playbook; `playbook start` succeeds; gates behave the same.
