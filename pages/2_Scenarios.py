from __future__ import annotations

import streamlit as st

from nscre.ui.theme import apply_page_config
from nscre.ui.css import inject_global_styles
from nscre.ui.components import render_sidebar, render_hero
from nscre.domain.scenario_loader import load_scenarios

apply_page_config("Scenarios")
inject_global_styles()
render_sidebar()
render_hero(
    "Scenario syllabus",
    "Each scenario modifies the starting crisis state and biases the event deck without pretending to model literal battlefield geometry.",
    badge="Catalog",
)

scenarios = load_scenarios()
for name, payload in scenarios.items():
    with st.container(border=True):
        st.subheader(name)
        st.write(payload["description"])
        state = payload["initial_state"]
        st.markdown(
            f"**Initial state:** escalation {state['escalation']}, fog of war {state['fog_of_war']}, "
            f"civilian pressure {state['civilian_pressure']}, global alarm {state['global_alarm']}, "
            f"negotiation window = {state['negotiation_window']}"
        )
        st.caption("Event bias: " + ", ".join(payload.get("event_bias", [])))
