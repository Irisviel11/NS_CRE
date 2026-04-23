from __future__ import annotations

from collections import defaultdict
from statistics import median
from typing import Any

from nscre.utils.text import coerce_float


def _safe_median(values: list[float], default: float) -> float:
    return float(median(values)) if values else default


def build_baselines(sample_records: list[dict[str, Any]]) -> dict[str, Any]:
    population_values: list[float] = []
    gdp_values: list[float] = []
    income_values: list[float] = []
    public_sector_values: list[float] = []
    influence_values: list[float] = []
    region_buckets: dict[str, dict[str, list[float]]] = defaultdict(lambda: defaultdict(list))

    for record in sample_records:
        pop = coerce_float(str(record.get("population", 0)))
        gdp = coerce_float(str(record.get("gdp", 0)))
        income = coerce_float(str(record.get("income", 0)))
        public_sector = coerce_float(str(record.get("publicsector", 0)))
        influence = coerce_float(str(record.get("influence_score", 0)))
        region = str(record.get("region", "Unknown")).strip() or "Unknown"

        population_values.append(pop)
        gdp_values.append(gdp)
        income_values.append(income)
        public_sector_values.append(public_sector)
        influence_values.append(influence)

        region_buckets[region]["population"].append(pop)
        region_buckets[region]["gdp"].append(gdp)
        region_buckets[region]["income"].append(income)
        region_buckets[region]["publicsector"].append(public_sector)
        region_buckets[region]["influence_score"].append(influence)

    world = {
        "population_median": _safe_median(population_values, 500),
        "gdp_median": _safe_median(gdp_values, 15000),
        "income_median": _safe_median(income_values, 30000),
        "public_sector_median": _safe_median(public_sector_values, 45),
        "influence_median": _safe_median(influence_values, 5),
    }

    regions = {}
    for region, bucket in region_buckets.items():
        regions[region] = {
            "population_median": _safe_median(bucket["population"], world["population_median"]),
            "gdp_median": _safe_median(bucket["gdp"], world["gdp_median"]),
            "income_median": _safe_median(bucket["income"], world["income_median"]),
            "public_sector_median": _safe_median(bucket["publicsector"], world["public_sector_median"]),
            "influence_median": _safe_median(bucket["influence_score"], world["influence_median"]),
        }
    return {"world": world, "regions": regions}
