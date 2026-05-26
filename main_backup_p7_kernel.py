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

app = FastAPI(title="Scent-ID P7 FINAL Graph Kernel")

# ----------------------------
# BOOT NODE (GENESIS)
# ----------------------------
GENESIS = Node("genesis", [0.5, 0.5, 0.5])
GRAPH["nodes"]["genesis"] = GENESIS

# ----------------------------
# MODELS
# ----------------------------
class ForkReq(BaseModel):
    parent_sid: str
    child_sid: str
    vector: list | None = None

class MergeReq(BaseModel):
    sid_a: str
    sid_b: str
    target_sid: str

# ----------------------------
# ROOT
# ----------------------------
@app.get("/")
def root():
    return {"status": "P7_FINAL_GRAPH_KERNEL"}

# ----------------------------
# FORK
# ----------------------------
@app.post("/graph/fork")
def fork(req: ForkReq):
    parent = GRAPH["nodes"][req.parent_sid]
    child = fork_node(parent, req.child_sid, req.vector)
    return {"child": child.sid}

# ----------------------------
# MERGE / RECONCILE
# ----------------------------
@app.post("/graph/merge")
def merge(req: MergeReq):
    a = GRAPH["nodes"][req.sid_a]
    b = GRAPH["nodes"][req.sid_b]

    node = reconcile(a, b)
    if node:
        return {"merged": node.sid}
    return {"status": "conflict_not_merged"}

# ----------------------------
# INSPECT GRAPH
# ----------------------------
@app.get("/graph")
def graph():
    return inspect_graph()
