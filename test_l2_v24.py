import sys
sys.path.append(r"D:\Scent-ID\gateway")

from gateway_v24 import handle_request

test = {
    "id": "001",
    "payload": {"x": 1},
    "actor": {"locked": False},
    "replay": False,
    "drift": False,
    "lock": False
}

print(handle_request(test))
