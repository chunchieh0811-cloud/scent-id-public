import json
import os

# =========================
# SID ROOT ANCHOR
# =========================

ROOT_DIR = r"D:\Scent-ID"

PATH = os.path.join(
    ROOT_DIR,
    "registry",
    "identity_store.json"
)

# =========================
# SID REGISTRY IO
# =========================

def load():

    with open(PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def save(data):

    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


# =========================
# SID COMPAT LAYER
# =========================

def load_registry():
    return load()


def save_registry(data):
    return save(data)


# =========================
# SID STATE EVOLUTION
# =========================

def update_sid(sid, new_vec, drift):

    db = load()

    registry = db.get("registry", {})

    if sid not in registry:
        return

    rec = registry[sid]

    # -------------------------
    # PURE STATE EVOLUTION
    # -------------------------

    rec["version"] += 1

    rec["cumulative_drift"] += drift

    rec["current_vector"] = new_vec

    # -------------------------
    # SAVE STATE
    # -------------------------

    db["registry"] = registry

    save(db)


# =========================
# LOCAL TEST
# =========================

if __name__ == "__main__":

    print("=== SID MANAGER ACTIVE ===")

    data = load()

    print(data.keys())