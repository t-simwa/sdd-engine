# 19. Troubleshooting and FAQ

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
