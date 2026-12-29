from backend.utils.ownership import assert_owner

def test_assert_owner():
    assert assert_owner(1, 1) is True
    assert assert_owner(1, 2) is False
