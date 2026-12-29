import re

EMAIL_RE = re.compile(r'^[^@\s]+@[^@\s]+\.[^@\s]+$')

def is_valid_email(email: str) -> bool:
    return bool(email and EMAIL_RE.match(email.strip()))
