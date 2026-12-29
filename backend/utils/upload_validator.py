import os

ALLOWED_EXTS = {'.pdf', '.png', '.jpg', '.jpeg'}

def is_allowed_upload(filename: str) -> bool:
    _, ext = os.path.splitext((filename or '').lower())
    return ext in ALLOWED_EXTS
