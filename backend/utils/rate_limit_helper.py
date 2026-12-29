import time
from collections import defaultdict

class SlidingWindowLimiter:
    def __init__(self, limit=60, window=60):
        self.limit = limit
        self.window = window
        self.hits = defaultdict(list)

    def allow(self, key: str) -> bool:
        now = time.time()
        self.hits[key] = [t for t in self.hits[key] if now - t < self.window]
        if len(self.hits[key]) >= self.limit:
            return False
        self.hits[key].append(now)
        return True
