import time
import uuid
from typing import Dict, List, Any

# =========================================================
# GRAPH KERNEL (SOURCE OF TRUTH)
# =========================================================

GRAPH = {
    "nodes": {},
    "edges": [],
    "events": []
}

# ----------------------------
# NODE
# ----------------------------
class Node:
    def __init__(self, sid: str, vector: list):
        self.sid = sid
        self.vector = vector
        self.parents = []
        self.children = []
        self.meta = {
            "version": 1,
            "locked": False,
            "created_at": int(time.time())
        }

# ----------------------------
# EVENTS (FIRST-CLASS CITIZENS)
# ----------------------------
def emit_event(event_type: str, payload: dict):
    GRAPH["events"].append({
        "id": str(uuid.uuid4()),
        "type": event_type,
        "payload": payload,
        "timestamp": int(time.time())
    })

# ----------------------------
# FROK (EVENT-DRIVEN)
# ----------------------------
def fork_node(parent: Node, child_sid: str, vector=None):
    v = vector if vector else parent.vector
    child = Node(child_sid, v)

    child.parents.append(parent.sid)
    parent.children.append(child_sid)

    GRAPH["nodes"][child_sid] = child

    emit_event("FORK", {
        "parent": parent.sid,
        "child": child_sid
    })

    return child

# ----------------------------
# MERGE (GRAPH OPERATION)
# ----------------------------
def merge_nodes(a: Node, b: Node, target_sid: str):
    merged_vector = [
        (x + y) / 2 for x, y in zip(a.vector, b.vector)
    ]

    node = Node(target_sid, merged_vector)
    node.parents = [a.sid, b.sid]

    GRAPH["nodes"][target_sid] = node

    emit_event("MERGE", {
        "a": a.sid,
        "b": b.sid,
        "target": target_sid
    })

    return node

# ----------------------------
# CONFLICT ENGINE (REAL LOGIC)
# ----------------------------
def conflict_score(a: Node, b: Node):
    # cosine-lite similarity approximation
    dot = sum(x*y for x, y in zip(a.vector, b.vector))
    mag_a = sum(x*x for x in a.vector) ** 0.5
    mag_b = sum(y*y for y in b.vector) ** 0.5

    sim = dot / (mag_a * mag_b + 1e-9)
    return 1 - sim  # conflict = distance

# ----------------------------
# RECONCILIATION ENGINE
# ----------------------------
def reconcile(a: Node, b: Node, threshold=0.15):
    score = conflict_score(a, b)

    if score < threshold:
        return merge_nodes(a, b, f"merge_{a.sid}_{b.sid}")

    emit_event("CONFLICT", {
        "a": a.sid,
        "b": b.sid,
        "score": score,
        "action": "KEEP_SEPARATE"
    })

    return None

# ----------------------------
# GRAPH INSPECTOR
# ----------------------------
def inspect_graph():
    return {
        "nodes": list(GRAPH["nodes"].keys()),
        "edges": len(GRAPH["edges"]),
        "events": len(GRAPH["events"])
    }
