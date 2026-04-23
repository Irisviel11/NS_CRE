from __future__ import annotations

import pandas as pd
import plotly.express as px
import streamlit as st

from nscre.constants import OUTCOME_COLORS
from nscre.domain.models import ResolutionResult


def render_timeline_chart(result: ResolutionResult) -> None:
    rows = []
    for turn in result.turn_logs:
        rows.append({"Turn": turn.turn_number, "Metric": "Escalation", "Value": turn.escalation})
        rows.append({"Turn": turn.turn_number, "Metric": "Fog of war", "Value": turn.fog_of_war})
        rows.append({"Turn": turn.turn_number, "Metric": "Civilian pressure", "Value": turn.civilian_pressure})
        rows.append({"Turn": turn.turn_number, "Metric": "Global alarm", "Value": turn.global_alarm})
    df = pd.DataFrame(rows)
    fig = px.line(df, x="Turn", y="Value", color="Metric", markers=True)
    fig.update_layout(height=380, margin=dict(l=10, r=10, t=20, b=10))
    st.plotly_chart(fig, use_container_width=True)


def render_score_comparison(result: ResolutionResult) -> None:
    df = pd.DataFrame(
        [
            {"Nation": result.nation_a.name, "Score": result.final_scores[result.nation_a.name]},
            {"Nation": result.nation_b.name, "Score": result.final_scores[result.nation_b.name]},
        ]
    )
    color_map = {
        result.nation_a.name: "#003087",
        result.nation_b.name: "#006699",
    }
    fig = px.bar(df, x="Nation", y="Score", color="Nation", color_discrete_map=color_map)
    fig.update_layout(height=320, showlegend=False, margin=dict(l=10, r=10, t=20, b=10))
    st.plotly_chart(fig, use_container_width=True)


def render_outcome_banner(result: ResolutionResult) -> None:
    color = OUTCOME_COLORS.get(result.outcome, "#003087")
    st.markdown(
        f"""
        <div style="background:{color}; color:white; border-radius:18px; padding: 1rem 1.15rem; margin-bottom: 1rem;">
            <div style="font-size:.85rem; opacity:.9; font-weight:700; text-transform:uppercase; letter-spacing:.06em;">Outcome</div>
            <div style="font-size:1.5rem; font-weight:800; margin:.2rem 0;">{result.outcome}</div>
            <div style="font-size:1rem; opacity:.96;">Winner: {result.winner} · Confidence: {result.confidence} · Seed: {result.seed}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
