from backend.utils.date_utils import utc_now_iso

def test_utc_now_iso_returns_string():
    val = utc_now_iso()
    assert isinstance(val, str) and 'T' in val
