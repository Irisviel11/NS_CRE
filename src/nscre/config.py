from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import os


ROOT_DIR = Path(__file__).resolve().parents[2]
ASSETS_DIR = ROOT_DIR / "assets"
DATA_DIR = ROOT_DIR / "data"
STATIC_DATA_DIR = DATA_DIR / "static"
GENERATED_DATA_DIR = DATA_DIR / "generated"


@dataclass(frozen=True)
class Settings:
    app_name: str = "NationStates™ Conflict Resolution Engine"
    app_tagline: str = "Abstract adjudication for fictional interstate crises"
    api_base_url: str = os.getenv(
        "NS_API_BASE_URL",
        "https://www.nationstates.net/cgi-bin/api.cgi",
    )
    api_version: str = os.getenv("NS_API_VERSION", "12")
    user_agent: str = os.getenv(
        "NS_USER_AGENT",
        "NationStates Conflict Resolution Engine/0.1 (replace-with-your-email-or-site)",
    )
    request_timeout_seconds: int = int(os.getenv("NS_REQUEST_TIMEOUT_SECONDS", "20"))
    live_cache_ttl_seconds: int = int(os.getenv("NS_LIVE_CACHE_TTL_SECONDS", "900"))
    default_turns: int = int(os.getenv("NS_DEFAULT_TURNS", "10"))
    logo_path: str = str(ASSETS_DIR / "logo_NS.png")
    favicon_path: str = str(ASSETS_DIR / "favicon.png")
    baselines_path: str = str(GENERATED_DATA_DIR / "world_baselines.json")
    region_baselines_path: str = str(GENERATED_DATA_DIR / "region_baselines.json")
    metadata_path: str = str(GENERATED_DATA_DIR / "metadata.json")


settings = Settings()
