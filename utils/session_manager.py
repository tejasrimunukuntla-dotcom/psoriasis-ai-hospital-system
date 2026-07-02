"""
=========================================================
Psoriasis AI Analytics V2
Session Manager (Streamlit-based)
=========================================================
"""

import streamlit as st


def init_session():
    if "logged_in" not in st.session_state:
        st.session_state.logged_in = False

    if "user" not in st.session_state:
        st.session_state.user = None

    if "page" not in st.session_state:
        st.session_state.page = "login"


def login_user(user_data):
    st.session_state.logged_in = True
    st.session_state.user = dict(user_data)
    st.session_state.page = "dashboard"


def logout_user():
    st.session_state.logged_in = False
    st.session_state.user = None
    st.session_state.page = "login"


def get_current_user():
    return st.session_state.user


def is_logged_in():
    return st.session_state.logged_in


def navigate(page_name):
    st.session_state.page = page_name