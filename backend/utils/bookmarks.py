def add_unique_bookmark(existing: set[int], career_id: int) -> set[int]:
    updated = set(existing)
    updated.add(int(career_id))
    return updated
