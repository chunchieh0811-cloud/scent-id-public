import time
from cloud.access import load

def build_version_tree(sid: str):
    db = load()
    return db.get(sid, {}).get("versions", [])

def replay_identity(sid: str):
    """
    Reconstruct full identity evolution timeline
    """
    versions = build_version_tree(sid)

    timeline = []
    for v in versions:
        timeline.append({
            "t": v["timestamp"],
            "v": v["version"],
            "drift": v["drift"],
            "vector": v["vector"]
        })

    return timeline


def rollback_to_version(sid: str, version_id: int):
    """
    Pure logical rollback (no deletion, only state pointer change)
    """
    from cloud.access import load
    db = load()

    versions = db[sid]["versions"]

    target = None
    for v in versions:
        if v["version"] == version_id:
            target = v
            break

    if not target:
        return None

    db[sid]["current_vector"] = target["vector"]
    return target
