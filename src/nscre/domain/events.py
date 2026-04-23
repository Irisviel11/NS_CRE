from __future__ import annotations

import random
from typing import Any

from nscre.domain.models import SharedState, NationLatentScores


def choose_event(event_deck: dict[str, Any], scenario_event_bias: list[str], rng: random.Random) -> dict[str, Any]:
    names = scenario_event_bias or list(event_deck.keys())
    chosen = rng.choice(names)
    payload = dict(event_deck[chosen])
    payload["name"] = chosen
    return payload


def apply_event(event_payload: dict[str, Any], nation_a: NationLatentScores, nation_b: NationLatentScores, shared: SharedState) -> list[str]:
    notes: list[str] = []
    shared.escalation = _bounded(shared.escalation + event_payload.get("escalation", 0))
    shared.fog_of_war = _bounded(shared.fog_of_war + event_payload.get("fog_of_war", 0))
    shared.civilian_pressure = _bounded(shared.civilian_pressure + event_payload.get("civilian_pressure", 0))
    shared.global_alarm = _bounded(shared.global_alarm + event_payload.get("global_alarm", 0))

    if "negotiation_window" in event_payload:
        shared.negotiation_window = bool(event_payload["negotiation_window"])
    if "nation_a_domestic_stability" in event_payload:
        nation_a.domestic_stability = _bounded(nation_a.domestic_stability + event_payload["nation_a_domestic_stability"])
    if "nation_b_domestic_stability" in event_payload:
        nation_b.domestic_stability = _bounded(nation_b.domestic_stability + event_payload["nation_b_domestic_stability"])

    description = event_payload.get("description")
    if description:
        notes.append(description)
    return notes


def _bounded(value: float, lower: float = 0.0, upper: float = 100.0) -> float:
    return max(lower, min(upper, value))
