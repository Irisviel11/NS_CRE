from nscre.domain.models import NationLatentScores
from nscre.domain.resolver import resolve_conflict


def test_resolver_runs():
    nation_a = NationLatentScores("A", 60, 55, 58, 52, 63, 61, 48)
    nation_b = NationLatentScores("B", 58, 57, 55, 54, 60, 59, 52)
    scenario = {
        "initial_state": {
            "escalation": 20,
            "fog_of_war": 25,
            "civilian_pressure": 18,
            "global_alarm": 22,
            "negotiation_window": True,
        },
        "nation_modifiers": {},
        "event_bias": ["border_incident"],
        "turns": 4,
    }
    actions = {
        "hold_position": {"effects": {"escalation": -1}},
        "seek_negotiation": {"effects": {"escalation": -2, "negotiation_window": True}},
        "conduct_information_campaign": {"effects": {"fog_of_war": 1}},
        "apply_economic_pressure": {"effects": {"opponent_economic_resilience": -1}},
        "issue_deterrent_warning": {"effects": {"global_alarm": 1, "escalation": 1}},
        "mobilize_forces": {"effects": {"actor_mobilization_capacity": 1, "escalation": 2}},
        "limited_covert_pressure": {"effects": {"fog_of_war": 2, "escalation": 2}},
    }
    events = {"border_incident": {"description": "Border incident", "escalation": 1}}
    result = resolve_conflict(nation_a, nation_b, "Border Clash", scenario, actions, events, 4, 123)
    assert result.outcome
    assert len(result.turn_logs) >= 1
