def assert_owner(owner_id: int, current_user_id: int) -> bool:
    return int(owner_id) == int(current_user_id)
