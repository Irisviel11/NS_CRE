from __future__ import annotations

import json
import streamlit as st
import pandas as pd

from nscre.ui.theme import apply_page_config
from nscre.ui.css import inject_global_styles
from nscre.ui.components import render_sidebar, render_hero, info_card
from nscre.ui.forms import resolution_inputs
from nscre.ui.charts import render_timeline_chart, render_score_comparison, render_outcome_banner
from nscre.services.resolution_service import ResolutionService

apply_page_config("Resolve Conflict")
inject_global_styles()
render_sidebar()
render_hero(
    "Resolve conflict",
    "Enter two nations, choose a crisis syllabus, and let the engine return a single-command abstract outcome.",
    badge="Resolver",
)

service = ResolutionService()
scenarios = list(service.scenarios.keys())
nation_a, nation_b, scenario_name, seed = resolution_inputs(scenarios)

col_a, col_b, col_c = st.columns(3)
with col_a:
    info_card("One click", "The engine fetches both nations, normalizes them, runs the crisis turns, and returns a readable outcome.")
with col_b:
    info_card("Soft plateau", "Population and GDP use diminishing returns, so ancient giant nations do not become immortal monsters.")
with col_c:
    info_card("Traceable", "You can inspect the turn log, final score profile, and export the result JSON.")

if st.button("Resolve", type="primary", use_container_width=True):
    with st.spinner("Contacting NationStates and running the engine..."):
        try:
            payload = service.resolve(nation_a, nation_b, scenario_name, seed)
        except Exception as exc:
            st.error(f"Engine run failed: {exc}")
        else:
            result = payload["result"]
            raw_a = payload["raw_a"]
            raw_b = payload["raw_b"]

            render_outcome_banner(result)
            st.markdown(result.narrative)

            col1, col2 = st.columns(2)
            with col1:
                st.markdown("#### Nation A profile")
                st.dataframe(pd.DataFrame([raw_a.raw]).T.rename(columns={0: raw_a.name}), use_container_width=True)
            with col2:
                st.markdown("#### Nation B profile")
                st.dataframe(pd.DataFrame([raw_b.raw]).T.rename(columns={0: raw_b.name}), use_container_width=True)

            tab1, tab2, tab3, tab4 = st.tabs(["Timeline", "Final scores", "Turn log", "Export"])
            with tab1:
                render_timeline_chart(result)
            with tab2:
                render_score_comparison(result)
                latent_df = pd.DataFrame(
                    [
                        result.nation_a.diagnostics | {
                            "name": result.nation_a.name,
                            "mobilization_capacity": result.nation_a.mobilization_capacity,
                            "economic_resilience": result.nation_a.economic_resilience,
                            "domestic_stability": result.nation_a.domestic_stability,
                            "international_support": result.nation_a.international_support,
                            "intelligence_confidence": result.nation_a.intelligence_confidence,
                            "ai_reliance": result.nation_a.ai_reliance,
                            "risk_tolerance": result.nation_a.risk_tolerance,
                        },
                        result.nation_b.diagnostics | {
                            "name": result.nation_b.name,
                            "mobilization_capacity": result.nation_b.mobilization_capacity,
                            "economic_resilience": result.nation_b.economic_resilience,
                            "domestic_stability": result.nation_b.domestic_stability,
                            "international_support": result.nation_b.international_support,
                            "intelligence_confidence": result.nation_b.intelligence_confidence,
                            "ai_reliance": result.nation_b.ai_reliance,
                            "risk_tolerance": result.nation_b.risk_tolerance,
                        },
                    ]
                )
                st.dataframe(latent_df, use_container_width=True)
            with tab3:
                turns_df = pd.DataFrame([{
                    "turn": t.turn_number,
                    "event": t.event_name,
                    "nation_a_action": t.nation_a_action,
                    "nation_b_action": t.nation_b_action,
                    "escalation": t.escalation,
                    "fog_of_war": t.fog_of_war,
                    "civilian_pressure": t.civilian_pressure,
                    "global_alarm": t.global_alarm,
                    "negotiation_window": t.negotiation_window,
                    "notes": " | ".join(t.notes),
                } for t in result.turn_logs])
                st.dataframe(turns_df, use_container_width=True)
            with tab4:
                st.download_button(
                    "Download result JSON",
                    data=json.dumps(result.to_dict(), indent=2),
                    file_name=f"nscre_{raw_a.name.replace(' ', '_').lower()}_vs_{raw_b.name.replace(' ', '_').lower()}.json",
                    mime="application/json",
                    use_container_width=True,
                )
                st.code(json.dumps(result.to_dict(), indent=2), language="json")
