ALLOWED_LEVELS = {'beginner', 'intermediate', 'advanced', 'expert'}

def is_valid_proficiency(level: str) -> bool:
    return (level or '').lower() in ALLOWED_LEVELS
