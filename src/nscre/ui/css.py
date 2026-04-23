from __future__ import annotations

import streamlit as st


def inject_global_styles() -> None:
    st.markdown(
        """
        <style>
            :root {
                --ns-header: #003087;
                --ns-bg: #F5F7F9;
                --ns-panel: #EEF2F5;
                --ns-link: #006699;
                --ns-text: #333333;
                --ns-white: #FFFFFF;
            }
            .stApp {
                background: linear-gradient(180deg, #F8FAFC 0%, var(--ns-bg) 100%);
            }
            .hero-banner {
                background: linear-gradient(135deg, rgba(0,48,135,0.96), rgba(0,102,153,0.94));
                color: white;
                border-radius: 20px;
                padding: 1.5rem 1.75rem;
                box-shadow: 0 12px 30px rgba(0, 48, 135, 0.20);
                border: 1px solid rgba(255,255,255,0.12);
                margin-bottom: 1rem;
            }
            .hero-title {
                font-size: 2rem;
                font-weight: 800;
                margin: 0 0 .25rem 0;
                letter-spacing: .02em;
            }
            .hero-subtitle {
                font-size: 1rem;
                opacity: 0.95;
                margin: 0;
            }
            .panel-card {
                background: rgba(255, 255, 255, 0.88);
                border: 1px solid rgba(0, 48, 135, 0.08);
                border-radius: 18px;
                padding: 1rem 1.1rem;
                box-shadow: 0 10px 24px rgba(51, 51, 51, 0.06);
                min-height: 120px;
            }
            .soft-card {
                background: var(--ns-panel);
                border-radius: 18px;
                padding: 1rem;
                border: 1px solid rgba(0, 48, 135, 0.08);
            }
            .badge {
                display: inline-block;
                padding: .2rem .55rem;
                border-radius: 999px;
                background: rgba(255, 255, 255, 0.18);
                color: white;
                font-size: .85rem;
                font-weight: 700;
                letter-spacing: .02em;
                margin-bottom: .5rem;
            }
            .mini-label {
                font-size: .85rem;
                color: #4A5568;
                font-weight: 700;
                text-transform: uppercase;
                letter-spacing: .06em;
            }
            .metric-strip {
                background: white;
                border-radius: 16px;
                padding: .8rem 1rem;
                border: 1px solid rgba(0, 48, 135, 0.08);
                box-shadow: 0 8px 20px rgba(51, 51, 51, 0.05);
            }
            .stTabs [data-baseweb="tab-list"] {
                gap: .5rem;
            }
            .stTabs [data-baseweb="tab"] {
                border-radius: 999px;
                background: rgba(0, 48, 135, 0.06);
                padding: .35rem .9rem;
                border: 1px solid rgba(0, 48, 135, 0.08);
            }
            a {
                color: var(--ns-link) !important;
            }
            .small-note {
                font-size: .92rem;
                color: #475467;
            }
        </style>
        """,
        unsafe_allow_html=True,
    )
