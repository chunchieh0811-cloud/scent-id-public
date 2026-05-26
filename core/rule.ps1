Write-Host "[RULE] LOCK ACTIVE"

function Test-SIDRule {
    param()

    if ( -eq "") {
        return False
    }

    if ( -notin @("LEDGER","ENGINE","COMMERCE")) {
        Write-Host "[RULE BLOCK] "
        return False
    }

    return True
}
