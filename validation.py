def validate(mapping):
    required = ["Revenue", "OperatingCost", "DSCR"]

    missing = [f for f in required if f not in mapping]

    if missing:
        return {"status": "FAIL", "missing_fields": missing}

    return {"status": "PASS", "missing_fields": []}