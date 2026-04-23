from __future__ import annotations

import copy
import random
from typing import Any

from nscre.domain.models import NationLatentScores, ResolutionResult, SharedState, TurnLog
from nscre.domain.events import choose_event, apply_event
from nscre.domain.decision_rules import choose_action
from nscre.domain.actions import apply_action
from nscre.domain.scorer import score_nation, classify_outcome, confidence_band
from nscre.domain.narrative import build_narrative


def resolve_conflict(
    nation_a: NationLatentScores,
    nation_b: NationLatentScores,
    scenario_name: str,
    scenario_payload: dict[str, Any],
    actions_config: dict[str, Any],
    event_deck: dict[str, Any],
    turns: int,
    seed: int,
) -> ResolutionResult:
    rng = random.Random(seed)
    actor_a = copy.deepcopy(nation_a)
    actor_b = copy.deepcopy(nation_b)

    starting = scenario_payload["initial_state"]
    shared = SharedState(
        escalation=float(starting["escalation"]),
        fog_of_war=float(starting["fog_of_war"]),
        civilian_pressure=float(starting["civilian_pressure"]),
        global_alarm=float(starting["global_alarm"]),
        negotiation_window=bool(starting["negotiation_window"]),
    )

    modifier = scenario_payload.get("nation_modifiers", {})
    _apply_scenario_modifiers(actor_a, modifier)
    _apply_scenario_modifiers(actor_b, modifier)

    turn_logs: list[TurnLog] = []

    for turn in range(1, turns + 1):
        notes: list[str] = []
        event_payload = choose_event(event_deck, scenario_payload.get("event_bias", []), rng)
        notes.extend(apply_event(event_payload, actor_a, actor_b, shared))

        action_a = choose_action(actor_a, actor_b, shared, actions_config, rng)
        action_b = choose_action(actor_b, actor_a, shared, actions_config, rng)

        notes.extend(apply_action(actions_config[action_a], actor_a, actor_b, shared))
        notes.extend(apply_action(actions_config[action_b], actor_b, actor_a, shared))

        if actor_a.ai_reliance - actor_a.intelligence_confidence > 10 and rng.random() < 0.18:
            shared.escalation = min(100.0, shared.escalation + 4)
            notes.append(f"{actor_a.name} over-trusted machine analysis and reacted too sharply.")
        if actor_b.ai_reliance - actor_b.intelligence_confidence > 10 and rng.random() < 0.18:
            shared.escalation = min(100.0, shared.escalation + 4)
            notes.append(f"{actor_b.name} over-trusted machine analysis and reacted too sharply.")

        turn_logs.append(
            TurnLog(
                turn_number=turn,
                event_name=event_payload["name"],
                nation_a_action=action_a,
                nation_b_action=action_b,
                escalation=round(shared.escalation, 2),
                fog_of_war=round(shared.fog_of_war, 2),
                civilian_pressure=round(shared.civilian_pressure, 2),
                global_alarm=round(shared.global_alarm, 2),
                negotiation_window=shared.negotiation_window,
                notes=notes,
            )
        )

        if actor_a.domestic_stability <= 8 or actor_b.domestic_stability <= 8:
            break
        if shared.escalation <= 12 and shared.negotiation_window and turn >= 4:
            break

    score_a = score_nation(actor_a, shared)
    score_b = score_nation(actor_b, shared)
    gap = score_a - score_b

    if abs(gap) < 4:
        winner = "Draw"
    else:
        winner = actor_a.name if gap > 0 else actor_b.name

    outcome = classify_outcome(shared, gap, actor_a, actor_b)
    confidence = confidence_band(gap)
    narrative = build_narrative(actor_a, actor_b, outcome, winner, shared, scenario_name)

    return ResolutionResult(
        nation_a=actor_a,
        nation_b=actor_b,
        outcome=outcome,
        confidence=confidence,
        winner=winner,
        final_scores={actor_a.name: score_a, actor_b.name: score_b},
        shared_state=shared,
        turn_logs=turn_logs,
        narrative=narrative,
        scenario_name=scenario_name,
        seed=seed,
    )


def _apply_scenario_modifiers(profile: NationLatentScores, modifier: dict[str, Any]) -> None:
    for attr, delta in modifier.items():
        if hasattr(profile, attr):
            setattr(profile, attr, max(0.0, min(100.0, getattr(profile, attr) + float(delta))))
