def can_authenticate(is_active: bool) -> tuple[bool, str]:
    if not is_active:
        return False, 'Account is deactivated'
    return True, 'ok'
