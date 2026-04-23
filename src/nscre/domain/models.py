from __future__ import annotations

from dataclasses import dataclass, field, asdict
from typing import Any


@dataclass
class NationRawProfile:
    name: str
    fullname: str = ""
    region: str = "Unknown"
    category: str = "Unknown"
    leader: str = ""
    capital: str = ""
    religion: str = ""
    currency: str = ""
    majorindustry: str = ""
    govtpriority: str = ""
    freedom: str = ""
    wa: str = "0"
    population: float = 0.0
    gdp: float = 0.0
    income: float = 0.0
    publicsector: float = 0.0
    tax: float = 0.0
    influence_score: float = 0.0
    raw: dict[str, Any] = field(default_factory=dict)


@dataclass
class NationLatentScores:
    name: str
    mobilization_capacity: float
    economic_resilience: float
    domestic_stability: float
    international_support: float
    intelligence_confidence: float
    ai_reliance: float
    risk_tolerance: float
    diagnostics: dict[str, Any] = field(default_factory=dict)


@dataclass
class SharedState:
    escalation: float
    fog_of_war: float
    civilian_pressure: float
    global_alarm: float
    negotiation_window: bool


@dataclass
class TurnLog:
    turn_number: int
    event_name: str
    nation_a_action: str
    nation_b_action: str
    escalation: float
    fog_of_war: float
    civilian_pressure: float
    global_alarm: float
    negotiation_window: bool
    notes: list[str] = field(default_factory=list)


@dataclass
class ResolutionResult:
    nation_a: NationLatentScores
    nation_b: NationLatentScores
    outcome: str
    confidence: str
    winner: str
    final_scores: dict[str, float]
    shared_state: SharedState
    turn_logs: list[TurnLog]
    narrative: str
    scenario_name: str
    seed: int

    def to_dict(self) -> dict[str, Any]:
        return {
            "nation_a": asdict(self.nation_a),
            "nation_b": asdict(self.nation_b),
            "outcome": self.outcome,
            "confidence": self.confidence,
            "winner": self.winner,
            "final_scores": self.final_scores,
            "shared_state": asdict(self.shared_state),
            "turn_logs": [asdict(turn) for turn in self.turn_logs],
            "narrative": self.narrative,
            "scenario_name": self.scenario_name,
            "seed": self.seed,
        }
