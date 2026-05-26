from protocol.core.hash_engine import canonical_hash

def generate_sid(data: str) -> str:
    return canonical_hash(data)[:18].upper()
