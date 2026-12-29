from datetime import datetime, timezone

def build_activity_event(user_id: int, action: str, detail: str = '') -> dict:
    return {'user_id': user_id, 'action': action, 'detail': detail, 'created_at': datetime.now(timezone.utc).isoformat()}
