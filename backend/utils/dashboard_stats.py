def summarize_learner_progress(completed: int, total: int) -> dict:
    pct = round((completed / total) * 100) if total > 0 else 0
    return {'completed': completed, 'total': total, 'percent': pct}
