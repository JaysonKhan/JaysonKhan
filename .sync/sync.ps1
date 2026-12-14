# Two-way sync for Windows: commit local changes, pull (rebase), push.
# Safe to run on a timer: on a conflict it stops and leaves everything as it was.
Set-Location (Split-Path $PSScriptRoot -Parent)

$log = Join-Path $env:LOCALAPPDATA 'jaysonkhan-sync.log'
function Log($m) { "$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') $m" | Add-Content -Path $log -Encoding utf8 }

foreach ($p in 'rebase-merge', 'rebase-apply', 'MERGE_HEAD') {
    if (Test-Path (git rev-parse --git-path $p)) { Log "Conflict hal qilinmagan, sinxron to'xtatildi"; exit 1 }
}

git add -A
git diff --cached --quiet
if ($LASTEXITCODE -ne 0) {
    git commit -q -m "sync (windows): $(Get-Date -Format 'yyyy-MM-dd HH:mm')"
    if ($LASTEXITCODE -ne 0) { Log 'Commit xatosi'; exit 1 }
    Log 'commit qilindi'
}

$out = git pull --rebase -q 2>&1 | Out-String
if ($LASTEXITCODE -ne 0) {
    git rebase --abort 2>$null
    Log "Pull bo'lmadi (conflict yoki tarmoq). Qo'lda tekshiring: $out"
    exit 1
}

if (git log '@{u}..' --oneline 2>$null) {
    $out = git push -q 2>&1 | Out-String
    if ($LASTEXITCODE -ne 0) { Log "Push bo'lmadi: $out"; exit 1 }
    Log 'push qilindi'
}
