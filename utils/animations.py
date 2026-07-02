"""
=========================================================
Psoriasis AI Analytics V2
UI Animations System (Full Ready)
=========================================================
"""

import streamlit as st
import time


# =========================================================
# LOADING ANIMATION
# =========================================================

def loading_animation(message="Processing..."):
    with st.spinner(message):
        time.sleep(1.2)


# =========================================================
# SUCCESS ANIMATION
# =========================================================

def success_animation(message="Success!"):
    st.success(message)
    st.balloons()


# =========================================================
# ERROR ANIMATION
# =========================================================

def error_animation(message="Something went wrong"):
    st.error(message)


# =========================================================
# INFO ANIMATION
# =========================================================

def info_animation(message):
    st.info(message)


# =========================================================
# SIMPLE PROGRESS ANIMATION
# =========================================================

def progress_animation(label="Loading process"):
    progress = st.progress(0)

    for i in range(100):
        time.sleep(0.01)
        progress.progress(i + 1)

    st.success(f"{label} completed!")