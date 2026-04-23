from __future__ import annotations

import re


def slugify_nation_name(name: str) -> str:
    return re.sub(r"\s+", "_", name.strip().lower())


def title_case_nation_name(name: str) -> str:
    return " ".join(part.capitalize() for part in name.replace("_", " ").split())


def coerce_float(text: str | None, default: float = 0.0) -> float:
    if text is None:
        return default
    cleaned = re.sub(r"[^0-9.\-]", "", text)
    if cleaned in {"", ".", "-", "-."}:
        return default
    try:
        return float(cleaned)
    except ValueError:
        return default
