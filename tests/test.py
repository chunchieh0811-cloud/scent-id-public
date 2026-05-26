import requests

BASE="http://127.0.0.1:8000"

print("== STABLE CORE TEST ==")

requests.post(f"{BASE}/graph/genesis", params={
    "sid":"root",
    "vector":[1,1,1]
})

for i in range(20):
    requests.post(f"{BASE}/graph/fork", json={
        "parent_sid":"root",
        "child_sid":f"n{i}",
        "vector":[0.5,0.5,0.5]
    })

for i in range(10):
    requests.post(f"{BASE}/graph/merge", json={
        "sid_a":f"n{i}",
        "sid_b":f"n{i+1}",
        "target_sid":f"m{i}"
    })

print(requests.get(f"{BASE}/graph/validate").json())
print(len(requests.get(f"{BASE}/graph/inspect").json()))
