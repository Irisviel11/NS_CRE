from __future__ import annotations

import random
import streamlit as st


def resolution_inputs(scenarios: list[str]) -> tuple[str, str, str, int]:
    col1, col2 = st.columns(2)
    with col1:
        nation_a = st.text_input("Nation A", value="Testlandia")
    with col2:
        nation_b = st.text_input("Nation B", value="Exampleton")

    col3, col4 = st.columns([2, 1])
    with col3:
        scenario = st.selectbox("Scenario", options=scenarios)
    with col4:
        seed = st.number_input("Random seed", min_value=1, max_value=999999, value=random.randint(1, 999999), step=1)
    return nation_a, nation_b, scenario, int(seed)
