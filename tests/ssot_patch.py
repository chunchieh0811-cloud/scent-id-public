# =========================================================
# P7.5 SSOT SAFETY PATCH (ADD TO main.py)
# =========================================================

from fastapi import HTTPException

def safe_get(graph, node_id: str):
    if node_id not in graph["nodes"]:
        raise HTTPException(status_code=404, detail=f"NODE_NOT_FOUND: {node_id}")
    return graph["nodes"][node_id]


def validate_node_exists(graph, sid: str):
    if sid not in graph["nodes"]:
        raise HTTPException(status_code=404, detail=f"INVALID_NODE: {sid}")
