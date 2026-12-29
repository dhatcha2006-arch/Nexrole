_SEEN = {}

def check_idempotency(key: str):
    return _SEEN.get(key)

def save_idempotency(key: str, result):
    _SEEN[key] = result
