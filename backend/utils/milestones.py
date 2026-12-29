def calculate_milestone_progress(milestones: list[dict]) -> int:
    if not milestones:
        return 0
    done = sum(1 for m in milestones if m.get('completed'))
    return round((done / len(milestones)) * 100)
