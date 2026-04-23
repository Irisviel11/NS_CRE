from __future__ import annotations

import math


def bounded_log_score(value: float, median: float, max_score: float = 100.0) -> float:
    value = max(value, 0.0)
    median = max(median, 1.0)
    scaled = math.log1p(value) / math.log1p(median * 8)
    return max(0.0, min(max_score, scaled * max_score))


def billion_soft_cap(population_millions: float) -> float:
    x = max(population_millions, 0.0)
    cap_anchor = 1000.0
    if x <= cap_anchor:
        return x
    return cap_anchor + ((x - cap_anchor) ** 0.55)


def influence_to_score(value: float) -> float:
    mapping = {
        0: 5,
        1: 15,
        2: 25,
        3: 40,
        4: 55,
        5: 65,
        6: 75,
        7: 85,
        8: 92,
        9: 96,
        10: 100,
    }
    rounded = int(max(0, min(10, round(value))))
    return float(mapping[rounded])
