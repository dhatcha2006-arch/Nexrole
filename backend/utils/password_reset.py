import secrets, time

_TOKENS = {}

def create_reset_token(email: str, ttl: int = 900) -> str:
    token = secrets.token_urlsafe(32)
    _TOKENS[token] = {'email': email.lower(), 'exp': time.time() + ttl, 'used': False}
    return token

def verify_reset_token(token: str):
    rec = _TOKENS.get(token)
    if not rec or rec['used'] or time.time() > rec['exp']:
        return None
    rec['used'] = True
    return rec['email']
