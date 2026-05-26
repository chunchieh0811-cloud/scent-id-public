$base = "D:\Scent-ID"
$gw = "$base\gateway"

New-Item -ItemType Directory -Force $gw | Out-Null

# =========================
# CONTRACT
# =========================
Set-Content "$gw\gateway_contract.md" @'
SID L2 DETERMINISTIC GATEWAY CONTRACT

FLOW:
VERIFY ¡÷ AUTHORIZE ¡÷ SAFEGUARD ¡÷ REDUCER ¡÷ L1

RULE:
- No bypass
- Only reducer decides
- Fully deterministic
