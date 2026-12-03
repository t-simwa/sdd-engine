# Scripts

| Script | Purpose |
| --- | --- |
| `dev.ps1` | Ruff, pytest, catalog/mode validation |
| `gate.ps1` | Full pre-commit gate: dev + secret scan |
| `sync.ps1` | One-shot guarded sync (`-NoPush` to commit only) |
| `watch.ps1` | 30 s debounce watcher; runs gate then commit/push |
| `install-skill.ps1` | Copy the repo into the Kilo skill folder and install the launcher |
| `sdd.py` | Stable engine shim |

## Run the watcher at login (optional)

Register a scheduled task yourself after reviewing it:

```powershell
$action = New-ScheduledTaskAction -Execute "powershell.exe" -Argument "-NoProfile -WindowStyle Hidden -File `"$env:USERPROFILE\Desktop\Vanity\Projects\sdd-engine\scripts\watch.ps1`""
$trigger = New-ScheduledTaskTrigger -AtLogOn
Register-ScheduledTask -TaskName "sdd-engine-sync" -Action $action -Trigger $trigger
```

Remove with `Unregister-ScheduledTask -TaskName "sdd-engine-sync"`.
The watcher is not a security boundary; CI is.
