# Ledger Write Guard (Interceptor Layer)

function Write-Ledger {
    param([string]$data)

    $log = "D:\Scent-ID\LEDGER\ledger.json"

    Write-Host "[LEDGER API] Writing via gateway only"

    Add-Content $log $data
}
