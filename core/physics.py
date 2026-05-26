"""
SID CORE (FROZEN LAYER)
- NO IO
- NO STATE
- PURE FUNCTION ONLY
"""

import math

def l2(vec):
    return math.sqrt(sum(x*x for x in vec))

def cosine_distance(a, b):
    dot = sum(x*y for x, y in zip(a, b))
    na = l2(a)
    nb = l2(b)
    if na == 0 or nb == 0:
        return 1.0
    return 1 - (dot / (na * nb))


def canonical(vec_dict):
    keys = sorted(vec_dict.keys())
    vec = [float(vec_dict[k]) for k in keys]
    norm = l2(vec)
    if norm > 0:
        vec = [x / norm for x in vec]
    return vec
