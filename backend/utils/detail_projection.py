def project_fields(record: dict, fields: set[str]) -> dict:
    return {k: v for k, v in record.items() if k in fields}
