# 17. Worked examples

## 17.1 Route A, Phase 1, Day 1

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$plan = "$env:SDD_PLANS\route-a-plan-2026"
$sdd plan $plan init --vault "$env:SDD_PLANS\career"
$sdd plan $plan today
$sdd plan $plan tick p01-w01-t1 --evidence "git --version; node -v; python --version"
$sdd plan $plan close --shipped "Toolchain installed and signed in"
```

`today` returns Day 2 automatically. At Day 91 run `gate 1`; it will hold without evidence.

## 17.2 Production feature

```powershell
$sdd playbook start production-feature --path . --param feature="Add CSV import" --param risk="data loss"
$sdd playbook show production-feature
```

Run each stage's modes, produce artifacts, then pass the gate with one `--item` per criterion.

## 17.3 Idea to launch

```powershell
$sdd playbook start venture-validation --path . --param idea="..." --param budget="..."
$sdd playbook next venture-validation
$sdd playbook start product-zero-to-one --path .
$sdd playbook start launch-gtm --path .
```
