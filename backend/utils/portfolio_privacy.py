def can_view_portfolio(is_public: bool, viewer_id: int | None, owner_id: int) -> bool:
    return bool(is_public or (viewer_id is not None and viewer_id == owner_id))
