import sys
import hashlib
import json

sys.path.append(r"D:\Scent-ID\gateway")

from verify import verify

payload = {"x": 1}

canonical = json.dumps(payload, sort_keys=True)
sig = hashlib.sha256(canonical.encode()).hexdigest()

test = {
    "id": "001",
    "payload": payload,
    "actor": {"locked": False},
    "nonce": "n-001",
    "signature": sig,
    "replay": False,
    "drift": False,
    "lock": False
}

print("VERIFY RESULT:", verify(test))
