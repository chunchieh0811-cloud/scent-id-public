from fastapi import FastAPI
from protocol.core.verify_engine import verify_sid
from registry.manager import load_registry, save_registry

app = FastAPI()

# =========================
# HEALTH CHECK
# =========================
@app.get("/health")
def health():
    return {"status": "ok"}

# =========================
# SID INIT (WRITE ONCE LOCK)
# =========================
@app.post("/sid/init")
def init(request: dict):

    sid = request["sid"]
    data = request["data"]

    registry = load_registry()
    registry.setdefault("registry", {})

    # LOCK RULE (immutable identity)
    if sid in registry["registry"]:
        return {
            "status": "locked",
            "sid": sid,
            "reason": "SID_ALREADY_EXISTS"
        }

    registry["registry"][sid] = {
        "sid": sid,
        "vector": data.get("vector", []),
        "version": 1,
        "history": [data.get("vector", [])],
        "cumulative_drift": 0.0
    }

    save_registry(registry)

    return {
        "status": "created",
        "sid": sid
    }


# =========================
# SID PROCESS (STATEFUL VERIFY + WRITEBACK)
# =========================
@app.post("/sid/process")
def process(request: dict):

    sid = request["sid"]
    data = request["data"]

    registry = load_registry()
    registry.setdefault("registry", {})

    # SID MUST EXIST
    if sid not in registry["registry"]:
        return {
            "sid": sid,
            "error": "SID_NOT_FOUND",
            "valid": False
        }

    record = registry["registry"][sid]

    # VERIFY
    result = verify_sid(sid, data, record["vector"])

    # =========================
    # STATE UPDATE (WRITE-BACK)
    # =========================
    drift = result.get("raw_drift", 0)

    record["history"].append(data.get("vector", []))
    record["cumulative_drift"] = record.get("cumulative_drift", 0) + drift
    record["version"] = record.get("version", 1) + 1
    record["last_drift"] = drift

    registry["registry"][sid] = record

    save_registry(registry)

    return {
        "sid": sid,
        "verify": result,
        "version": record["version"],
        "cumulative_drift": record["cumulative_drift"]
    }
