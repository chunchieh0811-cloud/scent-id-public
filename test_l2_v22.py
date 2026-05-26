import sys, time
sys.path.append(r"D:\Scent-ID\gateway")

from gateway_v22 import handle_request
from signature import sign

base_request = {
    "id": "001",
    "payload": {"x": 1},
    "actor": {"locked": False},
    "nonce": "abc123",
    "replay": False,
    "drift": False,
    "lock": False
}

# auto sign
base_request["signature"] = sign(base_request)

print("RESULT:", handle_request(base_request))
