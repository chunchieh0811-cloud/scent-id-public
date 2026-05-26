from verify import verify
from authorize import authorize
from safeguard import safeguard
from reducer import reducer


def handle_request(request):

    v = verify(request)
    if v != "VALID":
        return {"code": "401_VERIFY_FAIL"}

    a = authorize(request)
    if a != "ALLOW":
        return {"code": "403_AUTH_DENY"}

    s = safeguard(request)
    if s != "PASS":
        return {"code": s}

    return reducer(v, a, s, request)
