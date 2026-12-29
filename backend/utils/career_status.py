ALLOWED_CAREER_STATES = {'draft', 'published', 'archived'}

def is_valid_career_state(state: str) -> bool:
    return (state or '').lower() in ALLOWED_CAREER_STATES
