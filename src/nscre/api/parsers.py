from __future__ import annotations

from xml.etree import ElementTree as ET
from typing import Any


def parse_xml(text: str) -> ET.Element:
    return ET.fromstring(text)


def xml_child_text(root: ET.Element, tag: str, default: str = "") -> str:
    element = root.find(tag.upper()) or root.find(tag.lower())
    if element is None or element.text is None:
        return default
    return element.text.strip()


def xml_to_flat_dict(root: ET.Element) -> dict[str, Any]:
    payload: dict[str, Any] = {}
    for child in root:
        if len(child) == 0:
            payload[child.tag.lower()] = (child.text or "").strip()
        else:
            payload[child.tag.lower()] = {gc.tag.lower(): (gc.text or "").strip() for gc in child}
    return payload
