import hashlib
import json

def canonical_hash(data: dict):
    canonical = json.dumps(data, sort_keys=True)
    return hashlib.sha256(canonical.encode()).hexdigest()
