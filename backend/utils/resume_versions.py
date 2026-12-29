def next_version_number(existing_versions: list[int]) -> int:
    return (max(existing_versions) + 1) if existing_versions else 1
