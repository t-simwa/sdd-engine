# 4. Engine CLI reference

`--root <project>` and `--json` are accepted anywhere. Success prints JSON.

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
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
