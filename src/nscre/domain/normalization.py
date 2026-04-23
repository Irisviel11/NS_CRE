from __future__ import annotations

from typing import Any

from nscre.domain.models import NationRawProfile, NationLatentScores
from nscre.domain.plateau import billion_soft_cap, bounded_log_score, influence_to_score


def _region_reference(profile: NationRawProfile, baselines: dict[str, Any]) -> dict[str, float]:
    world = baselines["world"]
    regions = baselines.get("regions", {})
    return regions.get(profile.region, world)


def normalize_profile(profile: NationRawProfile, baselines: dict[str, Any]) -> NationLatentScores:
    ref = _region_reference(profile, baselines)
    pop_adjusted = billion_soft_cap(profile.population)

    mobilization = (
        0.40 * bounded_log_score(pop_adjusted, ref["population_median"]) +
        0.35 * bounded_log_score(profile.gdp, ref["gdp_median"]) +
        0.25 * bounded_log_score(profile.publicsector + 1, ref["public_sector_median"] + 1)
    )

    economic = (
        0.45 * bounded_log_score(profile.gdp, ref["gdp_median"]) +
        0.35 * bounded_log_score(profile.income, ref["income_median"]) +
        0.20 * max(0.0, 100 - abs(profile.tax - 35) * 1.2)
    )

    stability = (
        0.35 * max(0.0, 100 - abs(profile.publicsector - 40) * 1.3) +
        0.25 * max(0.0, 100 - abs(profile.tax - 30) * 1.1) +
        0.20 * (65 if profile.wa == "1" else 52) +
        0.20 * (75 if "democracy" in profile.category.lower() else 55)
    )

    support = (
        0.60 * influence_to_score(profile.influence_score) +
        0.25 * (70 if profile.wa == "1" else 45) +
        0.15 * (70 if "world assembly" in profile.category.lower() else 55)
    )

    intelligence = 55 + (10 if profile.wa == "1" else 0) + (8 if profile.influence_score >= 5 else 0)
    intelligence += 6 if "capitalist" in profile.category.lower() or "social" in profile.category.lower() else 0
    intelligence = max(35.0, min(95.0, float(intelligence)))

    ai_reliance = 58 + (8 if profile.gdp > ref["gdp_median"] else 0) + (6 if profile.income > ref["income_median"] else 0)
    ai_reliance = max(25.0, min(92.0, float(ai_reliance)))

    risk_tolerance = 48 + (12 if "psychotic" in profile.category.lower() else 0) + (8 if profile.tax < 20 else 0)
    risk_tolerance += 6 if "authoritarian" in profile.category.lower() else 0
    risk_tolerance = max(20.0, min(90.0, float(risk_tolerance)))

    diagnostics = {
        "population_adjusted": pop_adjusted,
        "regional_reference": ref,
        "source_majorindustry": profile.majorindustry,
        "source_category": profile.category,
    }

    return NationLatentScores(
        name=profile.name,
        mobilization_capacity=round(mobilization, 2),
        economic_resilience=round(economic, 2),
        domestic_stability=round(stability, 2),
        international_support=round(support, 2),
        intelligence_confidence=round(intelligence, 2),
        ai_reliance=round(ai_reliance, 2),
        risk_tolerance=round(risk_tolerance, 2),
        diagnostics=diagnostics,
    )
