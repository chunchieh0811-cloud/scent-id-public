from verify import verify
from authorize import authorize
from safeguard import safeguard
from reducer import reducer

from replay_registry import check_replay
import hashlib, json

def make_hash(request):
    return hashlib.sha256(json.dumps(request, sort_keys=True).encode()).hexdigest()

def handle_request(request):

    # HARD GATE ENTRY (NO IMPORT BYPASS)
    if request is None:
        return {'decision':'REJECT'}

    req_id = make_hash(request)

    v = verify(request)
    if v != 'VALID':
        return {'id':req_id,'decision':'REJECT','reason':'VERIFY_FAIL'}

    a = authorize(request)
    if a != 'ALLOW':
        return {'id':req_id,'decision':'REJECT','reason':'AUTH_FAIL'}

    s = safeguard(request)
    if s != 'PASS':
        return {'id':req_id,'decision':'REJECT','reason':s}

    result = reducer(v,a,s,request)

    return {
        'id':req_id,
        'decision':result['decision'],
        'payload':request
    }
