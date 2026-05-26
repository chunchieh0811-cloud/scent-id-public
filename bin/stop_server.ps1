Write-Host "[L1] Stopping Python Server..." -ForegroundColor Yellow
taskkill /F /IM python.exe 2>$null
Write-Host "[L1] Server stopped (if running)" -ForegroundColor Green
