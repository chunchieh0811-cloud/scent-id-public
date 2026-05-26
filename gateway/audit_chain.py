import hashlib
import json

_chain = []

def append_audit(event):

    prev_hash = "GENESIS"

    if len(_chain) > 0:
        prev_hash = _chain[-1]["hash"]

    raw = json.dumps(event, sort_keys=True) + prev_hash

    current_hash = hashlib.sha256(raw.encode()).hexdigest()

    block = {
        "event": event,
        "prev_hash": prev_hash,
        "hash": current_hash
    }

    _chain.append(block)

    return current_hash

def get_chain():
    return _chain
