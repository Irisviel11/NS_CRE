from __future__ import annotations

from typing import Any

from nscre.domain.models import NationLatentScores, SharedState


def apply_action(action_payload: dict[str, Any], actor: NationLatentScores, opponent: NationLatentScores, shared: SharedState) -> list[str]:
    notes: list[str] = []
    effects = action_payload.get("effects", {})

    shared.escalation = _bounded(shared.escalation + effects.get("escalation", 0))
    shared.fog_of_war = _bounded(shared.fog_of_war + effects.get("fog_of_war", 0))
    shared.civilian_pressure = _bounded(shared.civilian_pressure + effects.get("civilian_pressure", 0))
    shared.global_alarm = _bounded(shared.global_alarm + effects.get("global_alarm", 0))

    actor.domestic_stability = _bounded(actor.domestic_stability + effects.get("actor_domestic_stability", 0))
    actor.international_support = _bounded(actor.international_support + effects.get("actor_international_support", 0))
    actor.mobilization_capacity = _bounded(actor.mobilization_capacity + effects.get("actor_mobilization_capacity", 0))
    actor.economic_resilience = _bounded(actor.economic_resilience + effects.get("actor_economic_resilience", 0))

    opponent.domestic_stability = _bounded(opponent.domestic_stability + effects.get("opponent_domestic_stability", 0))
    opponent.international_support = _bounded(opponent.international_support + effects.get("opponent_international_support", 0))
    opponent.economic_resilience = _bounded(opponent.economic_resilience + effects.get("opponent_economic_resilience", 0))

    negotiation_effect = effects.get("negotiation_window")
    if negotiation_effect is not None:
        shared.negotiation_window = bool(negotiation_effect)
        notes.append("Negotiation window state changed.")

    return notes


def _bounded(value: float, lower: float = 0.0, upper: float = 100.0) -> float:
    return max(lower, min(upper, value))
