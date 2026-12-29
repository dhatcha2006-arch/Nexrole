def with_meta(data, total: int | None = None) -> dict:
    return {'data': data, 'meta': {'total': total}}
