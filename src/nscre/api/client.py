from __future__ import annotations

import logging
from typing import Any
import requests

from nscre.config import settings
from nscre.api.rate_limit import extract_rate_limit_state, respectful_sleep_if_needed

logger = logging.getLogger(__name__)


class NationStatesAPIError(RuntimeError):
    pass


class NationStatesClient:
    def __init__(self) -> None:
        self.session = requests.Session()
        self.session.headers.update({"User-Agent": settings.user_agent})

    def get(self, params: dict[str, Any]) -> requests.Response:
        merged = dict(params)
        merged.setdefault("v", settings.api_version)
        response = self.session.get(
            settings.api_base_url,
            params=merged,
            timeout=settings.request_timeout_seconds,
        )
        state = extract_rate_limit_state(response)
        if response.status_code == 429:
            respectful_sleep_if_needed(state)
            response = self.session.get(
                settings.api_base_url,
                params=merged,
                timeout=settings.request_timeout_seconds,
            )
        if response.status_code >= 400:
            raise NationStatesAPIError(
                f"NationStates API request failed with status {response.status_code}: {response.text[:300]}"
            )
        return response
