from __future__ import annotations

import hashlib


def deterministic_token(nation_name: str, salt: str) -> str:
    value = f"{nation_name.lower().strip()}::{salt}".encode("utf-8")
    return hashlib.sha256(value).hexdigest()
