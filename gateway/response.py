def make_response(rid,decision,reason=None,payload=None):
    return {
        'id':rid,
        'decision':decision,
        'reason':reason,
        'payload':payload
    }
