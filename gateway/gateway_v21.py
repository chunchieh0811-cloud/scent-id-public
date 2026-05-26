from verify import verify
from authorize import authorize
from safeguard import safeguard
from reducer import reducer
from hashing import make_hash
from audit import log

def handle_request(request):

    req_id = make_hash(request)
    log({"event": "REQUEST_START", "id": req_id})

    v = verify(request)
    if v != "VALID":
        log({"id": req_id, "result": "FAIL_VERIFY"})
        return {"id": req_id, "decision": "REJECT", "reason": "VERIFY_FAIL"}

    a = authorize(request)
    if a != "ALLOW":
        log({"id": req_id, "result": "FAIL_AUTH"})
        return {"id": req_id, "decision": "REJECT", "reason": "AUTH_FAIL"}

    s = safeguard(request)
    if s != "PASS":
        log({"id": req_id, "result": s})
        return {"id": req_id, "decision": "REJECT", "reason": s}

    result = reducer(v, a, s, request)

    log({"id": req_id, "result": "FORWARD_TO_L1"})

    return {
        "id": req_id,
        "decision": result["decision"],
        "request": request
    }
