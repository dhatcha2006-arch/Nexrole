from backend.utils.upload_validator import is_allowed_upload

def test_blocks_exe():
    assert is_allowed_upload('malware.exe') is False
