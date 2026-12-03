# 20. Migration and upgrade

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
