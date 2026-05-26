import time

# simple in-memory graph (P7.3 lightweight layer)
GRAPH = {
    "nodes": {},
    "edges": []
}

class Node:
    def __init__(self, sid, vector):
        self.sid = sid
        self.vector = vector
        self.parents = []
        self.children = []

# -------------------------
# FORK
# -------------------------
def fork(parent: Node, child_sid: str, vector=None):
    child_vector = vector if vector else parent.vector

    child = Node(child_sid, child_vector)
    child.parents.append(parent.sid)
    parent.children.append(child_sid)

    GRAPH["nodes"][child_sid] = child
    GRAPH["edges"].append((parent.sid, child_sid, "FORK"))

    return child

# -------------------------
# MERGE
# -------------------------
def merge(a: Node, b: Node, target_sid: str):
    vec = [(x + y) / 2 for x, y in zip(a.vector, b.vector)]
    node = Node(target_sid, vec)

    node.parents = [a.sid, b.sid]

    GRAPH["nodes"][target_sid] = node
    GRAPH["edges"].append((a.sid, target_sid, "MERGE"))
    GRAPH["edges"].append((b.sid, target_sid, "MERGE"))

    return node

# -------------------------
# LINEAGE TRACE
# -------------------------
def lineage(sid: str):
    node = GRAPH["nodes"].get(sid)
    if not node:
        return None

    return {
        "sid": sid,
        "parents": node.parents,
        "children": node.children
    }

# -------------------------
# INSPECT
# -------------------------
def inspect():
    return {
        "nodes": list(GRAPH["nodes"].keys()),
        "edges": len(GRAPH["edges"])
    }
