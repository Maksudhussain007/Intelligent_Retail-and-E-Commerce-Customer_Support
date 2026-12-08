"""Sliding-window rate limiter for LLM calls."""

import threading
import time
from collections import deque

from src.core.exceptions import RateLimitExceededError


class RateLimiter:
    def __init__(self, max_requests: int = 60, window_seconds: float = 60.0) -> None:
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self._timestamps: deque[float] = deque()
        self._lock = threading.Lock()

    def acquire(self) -> None:
        now = time.monotonic()
        with self._lock:
            while self._timestamps and (now - self._timestamps[0]) > self.window_seconds:
                self._timestamps.popleft()
            if len(self._timestamps) >= self.max_requests:
                raise RateLimitExceededError("LLM rate limit exceeded.")
            self._timestamps.append(now)
