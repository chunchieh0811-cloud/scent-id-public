import sys, json, hashlib
sys.path.append(r"D:\Scent-ID\gateway")

from verify import verify

payload = {"x": 999}

wrong_sig = "deadbeef"

test = {
    "id": "002",
    "payload": payload,
    "nonce": "N-002",
    "signature": wrong_sig
}

print("RESULT:", verify(test))
