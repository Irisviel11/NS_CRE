from __future__ import annotations

import streamlit as st

from nscre.config import settings


def render_sidebar() -> None:
    with st.sidebar:
        st.image(settings.logo_path, use_container_width=True)
        st.caption("A polished abstract conflict adjudicator for NationStates nations.")
        st.markdown("---")
        st.markdown("**Engine doctrine**")
        st.markdown(
            "- Abstract crisis modeling\n"
            "- One-click resolution\n"
            "- Live nation fetches\n"
            "- Daily-refreshable baselines"
        )


def render_hero(title: str, subtitle: str, badge: str = "Ready") -> None:
    st.markdown(
        f"""
        <div class="hero-banner">
            <div class="badge">{badge}</div>
            <div class="hero-title">{title}</div>
            <p class="hero-subtitle">{subtitle}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def info_card(title: str, body: str) -> None:
    st.markdown(
        f"""
        <div class="panel-card">
            <div class="mini-label">{title}</div>
            <div style="margin-top: .45rem; line-height: 1.5;">{body}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
