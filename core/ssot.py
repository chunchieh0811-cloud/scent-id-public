import copy

class SSOTGraph:
    def __init__(self):
        self.nodes = {}

    # =========================
    # SAFE GET (NO KEYERROR EVER)
    # =========================
    def safe_node(self, sid):
        if sid not in self.nodes:
            return None
        return self.nodes[sid]

    # =========================
    # GENESIS
    # =========================
    def genesis(self, sid, vector):
        if sid in self.nodes:
            return {"status": "exists", "sid": sid}

        self.nodes[sid] = {
            "parents": [],
            "children": [],
            "vector": vector
        }

        return {"status": "genesis_ok", "sid": sid}

    # =========================
    # FORK (KEYERROR FREE)
    # =========================
    def fork(self, parent_sid, child_sid, vector=None):
        parent = self.safe_node(parent_sid)

        if parent is None:
            return {"status": "error", "reason": "parent_not_found"}

        if child_sid in self.nodes:
            return {"status": "error", "reason": "child_exists"}

        if vector is None:
            vector = parent["vector"]

        self.nodes[child_sid] = {
            "parents": [parent_sid],
            "children": [],
            "vector": vector
        }

        self.nodes[parent_sid]["children"].append(child_sid)

        return {"status": "ok", "child": child_sid}

    # =========================
    # MERGE (SAFE + CONTROLLED)
    # =========================
    def merge(self, a, b, target):

        node_a = self.safe_node(a)
        node_b = self.safe_node(b)

        if node_a is None or node_b is None:
            return {"status": "error", "reason": "missing_node"}

        if target in self.nodes:
            return {"status": "error", "reason": "target_exists"}

        merged = [
            (x + y) / 2 for x, y in zip(node_a["vector"], node_b["vector"])
        ]

        self.nodes[target] = {
            "parents": [a, b],
            "children": [],
            "vector": merged
        }

        self.nodes[a]["children"].append(target)
        self.nodes[b]["children"].append(target)

        return {"status": "ok", "target": target}

    # =========================
    # INSPECT (CLEAN OUTPUT ONLY)
    # =========================
    def inspect(self):
        return copy.deepcopy(self.nodes)
