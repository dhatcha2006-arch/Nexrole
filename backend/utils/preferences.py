ALLOWED_KEYS = {'theme', 'language', 'timezone', 'email_digest'}

def filter_preferences(payload: dict) -> dict:
    return {k: v for k, v in (payload or {}).items() if k in ALLOWED_KEYS}
