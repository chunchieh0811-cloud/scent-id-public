import hashlib
import json

_seen = set()

def canonicalize(data):
    return json.dumps(data, sort_keys=True, separators=(",", ":"))

def hash_input(data):
    return hashlib.sha256(canonicalize(data).encode()).hexdigest()

def replay_check(h):
    if h in _seen:
        return "501_REPLAY_FAIL"
    _seen.add(h)
    return "OK"

def drift_check(a,b):
    if a != b:
        return "502_DRIFT_FAIL"
    return "OK"

def l2_engine(input_data):

    h = hash_input(input_data)

    if replay_check(h) != "OK":
        return {"decision":"REJECT","code":"501"}

    if drift_check(h,h) != "OK":
        return {"decision":"REJECT","code":"502"}

    if input_data.get("verify")=="VALID" and input_data.get("authorize")=="ALLOW" and input_data.get("safeguard")=="PASS":
        return {
            "decision":"FORWARD_TO_L1",
            "hash":h,
            "trace":"VERIFY→AUTHORIZE→SAFEGUARD"
        }

    return {"decision":"REJECT","code":"400"}
