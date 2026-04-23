from __future__ import annotations

import time
from dataclasses import dataclass
import requests


@dataclass
class RateLimitState:
    remaining: int | None = None
    reset_seconds: int | None = None
    retry_after: int | None = None


def extract_rate_limit_state(response: requests.Response) -> RateLimitState:
    headers = response.headers
    def _int_or_none(value: str | None) -> int | None:
        if value is None:
            return None
        try:
            return int(float(value))
        except ValueError:
            return None
    return RateLimitState(
        remaining=_int_or_none(headers.get("RateLimit-Remaining")),
        reset_seconds=_int_or_none(headers.get("RateLimit-Reset")),
        retry_after=_int_or_none(headers.get("Retry-After")),
    )


def respectful_sleep_if_needed(state: RateLimitState) -> None:
    if state.retry_after and state.retry_after > 0:
        time.sleep(min(state.retry_after, 10))
