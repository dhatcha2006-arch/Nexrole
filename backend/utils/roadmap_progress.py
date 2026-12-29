def roadmap_percent(done_steps: int, total_steps: int) -> int:
    return round((done_steps / total_steps) * 100) if total_steps > 0 else 0
