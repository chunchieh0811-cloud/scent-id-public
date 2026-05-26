from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Optional

from core.graph import GraphCore

# =========================
# APP INIT (L1 CORE FREEZE)
# =========================
app = FastAPI()

GRAPH = GraphCore()

# =========================
# MODELS (STRICT CONTRACT)
# =========================

class GenesisReq(BaseModel):
    sid: str
    vector: List[float]

class ForkReq(BaseModel):
    parent_sid: str
    child_sid: str
    vector: Optional[List[float]] = None

class MergeReq(BaseModel):
    sid_a: str
    sid_b: str
    target_sid: str


# =========================
# HEALTH
# =========================
@app.get("/health")
def health():
    return {"status": "L1_CORE_FREEZE"}


# =========================
# GRAPH API (L1 STABLE CONTRACT)
# =========================

@app.post("/api/v1/graph/genesis")
def genesis(req: GenesisReq):
    return GRAPH.genesis(req.sid, req.vector)


@app.post("/api/v1/graph/fork")
def fork(req: ForkReq):
    return GRAPH.fork(req.parent_sid, req.child_sid, req.vector)


@app.post("/api/v1/graph/merge")
def merge(req: MergeReq):
    return GRAPH.merge(req.sid_a, req.sid_b, req.target_sid)


# =========================
# CORE READ APIs
# =========================

@app.get("/api/v1/graph/inspect")
def inspect():
    return GRAPH.snapshot()


@app.get("/api/v1/graph/validate")
def validate():
    return GRAPH.validate()