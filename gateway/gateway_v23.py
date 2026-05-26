from verify import verify
from authorize import authorize
from safeguard import safeguard
from reducer import reducer

from nonce import check_nonce
from signature import verify_signature

from schema import validate_schema
from contract import contract_check
from audit_chain import append_audit

def handle_request(request):

    append_audit({"stage": "REQUEST_START"})

    # =====================================================
    # SCHEMA VALIDATION
    # =====================================================

    schema = validate_schema(request)

    if schema != "SCHEMA_OK":

        append_audit({
            "stage": "SCHEMA_FAIL",
            "reason": schema
        })

        return {
            "decision": "REJECT",
            "reason": schema
        }

    # =====================================================
    # CONTRACT FREEZE
    # =====================================================

    contract = contract_check(request)

    if contract != "CONTRACT_OK":

        append_audit({
            "stage": "CONTRACT_FAIL"
        })

        return {
            "decision": "REJECT",
            "reason": contract
        }

    # =====================================================
    # VERIFY
    # =====================================================

    v = verify(request)

    if v != "VALID":

        append_audit({
            "stage": "VERIFY_FAIL"
        })

        return {
            "decision": "REJECT",
            "reason": "VERIFY_FAIL"
        }

    # =====================================================
    # NONCE
    # =====================================================

    n = check_nonce(request)

    if n != "OK":

        append_audit({
            "stage": "NONCE_FAIL"
        })

        return {
            "decision": "REJECT",
            "reason": n
        }

    # =====================================================
    # SIGNATURE
    # =====================================================

    sgn = verify_signature(request)

    if sgn != "OK":

        append_audit({
            "stage": "SIGNATURE_FAIL"
        })

        return {
            "decision": "REJECT",
            "reason": sgn
        }

    # =====================================================
    # AUTHORIZE
    # =====================================================

    a = authorize(request)

    if a != "ALLOW":

        append_audit({
            "stage": "AUTH_FAIL"
        })

        return {
            "decision": "REJECT",
            "reason": "AUTH_FAIL"
        }

    # =====================================================
    # SAFEGUARD
    # =====================================================

    s = safeguard(request)

    if s != "PASS":

        append_audit({
            "stage": "SAFEGUARD_FAIL"
        })

        return {
            "decision": "REJECT",
            "reason": s
        }

    # =====================================================
    # REDUCER
    # =====================================================

    result = reducer(v, a, s, request)

    append_audit({
        "stage": "FORWARD_TO_L1"
    })

    return {
        "decision": result["decision"],
        "status": "L2.3_SECURE"
    }
