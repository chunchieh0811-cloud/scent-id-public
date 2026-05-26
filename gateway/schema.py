REQUIRED_FIELDS = {
    "id": str,
    "payload": dict,
    "actor": dict,
    "nonce": str,
    "signature": str,
    "replay": bool,
    "drift": bool,
    "lock": bool
}

def validate_schema(request):

    for field, expected_type in REQUIRED_FIELDS.items():

        if field not in request:
            return f"MISSING_{field}"

        if not isinstance(request[field], expected_type):
            return f"INVALID_TYPE_{field}"

    return "SCHEMA_OK"
