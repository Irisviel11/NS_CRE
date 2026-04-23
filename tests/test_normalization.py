from nscre.domain.models import NationRawProfile
from nscre.domain.normalization import normalize_profile


def test_normalization_returns_scores():
    baselines = {
        "world": {
            "population_median": 500,
            "gdp_median": 15000,
            "income_median": 30000,
            "public_sector_median": 45,
            "influence_median": 5,
        },
        "regions": {},
    }
    profile = NationRawProfile(name="Testlandia", population=400, gdp=12000, income=25000, publicsector=43, tax=28, influence_score=4)
    latent = normalize_profile(profile, baselines)
    assert 0 <= latent.mobilization_capacity <= 100
    assert 0 <= latent.economic_resilience <= 100
