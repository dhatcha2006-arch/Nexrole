from datetime import datetime, timezone

def build_audit_entry(admin_id: int, action: str, target: str) -> dict:
    return {'admin_id': admin_id, 'action': action, 'target': target, 'ts': datetime.now(timezone.utc).isoformat()}
