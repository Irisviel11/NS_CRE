from __future__ import annotations

from nscre.domain.models import NationLatentScores, SharedState


def score_nation(profile: NationLatentScores, shared: SharedState) -> float:
    return round(
        profile.domestic_stability
        + 0.90 * profile.economic_resilience
        + 0.80 * profile.international_support
        + 0.75 * profile.mobilization_capacity
        - 0.60 * shared.escalation
        - 0.45 * shared.civilian_pressure,
        2,
    )


def classify_outcome(shared: SharedState, score_gap: float, nation_a: NationLatentScores, nation_b: NationLatentScores) -> str:
    if nation_a.domestic_stability <= 8 or nation_b.domestic_stability <= 8:
        return "Internal destabilization"
    if shared.escalation <= 15 and shared.negotiation_window:
        return "Peaceful settlement"
    if shared.escalation <= 35 and shared.negotiation_window:
        return "Negotiated deterrence"
    if 35 < shared.escalation < 65:
        return "Frozen crisis"
    if shared.escalation >= 65 and abs(score_gap) < 12:
        return "Pyrrhic edge"
    if shared.escalation >= 65:
        return "Limited conflict"
    return "Diplomatic defeat"


def confidence_band(score_gap: float) -> str:
    absolute = abs(score_gap)
    if absolute < 8:
        return "Low"
    if absolute < 18:
        return "Moderate"
    return "High"
