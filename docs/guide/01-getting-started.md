# 1. Getting started

## 1.1 What problem this solves

Agent work fails when it builds the wrong thing, drifts, or cannot prove what shipped. SDD Engine
fixes that with a simple loop: write what should exist, check it is clear, plan it, break it into
tasks, build, then prove it. The same engine runs long-horizon plans day by day and ships 27
stage-gated playbooks.

## 1.2 Install

Requires Python 3.11+; Windows PowerShell 5.1 works.

```powershell
cd "$env:USERPROFILE\Desktop\Vanity\Projects\sdd-engine"
python -m pip install -e ".[dev]"
./scripts/install-skill.ps1
```

The installer copies the repo to `$env:USERPROFILE\.config\kilo\skills\sdd-engine` and the launcher
to `$env:USERPROFILE\.kilo\command\sdd-engine.md`. Reload Kilo afterwards.

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd --version
```

## 1.3 First five minutes

```powershell
$sdd init . --here --integration kilocode --script ps
$sdd status
```

In Kilo type `/sdd-engine` → **Build with SDD** → **Write a feature spec**.

## 1.4 First day of a long plan

```powershell
$plan = "$env:SDD_PLANS\route-a-plan-2026"
$sdd plan $plan init --vault "$env:SDD_PLANS\career"
$sdd plan $plan today
$sdd plan $plan tick p01-w01-t1 --evidence "https://github.com/..."
$sdd plan $plan close --shipped "Toolchain installed"
```

## 1.5 When unsure

Run `/sdd-engine` and follow the menus. It asks one category question, one mode/playbook question,
then only the inputs it still needs.
