from registry.manager import load_registry, save_registry

def propose_evolution(sid: str, new_vector: list, reason: str):
    registry = load_registry()

    if sid not in registry:
        return {"status": "not_found"}

    reg = registry[sid]

    proposal = {
        "from_version": reg["version"],
        "to_vector": new_vector,
        "reason": reason,
        "approved": False
    }

    # 不直接寫入，只記錄 proposal
    if "proposals" not in reg:
        reg["proposals"] = []

    reg["proposals"].append(proposal)

    save_registry(registry)

    return proposal
