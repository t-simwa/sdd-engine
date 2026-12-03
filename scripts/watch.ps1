param(
    [int]$DebounceSeconds = 30,
    [switch]$SyncOnStart
)
$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
$log = Join-Path $root ".sync.log"
Write-Host "watching $root (debounce ${DebounceSeconds}s); Ctrl+C to stop"

if ($SyncOnStart) { & "$PSScriptRoot/sync.ps1" }

$script:pending = $false
$script:lastChange = Get-Date

$watcher = New-Object System.IO.FileSystemWatcher
$watcher.Path = $root
$watcher.IncludeSubdirectories = $true
$watcher.EnableRaisingEvents = $true
$watcher.NotifyFilter = [System.IO.NotifyFilters]"FileName, LastWrite, DirectoryName"

$action = {
    $path = $Event.SourceEventArgs.FullPath
    if ($path -match "\\.git\\|__pycache__|\\.sdd\\|\\.specify\\|\\.playbooks\\|\\.pytest_cache\\|\\.ruff_cache\\|\\.sync.log$") { return }
    $script:pending = $true
    $script:lastChange = Get-Date
}

$handlers = @()
foreach ($evt in @("Changed", "Created", "Deleted", "Renamed")) {
    $handlers += Register-ObjectEvent $watcher $evt -Action $action
}

try {
    while ($true) {
        Start-Sleep -Seconds 5
        if ($script:pending) {
            $elapsed = ((Get-Date) - $script:lastChange).TotalSeconds
            if ($elapsed -ge $DebounceSeconds) {
                $script:pending = $false
                try { & "$PSScriptRoot/sync.ps1" }
                catch { Add-Content -Path $log -Value "$((Get-Date).ToString('o')) sync error: $_" }
            }
        }
    }
}
finally {
    $handlers | ForEach-Object { Unregister-Event -SubscriptionId $_.Id }
    $watcher.EnableRaisingEvents = $false
    $watcher.Dispose()
}
