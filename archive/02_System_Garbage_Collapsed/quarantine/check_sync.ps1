$target = "D:\Scent-ID"
$expected = @("archive", "automation", "brand", "business", "core", "governance", "legacy", "legal", "pitch", "protocol", "registry", "runtime", "sdk", "SNAPSHOT")

Write-Host "--- Scent-ID 物理狀態檢查 ---" -ForegroundColor Cyan
$currentFolders = Get-ChildItem $target -Directory | Select-Object -ExpandProperty Name

foreach ($folder in $expected) {
    if ($currentFolders -contains $folder) {
        Write-Host "[OK] $folder" -ForegroundColor Green
    } else {
        Write-Host "[MISSING] $folder" -ForegroundColor Red
    }
}

Write-Host "`n--- 變更日誌末尾 ---" -ForegroundColor Cyan
Get-Content (Join-Path $target "migration_log.txt") -Tail 5