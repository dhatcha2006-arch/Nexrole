def toggle_resource_bookmark(saved: set[int], resource_id: int) -> tuple[set[int], bool]:
    s = set(saved)
    if resource_id in s:
        s.remove(resource_id)
        return s, False
    s.add(resource_id)
    return s, True
