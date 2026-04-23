from __future__ import annotations

from nscre.api.world import WorldAPI
from nscre.config import settings
from nscre.utils.files import read_json


class StatusService:
    def __init__(self, world_api: WorldAPI | None = None) -> None:
        self.world_api = world_api or WorldAPI()

    def get_metadata(self) -> dict:
        return read_json(settings.metadata_path)

    def get_world_summary(self) -> dict:
        return self.world_api.get_world_summary()
