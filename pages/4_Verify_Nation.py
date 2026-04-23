from __future__ import annotations

import streamlit as st

from nscre.ui.theme import apply_page_config
from nscre.ui.css import inject_global_styles
from nscre.ui.components import render_sidebar, render_hero
from nscre.services.verification_service import VerificationService

apply_page_config("Verify Nation")
inject_global_styles()
render_sidebar()
render_hero(
    "Verify nation ownership",
    "Optional helper page for verifying that a user actually controls the nation they claim to represent.",
    badge="Verify",
)

st.markdown(
    "1. Enter your nation name below.\n"
    "2. Visit the official NationStates verification page.\n"
    "3. Paste the checksum code here.\n"
    "4. The app will ask the public verification endpoint whether the code is valid."
)

nation = st.text_input("Nation name")
checksum = st.text_input("Verification checksum")

service = VerificationService()

if nation:
    token = service.make_site_token(nation)
    st.code(f"https://www.nationstates.net/page=verify_login?token={token}", language="text")

if st.button("Verify", type="primary"):
    if not nation or not checksum:
        st.error("Please provide both the nation name and checksum.")
    else:
        try:
            payload = service.verify(nation, checksum)
        except Exception as exc:
            st.error(f"Verification failed: {exc}")
        else:
            verify_value = str(payload.get("verify", "0"))
            if verify_value == "1":
                st.success("Verification succeeded.")
                st.json(payload)
            else:
                st.warning("Verification returned 0. The code may be expired, wrong, or already consumed.")
                st.json(payload)
