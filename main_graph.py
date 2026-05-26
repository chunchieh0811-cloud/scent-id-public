from fastapi import FastAPI
from protocol.core.identity_graph import fork_identity, reconcile

app = FastAPI()

# simplified in-memory graph (production would use registry)
GRAPH = {"nodes": {}, "edges": []}

@app.post("/sid/fork")
def fork(payload: dict):
    return {
        "fork_id": fork_identity(GRAPH, payload["sid"], payload["vector"], payload.get("reason", "unknown"))
    }

@app.post("/sid/reconcile")
def reconcile_sid(payload: dict):
    result = reconcile(GRAPH, payload["sid"])
    return {"canonical": result}
