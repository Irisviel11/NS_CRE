from __future__ import annotations

import streamlit as st

from nscre.ui.theme import apply_page_config
from nscre.ui.css import inject_global_styles
from nscre.ui.components import render_sidebar, render_hero, info_card

apply_page_config("NationStates Conflict Resolution Engine")
inject_global_styles()
render_sidebar()

render_hero(
    "NationStates™ Conflict Resolution Engine",
    "A disciplined, abstract adjudication engine for fictional crises between two NationStates nations.",
    badge="Operational Plan",
)

left, right, third = st.columns(3)
with left:
    info_card("Live data", "Pulls public nation data in one shot, then converts it into capped internal conflict levers.")
with right:
    info_card("Scenario engine", "Runs turn-based crisis logic built around escalation, deterrence, misperception, and negotiation.")
with third:
    info_card("Deployable", "Structured for GitHub + Streamlit deployment, with daily-refreshable baselines and clean app pages.")

st.markdown("### What you can do here")
st.markdown(
    "Resolve conflicts, inspect scenarios, read the model logic, verify nation ownership, and inspect baseline refresh status. "
    "Use the sidebar or the multipage navigation on the left to enter the resolver."
)

st.markdown("### Design discipline")
st.markdown(
    "This engine does **not** pretend to simulate literal battlefield operations. It models political strain, mobilization posture, "
    "diplomatic pressure, fog of war, and negotiated or coercive outcomes."
)

st.info(
    "Tip: open **Resolve Conflict** in the left navigation to run the engine."
)
