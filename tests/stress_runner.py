import requests
import json
import time

BASE = "http://127.0.0.1:8000"
results = []

def log(step, res):
    try:
        body = res.json()
    except:
        body = res.text

    results.append({
        "step": step,
        "status": res.status_code,
        "body": body,
        "ts": time.time()
    })

# =========================
# FORK STRESS TEST
# =========================
for i in range(20):
    r = requests.post(f"{BASE}/graph/fork", json={
        "parent_sid": "genesis",
        "child_sid": f"node_{i}",
        "vector": [0.5, 0.5, 0.5]
    })
    log(f"fork_{i}", r)

# =========================
# MERGE STRESS TEST
# =========================
for i in range(10):
    r = requests.post(f"{BASE}/graph/merge", json={
        "sid_a": f"node_{i}",
        "sid_b": f"node_{i+1}",
        "target_sid": f"merge_{i}"
    })
    log(f"merge_{i}", r)

# =========================
# SAVE REPORT (SINGLE SOURCE OF TRUTH)
# =========================
out_path = "D:/Scent-ID/tests/p75_stress_report.json"

with open(out_path, "w", encoding="utf-8") as f:
    json.dump(results, f, indent=2, ensure_ascii=False)

print("P7.5 TEST DONE ->", out_path)
