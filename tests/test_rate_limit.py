from backend.utils.rate_limit_helper import SlidingWindowLimiter

def test_rate_limiter_blocks_over_limit():
    limiter = SlidingWindowLimiter(limit=2, window=60)
    assert limiter.allow('ip1') is True
    assert limiter.allow('ip1') is True
    assert limiter.allow('ip1') is False
