Write-Host "===================================="
Write-Host " P7.6 AUTO PIPELINE START"
Write-Host "===================================="

cd D:\Scent-ID

$BASE = "http://127.0.0.1:8000"

function Wait-Health {
    $timeout = 30
    $start = Get-Date

    while (((Get-Date) - $start).TotalSeconds -lt $timeout) {
        try {
            $res = Invoke-RestMethod "$BASE/health" -TimeoutSec 2
            if ($res.status) {
                Write-Host "SERVER READY: $($res.status)"
                return $true
            }
        } catch {}
        Start-Sleep -Seconds 1
    }

    Write-Host "SERVER FAILED"
    return $false
}

Write-Host "STARTING SERVER..."

$server = Start-Process python -ArgumentList @(
    "-m","uvicorn",
    "main:app",
    "--host","127.0.0.1",
    "--port","8000",
    "--workers","1",
    "--log-level","warning"
) -PassThru -WindowStyle Hidden

if (-not (Wait-Health)) {
    Stop-Process -Id $server.Id -Force
    exit 1
}

Write-Host "RUNNING TEST..."
python tests\test_crash_recovery.py

Write-Host "STOPPING SERVER..."
Stop-Process -Id $server.Id -Force

Start-Sleep -Seconds 1

Write-Host "===================================="
Write-Host " P7.6 COMPLETE"
Write-Host "===================================="