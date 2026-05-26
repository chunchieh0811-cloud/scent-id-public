# =========================
# L1 CORE - PURE SYSTEM
# =========================

class GraphCore:
    def __init__(self):
        self.nodes = {}

    # -------------------------
    # GENESIS
    # -------------------------
    def genesis(self, sid: str, vector: list):
        self.nodes[sid] = {
            "vector": vector,
            "state": "init"
        }
        return {"ok": True, "sid": sid}

    # -------------------------
    # FORK
    # -------------------------
    def fork(self, parent_sid: str, child_sid: str, vector=None):
        if parent_sid not in self.nodes:
            return {"error": "parent_not_found"}

        parent = self.nodes[parent_sid]

        self.nodes[child_sid] = {
            "vector": vector or parent["vector"],
            "state": "forked"
        }

        return {"ok": True, "child": child_sid}

    # -------------------------
    # MERGE
    # -------------------------
    def merge(self, sid_a: str, sid_b: str, target_sid: str):
        if sid_a not in self.nodes or sid_b not in self.nodes:
            return {"error": "missing_nodes"}

        self.nodes[target_sid] = {
            "vector": self.nodes[sid_a]["vector"],
            "state": "merged"
        }

        return {"ok": True, "target": target_sid}

    # -------------------------
    # SNAPSHOT (PURE STATE)
    # -------------------------
    def snapshot(self):
        return self.nodes

    # -------------------------
    # VALIDATE (LIGHT CHECK ONLY)
    # -------------------------
    def validate(self):
        return {
            "nodes": len(self.nodes),
            "status": "ok"
        }
