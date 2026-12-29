from backend.utils.api_meta import with_meta

def test_with_meta_contract():
    res = with_meta([1, 2], total=2)
    assert res['meta']['total'] == 2
