from backend.utils.pagination import sanitize_page_params

def test_negative_page_clamped():
    assert sanitize_page_params(-5, 999) == (1, 100)
