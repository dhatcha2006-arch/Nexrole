VALID_STATUSES = {'not_started', 'in_progress', 'completed'}

def validate_goal(title: str, status: str = 'not_started') -> bool:
    return bool(title and title.strip()) and status in VALID_STATUSES
