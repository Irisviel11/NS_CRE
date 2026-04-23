from __future__ import annotations

from nscre.domain.models import NationLatentScores, SharedState


def build_narrative(
    nation_a: NationLatentScores,
    nation_b: NationLatentScores,
    outcome: str,
    winner: str,
    shared: SharedState,
    scenario_name: str,
) -> str:
    lead_clause = (
        f"In the {scenario_name} scenario, the crisis between {nation_a.name} and {nation_b.name} "
        f"settled into a {outcome.lower()}."
    )

    if winner == "Draw":
        balance_clause = (
            " Neither side achieved a decisive edge; the confrontation remained bounded by political cost, "
            "international alarm, and mutual uncertainty."
        )
    else:
        balance_clause = (
            f" {winner} emerged with the stronger abstract position, largely because its combined resilience, "
            "mobilization posture, and diplomatic cushion held up better under pressure."
        )

    cost_clause = (
        f" Final escalation closed at {shared.escalation:.1f}/100, with civilian pressure at {shared.civilian_pressure:.1f} "
        f"and global alarm at {shared.global_alarm:.1f}."
    )

    caution_clause = (
        " This engine models crisis behavior, deterrence, and internal strain—not literal battlefield mechanics."
    )

    return lead_clause + balance_clause + cost_clause + caution_clause
