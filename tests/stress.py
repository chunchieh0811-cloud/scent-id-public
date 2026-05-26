import requests

BASE = "http://127.0.0.1:8000"

print("=== P7.5 CLEAN STRESS TEST ===")

# Genesis
requests.post(f"{BASE}/graph/genesis", params={
    "sid": "root",
    "vector": [1.0, 1.0, 1.0]
})

# Fork test
for i in range(10):
    r = requests.post(f"{BASE}/graph/fork", json={
        "parent_sid": "root",
        "child_sid": f"n{i}",
        "vector": [0.5, 0.5, 0.5]
    })
    print(r.json())

# Merge test
for i in range(5):
    r = requests.post(f"{BASE}/graph/merge", json={
        "sid_a": f"n{i}",
        "sid_b": f"n{i+1}",
        "target_sid": f"m{i}"
    })
    print(r.json())

# Inspect
res = requests.get(f"{BASE}/graph/inspect").json()

print("\n=== FINAL NODE COUNT ===")
print(len(res))

print("\n=== SAMPLE NODE ===")
print(list(res.keys())[:5])
