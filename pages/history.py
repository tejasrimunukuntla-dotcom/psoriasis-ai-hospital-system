"""
=========================================================
Psoriasis AI Analytics V2
History Page (Phase 3 Upgrade)
=========================================================
"""

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from utils.session_manager import get_current_user
from database.models import get_user_history
from utils.helpers import risk_distribution


def history_page():

    st.title("📜 Prediction History (Advanced)")

    user = get_current_user()

    if not user:
        st.warning("Please login first")
        return

    history = get_user_history(user["id"], limit=200)

    if not history:
        st.info("No history found")
        return

    df = pd.DataFrame([dict(row) for row in history])

    # =====================================================
    # FILTERS
    # =====================================================

    st.sidebar.subheader("Filters")

    risk_filter = st.sidebar.selectbox(
        "Risk Level",
        ["All"] + list(df["prediction"].unique())
    )

    if risk_filter != "All":
        df = df[df["prediction"] == risk_filter]

    # =====================================================
    # CHART
    # =====================================================

    st.subheader("📊 Risk Breakdown")

    risk_data = risk_distribution(df)

    if risk_data:
        fig, ax = plt.subplots()
        ax.pie(risk_data.values(), labels=risk_data.keys(), autopct="%1.1f%%")
        st.pyplot(fig)

    # =====================================================
    # TABLE
    # =====================================================

    st.subheader("📋 Records")

    st.dataframe(df, use_container_width=True)

    # =====================================================
    # EXPORT CSV
    # =====================================================

    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "⬇ Download CSV",
        csv,
        "psoriasis_history.csv",
        "text/csv"
    )