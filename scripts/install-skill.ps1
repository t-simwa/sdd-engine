$ErrorActionPreference = "Stop"
$repo = Split-Path -Parent $PSScriptRoot
$skill = Join-Path $env:USERPROFILE ".config\kilo\skills\sdd-engine"
$commandDir = Join-Path $env:USERPROFILE ".config\kilo\command"
$legacyCommandDir = Join-Path $env:USERPROFILE ".kilo\command"

New-Item -ItemType Directory -Path $skill -Force | Out-Null
New-Item -ItemType Directory -Path $commandDir -Force | Out-Null
New-Item -ItemType Directory -Path $legacyCommandDir -Force | Out-Null

$excludeDirs = @(".git", "tests", "plans", ".github", ".venv", "build", "dist", "__pycache__", ".pytest_cache", ".ruff_cache")
$excludeFiles = @(".sync.log", ".coverage", "coverage.xml")
& robocopy $repo $skill /MIR /XD @excludeDirs /XF @excludeFiles /NFL /NDL /NJH /NJS /NP | Out-Null
if ($LASTEXITCODE -ge 8) { Write-Error "robocopy failed with $LASTEXITCODE"; exit 1 }

Copy-Item -LiteralPath (Join-Path $repo ".kilo\command\sdd-engine.md") -Destination (Join-Path $commandDir "sdd-engine.md") -Force
Copy-Item -LiteralPath (Join-Path $repo ".kilo\command\sdd-engine.md") -Destination (Join-Path $legacyCommandDir "sdd-engine.md") -Force
python (Join-Path $skill "scripts\sdd.py") --version
if ($LASTEXITCODE -ne 0) { Write-Error "installed skill failed to run"; exit 1 }
Write-Host "installed skill to $skill"
Write-Host "installed launcher to $commandDir\sdd-engine.md"
Write-Host "reload Kilo to pick up the command"
