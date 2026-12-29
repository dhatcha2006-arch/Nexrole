def validate_bulk_user_ids(ids: list) -> list[int]:
    return [int(i) for i in ids if str(i).isdigit()]
