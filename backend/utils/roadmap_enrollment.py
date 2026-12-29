def can_enroll(is_published: bool, already_enrolled: bool) -> tuple[bool, str]:
    if not is_published:
        return False, 'Roadmap is not published'
    if already_enrolled:
        return False, 'Already enrolled'
    return True, 'ok'
