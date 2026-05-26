from core.physics import canonical, cosine_distance
from cloud.access import get_current_vector, get_versions

DRIFT_LIMIT = 0.15


def compute_verification_state(input_data: dict, sid: str):
    """
    SID Verification PURE MEASUREMENT LAYER
    不做任何 allow / deny 決策
    """

    stored = get_current_vector(sid)

    if stored is None:
        return {
            "sid": sid,
            "status": "MISSING"
        }

    input_vec = canonical(input_data)
    drift = cosine_distance(input_vec, stored)

    versions = get_versions(sid)
    next_version = len(versions) + 1

    return {
        "sid": sid,
        "drift": drift,
        "version": next_version,
        "threshold": DRIFT_LIMIT,
        "state": "MEASURED"
    }