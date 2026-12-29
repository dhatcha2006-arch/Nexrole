def parse_fields_param(raw: str, allowed: set[str]) -> list[str]:
    return [f.strip() for f in (raw or '').split(',') if f.strip() in allowed]
