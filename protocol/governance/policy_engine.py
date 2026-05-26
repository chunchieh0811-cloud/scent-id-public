# SIU Step 1 - Policy Engine

def check_policy(action: str, path: str) -> bool:
    """
    規則很簡單：
    - 禁止寫 core
    - 允許讀 data
    - 允許寫 data
    """

    path = path.lower()

    if "core" in path:
        if action == "WRITE":
            return False

    return True