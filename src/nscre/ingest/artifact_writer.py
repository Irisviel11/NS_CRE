from __future__ import annotations

from pathlib import Path
from nscre.utils.files import write_json


def write_baseline_artifacts(world_path: Path, region_path: Path, metadata_path: Path, payload: dict) -> None:
    write_json(world_path, payload.get("world", {}))
    write_json(region_path, payload.get("regions", {}))
    write_json(metadata_path, payload.get("metadata", {}))
