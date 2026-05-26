from fastapi import FastAPI
from pydantic import BaseModel
from protocol.core.identity_graph_core import (
    GRAPH,
    Node,
    fork_node,
    merge_nodes,
    reconcile,
    inspect_graph
)

app = FastAPI(title="Scent-ID P7.2 SaaS Graph OS")

# =========================
# GENESIS BOOT
# =========================
GENESIS = Node("genesis", [0.5, 0.5, 0.5])
GRAPH["nodes"]["genesis"] = GENESIS

# =========================
# COMPAT MODELS (P7 + P7 SaaS)
# =========================
class ForkReq(BaseModel):
    parent_sid: str
    child_sid: str
    vector: list | None = None

class MergeReq(BaseModel):
    sid_a: str
    sid_b: str
    target_sid: str

class SaaSForkReq(BaseModel):
    namespace: str
    parent_sid: str
    child_sid: str
    vector: list | None = None

# =========================
# CORE ROOT
# =========================
@app.get("/")
def root():
    return {"status": "P7.2_SAAS_KERNEL_ACTIVE"}

@app.get("/health")
def health():
    return {"status": "OK", "layer": "P7.2"}

# =========================
# LEGACY GRAPH API (P7 COMPAT)
# =========================
@app.post("/graph/fork")
def fork(req: ForkReq):
    parent = GRAPH["nodes"][req.parent_sid]
    child = fork_node(parent, req.child_sid, req.vector)
    return {"child": child.sid}

@app.post("/graph/merge")
def merge(req: MergeReq):
    a = GRAPH["nodes"][req.sid_a]
    b = GRAPH["nodes"][req.sid_b]

    node = reconcile(a, b)
    if node:
        return {"merged": node.sid}
    return {"status": "conflict_not_merged"}

@app.get("/graph")
def graph():
    return inspect_graph()

# =========================
# SaaS COMPAT LAYER (NEW)
# =========================
@app.post("/api/v1/graph/fork")
def api_fork(req: SaaSForkReq):
    parent = GRAPH["nodes"][req.parent_sid]
    child = fork_node(parent, req.child_sid, req.vector)
    return {
        "namespace": req.namespace,
        "child": child.sid
    }

@app.post("/api/v1/graph/merge")
def api_merge(req: MergeReq):
    a = GRAPH["nodes"][req.sid_a]
    b = GRAPH["nodes"][req.sid_b]

    node = reconcile(a, b)
    if node:
        return {"merged": node.sid}
    return {"status": "conflict_not_merged"}

@app.get("/api/v1/graph/lineage")
def lineage():
    return inspect_graph()

# =========================
# DEBUG / INSPECT
# =========================
@app.get("/debug")
def debug():
    return {
        "nodes": len(GRAPH["nodes"]),
        "status": "P7.2_RUNNING"
    }
