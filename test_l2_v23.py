import sys
sys.path.append(r"D:\Scent-ID\gateway")

from gateway_v23 import handle_request
from signature import sign

request = {
    "id": "001",
    "payload": {"x": 1},
    "actor": {"locked": False},
    "nonce": "NONCE_001",
    "replay": False,
    "drift": False,
    "lock": False
}

request["signature"] = sign(request)

result = handle_request(request)

print("RESULT:", result)
