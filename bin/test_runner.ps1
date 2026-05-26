cd D:\Scent-ID
Write-Host "============================"
Write-Host " L1 CORE TEST RUNNER"
Write-Host "============================"

curl http://127.0.0.1:8000/health
curl http://127.0.0.1:8000/api/v1/graph/inspect
curl http://127.0.0.1:8000/api/v1/graph/validate

python tests\test_crash_recovery.py

Write-Host "============================"
Write-Host " TEST COMPLETE"
Write-Host "============================"
