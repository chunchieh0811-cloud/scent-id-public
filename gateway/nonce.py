import time

_seen = set()

def check_nonce(request):
    nonce = request.get("nonce")

    if nonce is None:
        return "NO_NONCE"

    if nonce in _seen:
        return "REPLAY_DETECTED"

    _seen.add(nonce)
    return "OK"
