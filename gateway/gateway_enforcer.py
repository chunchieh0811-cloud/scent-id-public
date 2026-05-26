from contract import load_contract

def enforce_flow(stage):
    c = load_contract()
    if stage not in c["flow"]:
        return "BLOCK"
    return "OK"

def check_bypass(path):
    c = load_contract()
    if c["bypass"] == False and path != "gateway":
        return "BYPASS_BLOCK"
    return "OK"
