from __future__ import annotations

from pathlib import Path
import gzip
from xml.etree import ElementTree as ET
from typing import Iterator


def iter_nation_elements(gzip_xml_path: Path) -> Iterator[ET.Element]:
    with gzip.open(gzip_xml_path, "rb") as handle:
        context = ET.iterparse(handle, events=("end",))
        for event, elem in context:
            if elem.tag == "NATION":
                yield elem
                elem.clear()
