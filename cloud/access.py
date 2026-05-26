import json
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "registry.json")

def load():
    with open(DB_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def get_current_vector(sid):
    db = load()
    return db.get(sid, {}).get("current_vector", None)

def get_versions(sid):
    db = load()
    return db.get(sid, {}).get("versions", [])
