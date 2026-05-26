import hashlib
import json

def sign(request):
    base = {
        "id": request.get("id"),
        "payload": request.get("payload"),
        "actor": request.get("actor")
    }

    raw = json.dumps(base, sort_keys=True)
    return hashlib.sha256(raw.encode()).hexdigest()

def verify_signature(request):
    if "signature" not in request:
        return "NO_SIGNATURE"

    expected = sign(request)
    if request["signature"] != expected:
        return "BAD_SIGNATURE"

    return "OK"
