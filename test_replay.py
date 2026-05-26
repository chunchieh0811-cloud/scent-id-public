import sys
sys.path.append(r"D:\Scent-ID\gateway")

from verify import verify

payload = {"x": 1}

test1 = {
    "id": "001",
    "payload": payload,
    "nonce": "N-REPLAY",
    "signature": "fake"
}

test2 = test1.copy()

print("FIRST:", verify(test1))
print("REPLAY:", verify(test2))
