"""
=========================================================
Psoriasis AI Analytics V2
Profile Page
=========================================================
"""

import streamlit as st

from utils.session_manager import get_current_user
from database.models import get_profile, update_profile, create_profile


def profile_page():

    st.title("👤 User Profile")

    user = get_current_user()

    if not user:
        st.warning("Please login first")
        return

    user_id = user["id"]

    profile = get_profile(user_id)

    st.markdown("---")

    phone = st.text_input(
        "Phone",
        value=profile["phone"] if profile else ""
    )

    address = st.text_area(
        "Address",
        value=profile["address"] if profile else ""
    )

    language = st.selectbox(
        "Language",
        ["English", "తెలుగు", "हिन्दी"],
        index=0
    )

    if st.button("Save Profile"):

        if profile:
            update_profile(user_id, phone, address, language)
        else:
            create_profile(user_id, phone, address, "", language)

        st.success("Profile updated successfully")
        st.rerun()