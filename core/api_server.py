```python
from fastapi import FastAPI
from pydantic import BaseModel
import sqlite3
import hashlib
import sys
import os
import uuid
import hmac
from datetime import datetime

from config.system import DB_PATH

# =========================================
# Runtime Import
# =========================================

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
if BASE_DIR not in sys.path:
    sys.path.append(BASE_DIR)

from runtime.semantic_compiler import ScentOntologyCompiler
from security.semantic_registry import SEMANTIC_RULES_V1

# =========================================
# NETWORK (NEW LAYER)
# =========================================

from runtime.network.node_registry import get_nodes, update_trust
from runtime.network.trust_ledger import record_transfer

# =========================================
# APP
# =========================================

app = FastAPI()

# =========================================
# COMPILER
# =========================================

compiler = ScentOntologyCompiler(registry=SEMANTIC_RULES_V1)

# =========================================
# CORE VERSION
# =========================================

CORE_VERSION = {
    "compiler": "SLS-IR-v1",
    "ontology": "SLS-CONCEPT-v1",
    "schema": "v2.1",
    "api": "v1.3-blackbox-network"
}

# =========================================
# SECRET (BLACKBOX)
# =========================================

SECRET = os.getenv("SCENT_ID_CORE_SECRET", "DEV_INSECURE_SECRET")

# =========================================
# MODELS
# =========================================

class SIDRequest(BaseModel):
    scent_text: str

class SIDVerifyRequest(BaseModel):
    scent_text: str
    sid: str

class SIDTransferRequest(BaseModel):
    sid: str
    from_node: str
    to_node: str

# =========================================
# DB INIT
# =========================================

def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()

    c.execute("PRAGMA journal_mode=WAL;")
    c.execute("PRAGMA synchronous=NORMAL;")

    c.execute("""
        CREATE TABLE IF NOT EXISTS ledger (
            id TEXT PRIMARY KEY,
            sid TEXT,
            action TEXT,
            amount REAL,
            timestamp TEXT
        )
    """)

    conn.commit()
    conn.close()

init_db()

# =========================================
# LEDGER
# =========================================

def write_ledger(sid: str, action: str):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()

    c.execute("""
        INSERT INTO ledger (id, sid, action, amount, timestamp)
        VALUES (?, ?, ?, ?, ?)
    """, (
        str(uuid.uuid4()),
        sid,
        action,
        0.01,
        datetime.utcnow().isoformat()
    ))

    conn.commit()
    conn.close()

# =========================================
# IR BUILD
# =========================================

def build_ir(text: str):
    result = compiler.compile(text)

    tokens_sorted = sorted(result["ir_trace"]["tokens"])

    canonical = {
        "tokens": tokens_sorted,
        "fingerprint": result["ir_trace"]["fingerprint"],
        "compiler": CORE_VERSION["compiler"],
        "ontology": CORE_VERSION["ontology"]
    }

    return canonical, result

# =========================================
# SIGN
# =========================================

def sign(data: str) -> str:
    return hmac.new(
        SECRET.encode(),
        data.encode(),
        hashlib.sha256
    ).hexdigest()

# =========================================
# SID GENERATE
# =========================================

@app.post("/sid/generate")
def sid_generate(payload: SIDRequest):

    canonical, result = build_ir(payload.scent_text)

    base = hashlib.sha256(str(canonical).encode()).hexdigest()
    signature = sign(base)

    sid = f"SID-BB1-{base[:24]}-{signature[:24]}"

    write_ledger(sid, "generate")

    return {
        "status": "OK",
        "sid": sid,
        "mode": "BLACKBOX_NETWORK_V1",
        "compiled": result
    }

# =========================================
# SID VERIFY
# =========================================

@app.post("/sid/verify")
def sid_verify(payload: SIDVerifyRequest):

    canonical, _ = build_ir(payload.scent_text)

    base = hashlib.sha256(str(canonical).encode()).hexdigest()
    signature = sign(base)

    expected = f"SID-BB1-{base[:24]}-{signature[:24]}"

    valid = expected == payload.sid

    write_ledger(payload.sid, "verify")

    return {
        "valid": valid,
        "expected_sid": expected,
        "input_sid": payload.sid,
        "mode": "BLACKBOX_VERIFY_V1"
    }

# =========================================
# 🌐 TRUST NETWORK LAYER (BLOCKCHAIN-LIKE)
# =========================================

@app.post("/sid/network/register")
def register_node(node_id: str):

    nodes = get_nodes()
    nodes.append(node_id)

    update_trust(node_id, 1.0)

    return {
        "status": "NODE_REGISTERED",
        "node": node_id,
        "trust": 1.0
    }

@app.post("/sid/network/transfer")
def transfer_sid(payload: SIDTransferRequest):

    record_transfer(
        payload.sid,
        payload.from_node,
        payload.to_node
    )

    return {
        "status": "TRANSFER_OK",
        "sid": payload.sid,
        "from": payload.from_node,
        "to": payload.to_node,
        "network": "CONSENSUS_ACCEPTED"
    }

# =========================================
# BILLING
# =========================================

@app.get("/billing/summary")
def billing_summary():

    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()

    c.execute("""
        SELECT COUNT(*), SUM(amount)
        FROM ledger
    """)

    result = c.fetchone()
    conn.close()

    return {
        "total_requests": result[0],
        "total_revenue": result[1]
    }

# =========================================
# HEALTH
# =========================================

@app.get("/health")
def health():
    return {
        "status": "Scent-ID FULL BLACKBOX NETWORK ONLINE",
        "core": CORE_VERSION
    }

# =========================================
# ROOT
# =========================================

@app.get("/")
def root():
    return {
        "status": "Scent-ID NETWORK ACTIVE",
        "mode": "SOVEREIGN-TRUST-LAYER-V1"
    }
```
