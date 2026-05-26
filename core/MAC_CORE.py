import time
import json
import os
from datetime import datetime

BASE_PATH = "D:\\SIU_RUNTIME"
STATE_FILE = os.path.join(BASE_PATH, "state.json")
LOG_FILE = os.path.join(BASE_PATH, "mac_log.txt")
SNAPSHOT_DIR = os.path.join(BASE_PATH, "snapshots")

os.makedirs(SNAPSHOT_DIR, exist_ok=True)

cycle_count = 0

state = {
    "status": "init",
    "energy": 1.0,
    "error": 0,
    "confidence": 1.0,
    "history": [],
    "learning_bias": 0.0
}

def log(msg):
    print(msg)

def compute_stability():
    return (state["energy"] * 0.4) + (state["confidence"] * 0.4) - (state["error"] * 0.2)

def stress_inject(cycle):
    # 🔥 壓力源：隨機干擾
    if cycle % 3 == 0:
        state["error"] += 1
        state["energy"] -= 0.1

    if cycle % 5 == 0:
        state["confidence"] -= 0.1

def decide():
    stability = compute_stability()

    if stability < 0.2:
        return "rollback", stability
    elif stability < 0.5:
        return "mutate", stability
    else:
        return "continue", stability

def act(decision):
    if decision == "rollback":
        state["status"] = "rollback"
        state["energy"] = 1.0
        state["error"] = 0
        state["confidence"] = 1.0

    elif decision == "mutate":
        state["status"] = "mutated"
        state["energy"] += 0.2
        state["confidence"] = max(0.1, state["confidence"] - 0.05)
        state["error"] += 1

    else:
        state["status"] = "running"
        state["energy"] -= 0.03
        state["confidence"] += 0.01

    state["energy"] = max(0, min(2, state["energy"]))
    state["confidence"] = max(0, min(1, state["confidence"]))

def loop():
    global cycle_count

    while True:
        cycle_count += 1

        stress_inject(cycle_count)

        decision, stability = decide()
        act(decision)

        print(f"[CYCLE {cycle_count}] stability={round(stability,2)} status={state['status']} energy={round(state['energy'],2)} error={state['error']}")

        time.sleep(0.5)  # 🔥 加速 4倍壓力

if __name__ == "__main__":
    print("[STRESS TEST START]")
    loop()
