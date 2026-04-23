from __future__ import annotations

from functools import lru_cache
from typing import Any

from nscre.api.client import NationStatesClient
from nscre.api.parsers import parse_xml, xml_to_flat_dict
from nscre.utils.text import slugify_nation_name


class RegionAPI:
    def __init__(self, client: NationStatesClient | None = None) -> None:
        self.client = client or NationStatesClient()

    @lru_cache(maxsize=128)
    def get_region_summary(self, region_name: str) -> dict[str, Any]:
        params = {
            "region": slugify_nation_name(region_name),
            "q": "name+numnations+delegate+delegatevotes+power+tags",
        }
        response = self.client.get(params)
        root = parse_xml(response.text)
        return xml_to_flat_dict(root)
