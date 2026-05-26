import hashlib
import json
import time
import os

REGISTRY_PATH = r"D:\Scent-ID\registry\sid_registry.json"


# =========================
# SID GENERATION CORE
# =========================
def generate_sid(data: dict):
    """
    Generate deterministic SID from canonical input
    """

    canonical = json.dumps(data, sort_keys=True)
    raw = canonical.encode()

    sid_hash = hashlib.sha256(raw).hexdigest()
    sid = f"SID-{sid_hash[:16]}"

    record = {
        "sid": sid,
        "hash": sid_hash,
        "timestamp": time.time(),
        "input": data
    }

    return record


# =========================
# REGISTRY WRITE
# =========================
def write_registry(record: dict):
    os.makedirs(os.path.dirname(REGISTRY_PATH), exist_ok=True)

    try:
        with open(REGISTRY_PATH, "r", encoding="utf-8") as f:
            registry = json.load(f)
    except:
        registry = []

    registry.append(record)

    with open(REGISTRY_PATH, "w", encoding="utf-8") as f:
        json.dump(registry, f, indent=2, ensure_ascii=False)


# =========================
# VERIFY ENGINE
# =========================
def verify_sid(sid: str):
    try:
        with open(REGISTRY_PATH, "r", encoding="utf-8") as f:
            registry = json.load(f)
    except:
        return {"valid": False, "reason": "registry_missing"}

    for record in registry:
        if record["sid"] == sid:
            return {
                "valid": True,
                "record": record
            }

    return {"valid": False}