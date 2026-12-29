def can_preview_draft(viewer_id: int | None, owner_id: int) -> bool:
    return viewer_id is not None and viewer_id == owner_id
