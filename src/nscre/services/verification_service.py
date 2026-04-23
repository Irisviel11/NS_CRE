from __future__ import annotations

import os

from nscre.api.verify import VerificationAPI
from nscre.utils.hashing import deterministic_token


class VerificationService:
    def __init__(self, api: VerificationAPI | None = None) -> None:
        self.api = api or VerificationAPI()
        self.salt = os.getenv("VERIFY_TOKEN_SALT", "replace-me")

    def make_site_token(self, nation_name: str) -> str:
        return deterministic_token(nation_name, self.salt)

    def verify(self, nation_name: str, checksum: str) -> dict:
        token = self.make_site_token(nation_name)
        return self.api.verify_nation(nation_name, checksum, token=token)
