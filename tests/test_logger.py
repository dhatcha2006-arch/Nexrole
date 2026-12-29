from backend.utils.logger import get_logger

def test_get_logger():
    log = get_logger('test')
    assert log.name == 'test'
