"""
=========================================================
Psoriasis AI Analytics V2
Dashboard Page (Phase 3 Upgrade)
=========================================================
"""

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from utils.session_manager import get_current_user
from database.models import get_user_history
from utils.helpers import (
    symptom_summary,
    risk_distribution,
    average_confidence
)


def dashboard_page():

    st.title("📊 Advanced Analytics Dashboard")

    user = get_current_user()

    if not user:
        st.warning("Please login first")
        return

    st.subheader(f"Welcome {user['full_name']} 👋")

    history = get_user_history(user["id"], limit=100)

    if not history:
        st.info("No data available yet")
        return

    df = pd.DataFrame([dict(row) for row in history])

    st.markdown("---")

    # =====================================================
    # METRICS
    # =====================================================

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total Records", len(df))

    with col2:
        st.metric("Avg Confidence", f"{average_confidence(df)*100:.2f}%")

    with col3:
        st.metric("Risk Types", df["prediction"].nunique())

    # =====================================================
    # RISK DISTRIBUTION CHART
    # =====================================================

    st.subheader("📈 Risk Distribution")

    risk_data = risk_distribution(df)

    if risk_data:

        fig, ax = plt.subplots()
        ax.bar(risk_data.keys(), risk_data.values())
        ax.set_ylabel("Count")
        ax.set_xlabel("Risk Level")
        st.pyplot(fig)

    # =====================================================
    # SYMPTOM INSIGHTS
    # =====================================================

    st.subheader("🧠 Symptom Insights")

    symptom_data = symptom_summary(df)

    if symptom_data:

        fig, ax = plt.subplots()
        ax.bar(symptom_data.keys(), symptom_data.values())
        plt.xticks(rotation=90)
        st.pyplot(fig)

    # =====================================================
    # RECENT PREDICTIONS
    # =====================================================

    st.subheader("🧾 Recent Predictions")

    st.dataframe(df.tail(10), use_container_width=True)