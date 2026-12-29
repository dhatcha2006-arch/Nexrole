import time

def is_session_expired(expires_at: float) -> bool:
    return time.time() >= expires_at
