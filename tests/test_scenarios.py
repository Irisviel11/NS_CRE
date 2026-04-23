from nscre.domain.scenario_loader import load_scenarios


def test_scenarios_load():
    scenarios = load_scenarios()
    assert "Border Clash" in scenarios
