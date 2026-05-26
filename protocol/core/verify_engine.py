import math

# =========================
# VECTOR MODEL
# =========================
def cosine_distance(v1, v2):
    dot = sum(a*b for a,b in zip(v1,v2))
    norm1 = math.sqrt(sum(a*a for a in v1))
    norm2 = math.sqrt(sum(b*b for b in v2))

    if norm1 == 0 or norm2 == 0:
        return 1.0

    return 1 - (dot / (norm1 * norm2))


# =========================
# NORMALIZED DRIFT
# =========================
def normalize_drift(drift, history_size=1):
    """
    012.3 CORE IDEA:
    drift must decay over time instead of accumulate infinitely
    """
    if history_size <= 0:
        return drift

    return drift / math.sqrt(history_size)


# =========================
# VERIFY ENGINE
# =========================
def verify_sid(sid: str, input_data: dict, stored_vec=None):

    if stored_vec is None:
        stored_vec = input_data.get("vector", [])

    drift = cosine_distance(input_data.get("vector", []), stored_vec)

    return {
        "valid": drift < 0.15,
        "sid": sid,
        "raw_drift": drift,
        "normalized_drift": normalize_drift(drift, len(stored_vec)),
        "stored_vec": stored_vec,
        "state_ok": True
    }


# =========================
# STATE INVARIANT CHECK
# =========================
def validate_state(record: dict):

    if "vector" not in record:
        return False

    if "history" in record:
        if len(record["history"]) > 100:
            return False  # prevents unbounded growth

    if "vector" in record and len(record["vector"]) > 1024:
        return False  # safety cap

    if record.get("cumulative_drift", 0) < 0:
        return False

    return True


# =========================
# STATE COMPRESSION RULE
# =========================
def compress_history(history: list, max_size=10):
    """
    Keep only last N states
    """
    if len(history) <= max_size:
        return history

    return history[-max_size:]
