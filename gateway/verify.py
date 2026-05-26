import hashlib, json
from replay_registry import check_replay

def verify(request):

    required = ['id','payload','nonce','signature']

    for r in required:
        if r not in request:
            return 'INVALID'

    if not isinstance(request['payload'], dict):
        return 'INVALID'

    if not check_replay(request['nonce']):
        return 'INVALID'

    canonical = json.dumps(request['payload'], sort_keys=True)
    expected = hashlib.sha256(canonical.encode()).hexdigest()

    if request['signature'] != expected:
        return 'INVALID'

    return 'VALID'
