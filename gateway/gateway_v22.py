from verify import verify
from authorize import authorize
from safeguard import safeguard
from reducer import reducer
from nonce import check_nonce
from signature import verify_signature

def handle_request(request):

    # 1. VERIFY STRUCTURE
    v = verify(request)
    if v != "VALID":
        return {"code": "401_VERIFY_FAIL"}

    # 2. NONCE CHECK (ANTI REPLAY)
    n = check_nonce(request)
    if n != "OK":
        return {"code": "409_NONCE_FAIL", "reason": n}

    # 3. SIGNATURE CHECK
    sgn = verify_signature(request)
    if sgn != "OK":
        return {"code": "403_SIGNATURE_FAIL"}

    # 4. AUTHORIZE
    a = authorize(request)
    if a != "ALLOW":
        return {"code": "403_AUTH_DENY"}

    # 5. SAFEGUARD
    s = safeguard(request)
    if s != "PASS":
        return {"code": "BLOCK_" + s}

    # 6. REDUCE (DECISION)
    result = reducer(v, a, s, request)

    return {
        "decision": result["decision"],
        "status": "L2.2_OK"
    }
