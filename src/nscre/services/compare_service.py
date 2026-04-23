from __future__ import annotations

from nscre.domain.models import NationLatentScores


def compare_scores(nation_a: NationLatentScores, nation_b: NationLatentScores) -> dict[str, str]:
    comparison = {}
    for attribute in [
        "mobilization_capacity",
        "economic_resilience",
        "domestic_stability",
        "international_support",
        "intelligence_confidence",
        "ai_reliance",
        "risk_tolerance",
    ]:
        value_a = getattr(nation_a, attribute)
        value_b = getattr(nation_b, attribute)
        if abs(value_a - value_b) < 3:
            comparison[attribute] = "Even"
        else:
            comparison[attribute] = nation_a.name if value_a > value_b else nation_b.name
    return comparison
