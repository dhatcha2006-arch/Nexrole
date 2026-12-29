import secrets

_VERIFIED = set()
_PENDING = {}

def generate_verification_token(user_id: int) -> str:
    tok = secrets.token_urlsafe(24)
    _PENDING[tok] = user_id
    return tok

def confirm_verification(token: str) -> bool:
    uid = _PENDING.pop(token, None)
    if uid is None:
        return False
    _VERIFIED.add(uid)
    return True
