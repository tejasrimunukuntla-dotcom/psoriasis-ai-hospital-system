"""
=========================================================
Psoriasis AI Analytics V2
Helper Utilities (Analytics + Formatting)
=========================================================
"""

import pandas as pd
import numpy as np
from datetime import datetime


# =========================================================
# FORMAT TIMESTAMP
# =========================================================

def format_time(ts):
    try:
        return pd.to_datetime(ts).strftime("%Y-%m-%d %H:%M")
    except:
        return str(ts)


# =========================================================
# SYMPTOM ANALYSIS
# =========================================================

def symptom_summary(history_df):

    if history_df is None or len(history_df) == 0:
        return {}

    symptom_cols = [
        "redness", "itching", "burning", "dry_skin", "scaling",
        "flaking", "cracked_skin", "bleeding", "swelling",
        "joint_pain", "nail_pitting", "thick_nails",
        "skin_tightness", "painful_skin", "white_scales"
    ]

    summary = {}

    for col in symptom_cols:
        if col in history_df.columns:
            summary[col] = int(history_df[col].sum())

    return summary


# =========================================================
# RISK DISTRIBUTION
# =========================================================

def risk_distribution(history_df):

    if history_df is None or len(history_df) == 0:
        return {}

    if "prediction" not in history_df.columns:
        return {}

    return history_df["prediction"].value_counts().to_dict()


# =========================================================
# CONFIDENCE AVERAGE
# =========================================================

def average_confidence(history_df):

    if history_df is None or len(history_df) == 0:
        return 0

    if "confidence" not in history_df.columns:
        return 0

    return float(np.mean(history_df["confidence"]))


# =========================================================
# DATE FILTER
# =========================================================

def filter_last_n_days(df, days=7):

    if df is None or len(df) == 0:
        return df

    df["created_at"] = pd.to_datetime(df["created_at"])

    cutoff = datetime.now() - pd.Timedelta(days=days)

    return df[df["created_at"] >= cutoff]