def normalize_project_order(project_ids: list[int]) -> list[tuple[int, int]]:
    return [(pid, idx + 1) for idx, pid in enumerate(project_ids)]
