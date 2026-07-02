"""
=========================================================
Psoriasis AI Analytics V2
Login Module (Animated Version)
=========================================================
"""

import streamlit as st

from database.models import get_user_by_username
from auth.password_utils import verify_password

from utils.validators import is_valid_username
from utils.session_manager import login_user
from utils.animations import (
    success_animation,
    error_animation
)


def login_page():

    st.title("🔐 Login to Psoriasis AI Analytics")

    st.markdown("---")

    username = st.text_input(
        "Username"
    )

    password = st.text_input(
        "Password",
        type="password"
    )

    login_btn = st.button(
        "Login",
        use_container_width=True
    )

    if not login_btn:
        return

    if not username or not password:
        error_animation("Please enter username and password.")
        return

    if not is_valid_username(username):
        error_animation("Invalid username.")
        return

    user = get_user_by_username(username)

    if user is None:
        error_animation("Username not found.")
        return

    if not verify_password(password, user["password"]):
        error_animation("Incorrect password.")
        return

    login_user(user)

    success_animation(f"Welcome {user['full_name']} 🎉")

    st.rerun()