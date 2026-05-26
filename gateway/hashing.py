import hashlib, json

def make_hash(request):
    return hashlib.sha256(json.dumps(request, sort_keys=True).encode()).hexdigest()
