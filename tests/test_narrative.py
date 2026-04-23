from nscre.domain.models import NationLatentScores, SharedState
from nscre.domain.narrative import build_narrative


def test_narrative_contains_outcome():
    a = NationLatentScores("A", 60, 55, 58, 52, 63, 61, 48)
    b = NationLatentScores("B", 58, 57, 55, 54, 60, 59, 52)
    shared = SharedState(25, 30, 20, 22, True)
    narrative = build_narrative(a, b, "Frozen crisis", "Draw", shared, "Border Clash")
    assert "Frozen crisis".lower() in narrative.lower()
