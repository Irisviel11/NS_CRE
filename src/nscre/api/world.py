from __future__ import annotations

from typing import Any

from nscre.api.client import NationStatesClient
from nscre.api.parsers import parse_xml, xml_to_flat_dict


class WorldAPI:
    def __init__(self, client: NationStatesClient | None = None) -> None:
        self.client = client or NationStatesClient()

    def get_world_summary(self) -> dict[str, Any]:
        response = self.client.get({"q": "numnations+numregions+lasteventid"})
        root = parse_xml(response.text)
        return xml_to_flat_dict(root)
