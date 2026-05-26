import sys
sys.path.append(r"D:\Scent-ID\gateway")

from safeguard import safeguard

test = {
    "replay": False,
    "drift": False,
    "lock": False
}

print("SAFE RESULT:", safeguard(test))
