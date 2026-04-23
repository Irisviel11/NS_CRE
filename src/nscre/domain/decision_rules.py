from __future__ import annotations

import random
from typing import Any

from nscre.domain.models import NationLatentScores, SharedState


AGGRESSIVE = ["mobilize_forces", "limited_covert_pressure", "issue_deterrent_warning"]
CAUTIOUS = ["hold_position", "seek_negotiation", "conduct_information_campaign"]
BALANCED = ["apply_economic_pressure", "issue_deterrent_warning", "conduct_information_campaign"]


def choose_action(
    actor: NationLatentScores,
    opponent: NationLatentScores,
    shared: SharedState,
    actions_config: dict[str, Any],
    rng: random.Random,
) -> str:
    pressure_score = (
        0.40 * shared.escalation
        + 0.25 * opponent.mobilization_capacity
        + 0.20 * shared.fog_of_war
        - 0.15 * actor.domestic_stability
        - 0.15 * actor.intelligence_confidence
        + 0.20 * actor.risk_tolerance
    )

    if pressure_score < 20:
        pool = CAUTIOUS
    elif pressure_score < 38:
        pool = BALANCED
    else:
        pool = AGGRESSIVE

    if actor.ai_reliance - actor.intelligence_confidence > 12 and rng.random() < 0.35:
        aggressive_pool = [a for a in AGGRESSIVE if a in actions_config]
        if aggressive_pool:
            return rng.choice(aggressive_pool)

    valid_pool = [a for a in pool if a in actions_config]
    return rng.choice(valid_pool or list(actions_config.keys()))
