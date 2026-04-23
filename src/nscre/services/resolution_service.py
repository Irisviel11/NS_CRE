from __future__ import annotations

from typing import Any

from nscre.config import settings
from nscre.domain.normalization import normalize_profile
from nscre.domain.resolver import resolve_conflict
from nscre.domain.scenario_loader import load_actions, load_events, load_scenarios
from nscre.services.nation_profile_service import NationProfileService
from nscre.utils.files import read_json


class ResolutionService:
    def __init__(self, nation_profile_service: NationProfileService | None = None) -> None:
        self.nation_profile_service = nation_profile_service or NationProfileService()
        self.scenarios = load_scenarios()
        self.actions = load_actions()
        self.events = load_events()
        self.world_baselines = read_json(settings.baselines_path)
        self.region_baselines = read_json(settings.region_baselines_path)

    @property
    def baselines(self) -> dict[str, Any]:
        return {
            "world": self.world_baselines,
            "regions": self.region_baselines,
        }

    def resolve(self, nation_a_name: str, nation_b_name: str, scenario_name: str, seed: int) -> dict[str, Any]:
        raw_a = self.nation_profile_service.fetch(nation_a_name)
        raw_b = self.nation_profile_service.fetch(nation_b_name)
        latent_a = normalize_profile(raw_a, self.baselines)
        latent_b = normalize_profile(raw_b, self.baselines)
        scenario_payload = self.scenarios[scenario_name]
        result = resolve_conflict(
            nation_a=latent_a,
            nation_b=latent_b,
            scenario_name=scenario_name,
            scenario_payload=scenario_payload,
            actions_config=self.actions,
            event_deck=self.events,
            turns=scenario_payload.get("turns", settings.default_turns),
            seed=seed,
        )
        return {
            "raw_a": raw_a,
            "raw_b": raw_b,
            "result": result,
        }
