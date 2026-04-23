from __future__ import annotations

from typing import Any

from nscre.api.client import NationStatesClient
from nscre.api.parsers import parse_xml, xml_to_flat_dict
from nscre.utils.text import slugify_nation_name


class VerificationAPI:
    def __init__(self, client: NationStatesClient | None = None) -> None:
        self.client = client or NationStatesClient()

    def verify_nation(self, nation_name: str, checksum: str, token: str | None = None) -> dict[str, Any]:
        params: dict[str, Any] = {
            "a": "verify",
            "nation": slugify_nation_name(nation_name),
            "checksum": checksum.strip(),
            "q": "name+region+category",
        }
        if token:
            params["token"] = token
        response = self.client.get(params)
        root = parse_xml(response.text)
        return xml_to_flat_dict(root)
