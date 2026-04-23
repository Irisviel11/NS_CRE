from __future__ import annotations

from functools import lru_cache
from typing import Any

from nscre.api.client import NationStatesClient
from nscre.api.parsers import parse_xml, xml_to_flat_dict
from nscre.utils.text import slugify_nation_name

PUBLIC_SHARDS = [
    "name",
    "fullname",
    "population",
    "gdp",
    "income",
    "publicsector",
    "influence",
    "region",
    "category",
    "majorindustry",
    "govtpriority",
    "tax",
    "freedom",
    "leader",
    "currency",
    "capital",
    "religion",
    "wa",
]


class NationAPI:
    def __init__(self, client: NationStatesClient | None = None) -> None:
        self.client = client or NationStatesClient()

    @lru_cache(maxsize=256)
    def get_nation_public_profile(self, nation_name: str) -> dict[str, Any]:
        params = {
            "nation": slugify_nation_name(nation_name),
            "q": "+".join(PUBLIC_SHARDS),
        }
        response = self.client.get(params)
        root = parse_xml(response.text)
        return xml_to_flat_dict(root)
