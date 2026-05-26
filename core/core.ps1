function Invoke-Scent {
    param(
        [string]$module,
        [string]$action,
        [object]$payload
    )

    if (Test-Path "D:\Scent-ID\CORE\LOCK.json") {
        $lock = Get-Content "D:\Scent-ID\CORE\LOCK.json" | ConvertFrom-Json
        if ($lock.status -ne "IMMUTABLE_CORE_ACTIVE") {
            Write-Host "[BLOCK] SYSTEM NOT LOCKED"
            return
        }
    }

    Write-Host "[ROUTER LOCKED] $module -> $action"

    $text = if ($null -ne $payload) { [string]$payload } else { "EMPTY" }

    if ($module -eq "LEDGER") {
        Write-Host "[LEDGER] LOCKED WRITE"

        . "D:\Scent-ID\CORE\ledger.ps1"

        Write-ScentLedger -type $action -source "ROUTER_LOCK" -value $text
        return
    }

    if ($module -eq "ENGINE") { Write-Host "[ENGINE] OK"; return }
    if ($module -eq "COMMERCE") { Write-Host "[COMMERCE] OK"; return }

    Write-Host "[BLOCK] UNKNOWN MODULE"
}

function Write-ScentLedger {
    param(
        [string]$type,
        [string]$source,
        [string]$value
    )

    $path = "D:\Scent-ID\ledger.json"

    if (-not (Test-Path $path)) {
        New-Item -ItemType File -Path $path -Force | Out-Null
    }

    $entry = @{
        time = (Get-Date).ToString("s")
        type = $type
        source = $source
        value = $value
    } | ConvertTo-Json -Compress

    Add-Content -Path $path -Value $entry
    Write-Host "[LEDGER] WRITTEN (LOCKED MODE)"
}
