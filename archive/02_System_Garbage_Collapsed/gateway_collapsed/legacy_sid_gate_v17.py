import os
import shutil
import json

ROOT = r"D:\Scent-ID"

INBOX = os.path.join(ROOT, "INBOX")
QUARANTINE = os.path.join(ROOT, "QUARANTINE")
LOCAL = os.path.join(ROOT, "LOCAL_CORE")
CLOUD = os.path.join(ROOT, "CLOUD_RUNTIME")
REPORT = os.path.join(ROOT, "REPORTS", "gate_report.json")

result = []

def classify(code):

    c = code.lower()

    if "requests" in c or "socket" in c or "fastapi" in c:
        return "CLOUD"

    if "os.remove" in c or "shutil.rmtree" in c:
        return "BLOCK"

    return "LOCAL"

for file in os.listdir(INBOX):

    path = os.path.join(INBOX, file)

    if not os.path.isfile(path):
        continue

    try:

        with open(path, "r", encoding="utf-8") as f:
            code = f.read()

        route = classify(code)

        if route == "LOCAL":
            target = os.path.join(LOCAL, file)

        elif route == "CLOUD":
            target = os.path.join(CLOUD, file)

        else:
            target = os.path.join(QUARANTINE, file)

        shutil.move(path, target)

        result.append({
            "file": file,
            "route": route,
            "target": target
        })

    except Exception as e:

        result.append({
            "file": file,
            "error": str(e)
        })

with open(REPORT, "w", encoding="utf-8") as f:
    json.dump(result, f, indent=2, ensure_ascii=False)

print("")
print("================================")
print(" SID GATE COMPLETE ")
print("================================")

for r in result:

    if "route" in r:
        print(f"📦 {r['file']} → {r['route']}")

    else:
        print(f"❌ {r['file']} → ERROR")

print("")
print("📄 報告已輸出：")
print(REPORT)
print("")
