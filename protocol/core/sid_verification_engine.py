import hashlib
import json
import os

REGISTRY_PATH = r"D:\Scent-ID\registry\sid_registry.json"


# =========================
# LOAD REGISTRY
# =========================
def load_registry():
    try:
        with open(REGISTRY_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return []


# =========================
# GENERATE CANONICAL HASH
# =========================
def canonical_hash(data: dict):
    canonical = json.dumps(data, sort_keys=True)
    return hashlib.sha256(canonical.encode()).hexdigest()


# =========================
# VERIFY SID (REAL VERSION)
# =========================
def verify_sid(sid: str, input_data: dict = None):

    registry = load_registry()

    for record in registry:

        if record["sid"] == sid:

            # CASE 1: only lookup
            if input_data is None:
                return {
                    "valid": True,
                    "integrity": 1.0,
                    "record": record
                }

            # CASE 2: full verification
            recomputed = canonical_hash(input_data)

            match = (recomputed == record["hash"])

            integrity = 1.0 if match else 0.0

            return {
                "valid": match,
                "integrity": integrity,
                "stored_hash": record["hash"],
                "recomputed_hash": recomputed,
                "record": record
            }

    return {
        "valid": False,
        "integrity": 0.0,
        "reason": "SID_NOT_FOUND"
    }


# =========================
# RESOLVE SID
# =========================
def resolve_sid(sid: str):

    registry = load_registry()

    for record in registry:
        if record["sid"] == sid:
            return {
                "found": True,
                "record": record
            }

    return {
        "found": False
    }
