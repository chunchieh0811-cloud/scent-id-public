cd D:\Scent-ID
Write-Host "[L1] Starting Core Server..." -ForegroundColor Green
python -m uvicorn main:app --host 127.0.0.1 --port 8000
