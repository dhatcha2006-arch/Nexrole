from datetime import datetime, timezone

def mark_deleted(record: dict) -> dict:
    record['deleted_at'] = datetime.now(timezone.utc).isoformat()
    return record
