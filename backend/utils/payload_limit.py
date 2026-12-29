MAX_BYTES = 1024 * 1024

def is_within_limit(content_length: int | None) -> bool:
    return content_length is None or content_length <= MAX_BYTES
