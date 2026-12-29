SUPPORTED_CHANNELS = {'in_app', 'email', 'weekly_digest'}

def normalize_notif_prefs(prefs: dict) -> dict:
    return {k: bool(prefs.get(k, True)) for k in SUPPORTED_CHANNELS}
