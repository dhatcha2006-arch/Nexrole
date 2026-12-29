def validate_password_change(old_pw: str, new_pw: str) -> tuple[bool, str]:
    if not old_pw or not new_pw:
        return False, 'Both old and new passwords are required'
    if old_pw == new_pw:
        return False, 'New password must differ from current password'
    if len(new_pw) < 8:
        return False, 'Password must be at least 8 characters'
    return True, 'ok'
