from __future__ import annotations

from typing import Any

from nscre.api.nation import NationAPI
from nscre.domain.models import NationRawProfile
from nscre.utils.text import coerce_float, title_case_nation_name


INFLUENCE_MAP = {
    "Unproven": 1,
    "Hatchling": 2,
    "Outsider": 3,
    "Vassal": 4,
    "Insider": 5,
    "Powerbroker": 6,
    "Power": 7,
    "Superpower": 8,
    "Dominating": 9,
    "Legendary": 10,
}


class NationProfileService:
    def __init__(self, api: NationAPI | None = None) -> None:
        self.api = api or NationAPI()

    def fetch(self, nation_name: str) -> NationRawProfile:
        payload = self.api.get_nation_public_profile(nation_name)
        influence_label = payload.get("influence", "Unproven")
        return NationRawProfile(
            name=title_case_nation_name(payload.get("name", nation_name)),
            fullname=payload.get("fullname", ""),
            region=payload.get("region", "Unknown"),
            category=payload.get("category", "Unknown"),
            leader=payload.get("leader", ""),
            capital=payload.get("capital", ""),
            religion=payload.get("religion", ""),
            currency=payload.get("currency", ""),
            majorindustry=payload.get("majorindustry", ""),
            govtpriority=payload.get("govtpriority", ""),
            freedom=payload.get("freedom", ""),
            wa=payload.get("wa", "0"),
            population=coerce_float(payload.get("population")),
            gdp=coerce_float(payload.get("gdp")),
            income=coerce_float(payload.get("income")),
            publicsector=coerce_float(payload.get("publicsector")),
            tax=coerce_float(payload.get("tax")),
            influence_score=float(INFLUENCE_MAP.get(influence_label, 2)),
            raw=payload,
        )
