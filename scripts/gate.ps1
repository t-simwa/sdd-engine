$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
Push-Location $root
try {
    & "$PSScriptRoot/dev.ps1"
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

    $patterns = @("github_pat_", "ghp_", "gho_", "AKIA", "BEGIN PRIVATE KEY", "xoxb-", "sk-live-", "sk-proj-")
    $suspect = @()
    foreach ($f in Get-ChildItem -Recurse -File | Where-Object {
        $_.FullName -notmatch "\\.git\\" -and
        $_.FullName -notmatch "__pycache__|\\.sdd\\|\\.specify\\|\\.playbooks\\|\\.venv\\|\\build\\|\\dist\\" -and
        $_.Extension -notin @(".pdf", ".zip", ".png", ".jpg", ".whl", ".pyc")
    }) {
        $text = Get-Content -LiteralPath $f.FullName -Raw -ErrorAction SilentlyContinue
        if ($null -eq $text) { continue }
        foreach ($p in $patterns) { if ($text.Contains($p)) { $suspect += "$($f.FullName) -> $p" } }
    }
    if ($suspect.Count -gt 0) { $suspect | ForEach-Object { Write-Error $_ }; exit 1 }

    Write-Host "gate passed: lint, tests, catalog, secret scan"
}
finally { Pop-Location }
