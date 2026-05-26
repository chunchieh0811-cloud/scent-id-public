from protocol.core.ir_layer import to_canonical_ir

def cosine_distance(v1, v2):

    if not v1 or not v2:
        return 1.0

    dot = sum(a*b for a,b in zip(v1,v2))
    mag1 = sum(a*a for a in v1) ** 0.5
    mag2 = sum(b*b for b in v2) ** 0.5

    if mag1 == 0 or mag2 == 0:
        return 1.0

    return 1.0 - (dot / (mag1 * mag2))


def evaluate_identity(input_data, registered_vector, threshold=0.02):

    input_vector, integrity = to_canonical_ir(input_data)

    distance = cosine_distance(input_vector, registered_vector)

    if distance == 0 and integrity == 1:
        return {
            "valid": True,
            "integrity": integrity,
            "distance": distance,
            "match_type": "exact"
        }

    if distance <= threshold and integrity >= 0.8:
        return {
            "valid": True,
            "integrity": integrity,
            "distance": distance,
            "match_type": "partial"
        }

    if distance <= threshold * 3:
        return {
            "valid": False,
            "integrity": integrity,
            "distance": distance,
            "match_type": "drifted"
        }

    return {
        "valid": False,
        "integrity": integrity,
        "distance": distance,
        "match_type": "rejected"
    }
