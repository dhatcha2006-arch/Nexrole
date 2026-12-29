from backend.utils.safe_sort import resolve_sort_column

def test_invalid_sort_falls_back():
    assert resolve_sort_column('drop_table', {'id', 'name'}) == 'id'
