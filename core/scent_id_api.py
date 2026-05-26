# =========================================================
# SID L2 ROUTING LOCK
# Deterministic Gateway Entry
# =========================================================

from gateway.verify import verify
from gateway.authorize import authorize
from gateway.safeguard import safeguard
from gateway.reducer import reducer

# ---------------------------------------------------------
# L1 CORE IMPORT
# ---------------------------------------------------------

from protocol.core.sid_engine import process_sid


# =========================================================
# ROUTING ENTRY
# =========================================================

def route_request(payload, state, system_state):

    # =====================================================
    # 1. VERIFY
    # =====================================================

    verify_result = verify(payload)

    # =====================================================
    # 2. AUTHORIZE
    # =====================================================

    authorize_result = authorize(payload, state)

    # =====================================================
    # 3. SAFEGUARD
    # =====================================================

    safeguard_result = safeguard(payload, system_state)

    # =====================================================
    # 4. REDUCER
    # =====================================================

    final_result = reducer(
        verify_result,
        authorize_result,
        safeguard_result
    )

    # =====================================================
    # REJECT FLOW
    # =====================================================

    if final_result["status"] != "FORWARD_TO_L1":
        return final_result

    # =====================================================
    # L1 CORE EXECUTION
    # =====================================================

    return process_sid(payload)
