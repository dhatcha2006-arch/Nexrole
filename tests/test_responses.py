import backend.utils.responses as responses

def test_responses_exports():
    assert callable(responses.ok)
    assert callable(responses.fail)
