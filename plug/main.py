from fastapi import FastAPI
from gateway.verify import verify_with_history
from gateway.version_engine import replay_identity

app = FastAPI(title="SID P6.3 Identity Version System")

@app.post("/verify")
def verify(payload: dict):
    return verify_with_history(payload, "sid_demo_001")

@app.get("/replay")
def replay():
    return replay_identity("sid_demo_001")

@app.get("/")
def root():
    return {"status": "P6.3 VERSIONING ACTIVE"}
