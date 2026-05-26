import json

_seen = set()

def replay_check(input_hash):

    if input_hash in _seen:
        return "501_REPLAY_FAIL"

    _seen.add(input_hash)
    return "OK"