import os, uuid

def safe_image_name(original_name: str) -> str:
    _, ext = os.path.splitext((original_name or '').lower())
    return f'{uuid.uuid4().hex}{ext}'
