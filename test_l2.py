import sys
sys.path.append("D:\\Scent-ID\\gateway")

from gateway_runtime import handle_request

test = {
    "id": "001",
    "payload": {"x": 1},
    "actor": {"locked": False},
    "replay": False,
    "drift": False,
    "lock": False
}

print("RESULT:", handle_request(test))
