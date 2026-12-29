from backend.config import Config

def test_config_has_secret_key():
    assert hasattr(Config, 'SECRET_KEY')
