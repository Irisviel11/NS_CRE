from __future__ import annotations

import gzip
import logging
from pathlib import Path
import requests

logger = logging.getLogger(__name__)

NATIONS_DUMP_URL = "https://www.nationstates.net/pages/nations.xml.gz"


def download_nations_dump(target_path: Path, user_agent: str, timeout: int = 60) -> Path:
    headers = {"User-Agent": user_agent}
    response = requests.get(NATIONS_DUMP_URL, headers=headers, timeout=timeout)
    response.raise_for_status()
    target_path.write_bytes(response.content)
    logger.info("Downloaded nations dump to %s", target_path)
    return target_path


def open_dump(path: Path):
    return gzip.open(path, "rt", encoding="utf-8", errors="ignore")
