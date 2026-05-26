import math


def cosine_distance(v1, v2):

    dot = sum(a * b for a, b in zip(v1, v2))

    norm1 = math.sqrt(sum(a * a for a in v1))
    norm2 = math.sqrt(sum(b * b for b in v2))

    # =========================
    # PURE PHYSICS ONLY
    # =========================
    if norm1 == 0 or norm2 == 0:
        return None

    return 1 - (dot / (norm1 * norm2))


def compute_drift(input_vec, stored_vec):
    """
    L1 PURE PHYSICS LAYER
    NO DECISION
    NO GATE
    NO POLICY
    """

    return cosine_distance(input_vec, stored_vec)


# =========================
# LOCAL TEST
# =========================
if __name__ == "__main__":

    a = [1, 0, 0]
    b = [0.9, 0.1, 0]

    drift = compute_drift(a, b)

    print("=== DRIFT RESULT ===")
    print(drift)