param(
    [switch]$NoPush,
    [string]$Message
)
$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
Push-Location $root
$log = Join-Path $root ".sync.log"
try {
    & "$PSScriptRoot/gate.ps1"
    if ($LASTEXITCODE -ne 0) {
        Add-Content -Path $log -Value "$((Get-Date).ToString('o')) gate failed; not committing"
        exit 1
    }
    git add -A
    $changes = git status --porcelain
    if (-not $changes) { Write-Host "nothing to sync"; exit 0 }
    $msg = $Message
    if (-not $msg) { $msg = "chore(sync): " + (Get-Date).ToUniversalTime().ToString("yyyy-MM-ddTHH:mm:ssZ") }
    git commit -m $msg
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
    if (-not $NoPush) {
        git pull --rebase origin main
        if ($LASTEXITCODE -ne 0) {
            Add-Content -Path $log -Value "$((Get-Date).ToString('o')) rebase conflict; committed locally, not pushed"
            exit 1
        }
        git push origin main
        if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
    }
    Add-Content -Path $log -Value "$((Get-Date).ToString('o')) synced: $msg"
    Write-Host "synced: $msg"
}
finally { Pop-Location }
