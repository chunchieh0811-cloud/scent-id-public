import json
import math
from typing import Dict, Tuple

def to_canonical_ir(data: Dict[str, float]) -> Tuple[list, float]:

    if not data:
        return [], 0.0

    keys = sorted(data.keys())

    values = []
    for k in keys:
        try:
            values.append(float(data[k]))
        except:
            values.append(0.0)

    # integrity = coverage ratio (not schema-dependent)
    integrity = len([v for v in values if v != 0.0]) / max(len(values), 1)

    # L2 normalize (manual)
    norm = math.sqrt(sum(v*v for v in values))

    if norm == 0:
        return values, integrity

    vector = [v / norm for v in values]

    return vector, round(integrity, 4)
