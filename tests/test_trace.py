import requests

BASE = "http://127.0.0.1:8000"

print("== P7.7 TRACE TEST ==")

try:
    r = requests.get(f"{BASE}/api/v1/trace/replay")
    print(r.json())
except Exception as e:
    print("ERROR:", e)
