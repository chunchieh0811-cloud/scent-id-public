import sys, json, hashlib
sys.path.append(r"D:\Scent-ID\gateway")

from gateway_v24 import handle_request

payload = {"x": 1}
sig = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()

test = {
    "id": "003",
    "payload": payload,
    "actor": {"locked": False},
    "nonce": "N-003",
    "signature": sig,
    "replay": False,
    "drift": False,
    "lock": False
}

print(handle_request(test))
