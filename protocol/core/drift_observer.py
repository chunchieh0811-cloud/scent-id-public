from protocol.core.ir_layer import to_canonical_ir
from protocol.core.vector_engine import cosine_distance
from registry.manager import load_registry

def observe_drift(sid: str, input_data: dict):
    registry = load_registry()

    if sid not in registry:
        return {"status": "not_found"}

    reg = registry[sid]

    input_vector, _ = to_canonical_ir(input_data)
    reg_vector = reg["current_vector"]

    distance = cosine_distance(input_vector, reg_vector)

    drift_event = {
        "distance": distance,
        "version": reg["version"],
        "timestamp": 0
    }

    reg["drift_log"].append(drift_event)

    match_type = (
        "exact" if distance == 0 else
        "partial" if distance < reg["evolution_policy"]["threshold"] else
        "drifted"
    )

    return {
        "sid": sid,
        "distance": distance,
        "match_type": match_type,
        "evolution_allowed": (
            match_type == "partial"
            and not reg["locked"]
        )
    }
