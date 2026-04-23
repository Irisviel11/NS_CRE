from __future__ import annotations

import streamlit as st

from nscre.ui.theme import apply_page_config
from nscre.ui.css import inject_global_styles
from nscre.ui.components import render_sidebar, render_hero

apply_page_config("Methodology")
inject_global_styles()
render_sidebar()
render_hero(
    "Methodology",
    "Transparent by design: this engine is an abstract conflict adjudicator, not a real-world war calculator.",
    badge="Method",
)

st.markdown("### Core doctrine")
st.markdown(
    "The engine converts NationStates public profile data into capped internal scores: mobilization capacity, economic resilience, "
    "domestic stability, international support, intelligence confidence, AI reliance, and risk tolerance."
)

st.markdown("### Plateau logic")
st.markdown(
    "Population and GDP do **not** pass straight into the result. They are log-scaled and softly capped, so that the marginal advantage "
    "of sheer size declines after extreme thresholds. That keeps elder nations from becoming invincible by inertia alone."
)

st.markdown("### Shared crisis state")
st.markdown(
    "Each run tracks escalation, fog of war, civilian pressure, global alarm, and whether a negotiation window is open."
)

st.markdown("### Resolution cycle")
st.markdown(
    "Each turn draws an event, picks one action for each nation, applies scenario logic, checks AI overreaction risk, and updates the shared state."
)

st.warning(
    "This engine is meant for fictionalized adjudication inside a game ecosystem. It does not model real targeting, force deployment, or battlefield realism."
)
