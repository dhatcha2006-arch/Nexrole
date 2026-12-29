def chunk_ids(ids: list[int], size: int = 50):
    for i in range(0, len(ids), size):
        yield ids[i:i + size]
