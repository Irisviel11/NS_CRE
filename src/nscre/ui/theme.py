from __future__ import annotations

import streamlit as st

from nscre.config import settings


def apply_page_config(page_title: str, page_icon: str | None = None) -> None:
    st.set_page_config(
        page_title=page_title,
        page_icon=page_icon or settings.logo_path,
        layout="wide",
        initial_sidebar_state="expanded",
    )
