from __future__ import annotations

import streamlit as st

from nscre.ui.theme import apply_page_config
from nscre.ui.css import inject_global_styles
from nscre.ui.components import render_sidebar, render_hero
from nscre.services.status_service import StatusService

apply_page_config("Admin Status")
inject_global_styles()
render_sidebar()
render_hero(
    "Admin status",
    "A compact operational console for metadata, world summary, and generated baseline timestamps.",
    badge="Status",
)

service = StatusService()
metadata = service.get_metadata()

col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Artifact version", metadata.get("artifact_version", "0.1.0"))
with col2:
    st.metric("Baseline refreshed", metadata.get("generated_at", "unknown"))
with col3:
    st.metric("Sample regions", metadata.get("region_count", 0))

st.markdown("### Baseline metadata")
st.json(metadata)

st.markdown("### World summary")
try:
    st.json(service.get_world_summary())
except Exception as exc:
    st.error(f"Could not reach NationStates world endpoint: {exc}")
