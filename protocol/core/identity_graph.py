import time
import uuid

# -----------------------------
# FORK OPERATION
# -----------------------------
def fork_identity(graph: dict, sid: str, vector: list, reason: str):
    fork_id = str(uuid.uuid4())

    graph["nodes"][fork_id] = {
        "sid": sid,
        "vector": vector,
        "type": "fork",
        "created_at": int(time.time()),
        "reason": reason,
        "status": "active"
    }

    graph["edges"].append({
        "from": sid,
        "to": fork_id,
        "type": "fork"
    })

    return fork_id


# -----------------------------
# DISTANCE (simple cosine)
# -----------------------------
def cosine_similarity(a, b):
    dot = sum(x*y for x, y in zip(a, b))
    norm_a = sum(x*x for x in a) ** 0.5
    norm_b = sum(x*x for x in b) ** 0.5
    return dot / (norm_a * norm_b + 1e-9)


# -----------------------------
# MERGE OPERATION
# -----------------------------
def merge_identities(nodes: list):
    merged = []
    weights = []

    for n in nodes:
        merged.append(n["vector"])
        weights.append(1.0)

    dim = len(merged[0])
    result = []

    for i in range(dim):
        result.append(sum(v[i] for v in merged) / len(merged))

    return result


# -----------------------------
# CONFLICT RESOLUTION
# -----------------------------
def resolve_conflict(node_a, node_b):
    sim = cosine_similarity(node_a["vector"], node_b["vector"])

    if sim > 0.98:
        return "auto_merge"
    elif sim > 0.90:
        return "human_review"
    else:
        return "keep_separate"


# -----------------------------
# RECONCILIATION ENGINE
# -----------------------------
def reconcile(graph: dict, sid: str):
    candidates = [
        n for n in graph["nodes"].values()
        if n["sid"] == sid and n["status"] == "active"
    ]

    if not candidates:
        return None

    # sort by recency
    candidates.sort(key=lambda x: x["created_at"], reverse=True)

    canonical = candidates[0]

    for c in candidates[1:]:
        decision = resolve_conflict(canonical, c)

        if decision == "auto_merge":
            canonical["vector"] = merge_identities([canonical, c])
            c["status"] = "merged"
        elif decision == "human_review":
            canonical["status"] = "conflict_pending"

    return canonical
