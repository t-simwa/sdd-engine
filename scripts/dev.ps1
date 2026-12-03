$ErrorActionPreference = "Stop"
Push-Location (Split-Path -Parent $PSScriptRoot)
try {
    python -m ruff check .
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
    python -m ruff format --check .
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
    python -m pytest
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
    $books = python scripts/sdd.py playbook list | ConvertFrom-Json
    if ($books.Count -ne 27) { Write-Error "expected 27 playbooks, got $($books.Count)"; exit 1 }
    $stageCount = 0
    foreach ($b in $books) {
        $full = python scripts/sdd.py playbook show $b.id | ConvertFrom-Json
        foreach ($s in $full.stages) { foreach ($m in $s.modes) { python scripts/sdd.py mode $m | Out-Null; if ($LASTEXITCODE -ne 0) { Write-Error "mode missing: $m"; exit 1 } ; $stageCount++ } }
    }
    Write-Host "dev gate passed: $($books.Count) playbooks, $stageCount mode references"
}
finally { Pop-Location }
