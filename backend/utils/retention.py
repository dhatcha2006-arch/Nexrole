def is_expired_record(age_days: int, max_days: int = 90) -> bool:
    return age_days > max_days
