import requests

BASE = "http://127.0.0.1:8000"

print("====================================")
print(" P7.7 CORE FREEZE TEST")
print("====================================")

# =========================
# HEALTH
# =========================
try:
    r = requests.get(f"{BASE}/health", timeout=3)
    print("HEALTH:", r.json())
except Exception as e:
    print("HEALTH ERROR:", e)

# =========================
# GRAPH INSPECT (NEW API)
# =========================
try:
    r = requests.get(f"{BASE}/api/v1/graph/inspect", timeout=3)
    data = r.json()

    print("GRAPH TYPE:", type(data))
    print("NODES:", len(data))

except Exception as e:
    print("GRAPH ERROR:", e)

# =========================
# GRAPH VALIDATE (NEW API)
# =========================
try:
    r = requests.get(f"{BASE}/api/v1/graph/validate", timeout=3)
    print("VALIDATE:", r.json())

except Exception as e:
    print("VALIDATE ERROR:", e)

print("====================================")
print(" TEST COMPLETE")
print("====================================")
