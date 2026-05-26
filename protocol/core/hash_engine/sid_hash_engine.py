import hashlib

def sid_hash(data):
    """
    PURE L1 FUNCTION
    SID canonical hashing only
    """

    raw = str(data).encode()
    return hashlib.sha256(raw).hexdigest()


if __name__ == "__main__":
    sample = {"test": "SID"}
    print(sid_hash(sample))