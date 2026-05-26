"""
SID CLOUD LAYER
- persistence only
- no logic
"""

import json
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "registry.json")

def load_db():
    if not os.path.exists(DB_PATH):
        return {}
    with open(DB_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def save_db(db):
    with open(DB_PATH, "w", encoding="utf-8") as f:
        json.dump(db, f, indent=2)
