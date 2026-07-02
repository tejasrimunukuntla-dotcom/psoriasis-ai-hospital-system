"""
=========================================================
Psoriasis AI Analytics V2
Synthetic Dataset Generator (Fixed Version)
=========================================================
"""

import numpy as np
import pandas as pd


# =========================================================
# SYMPTOM FEATURES + LABEL GENERATION
# =========================================================

def generate_synthetic_data(n=1000):
    """
    Generates synthetic dataset for psoriasis severity prediction
    """

    data = []

    for _ in range(n):

        # ----------------------------
        # SYMPTOM FEATURES (0 or 1)
        # ----------------------------
        row = {
            "redness": np.random.randint(0, 2),
            "itching": np.random.randint(0, 2),
            "burning": np.random.randint(0, 2),
            "dry_skin": np.random.randint(0, 2),
            "scaling": np.random.randint(0, 2),
            "flaking": np.random.randint(0, 2),
            "cracked_skin": np.random.randint(0, 2),
            "bleeding": np.random.randint(0, 2),
            "swelling": np.random.randint(0, 2),
            "joint_pain": np.random.randint(0, 2),
            "nail_pitting": np.random.randint(0, 2),
            "thick_nails": np.random.randint(0, 2),
            "skin_tightness": np.random.randint(0, 2),
            "painful_skin": np.random.randint(0, 2),
            "white_scales": np.random.randint(0, 2),
        }

        # ----------------------------
        # SIMPLE RULE-BASED LABELING
        # ----------------------------
        score = sum(row.values())

        if score <= 3:
            severity = "Low"
        elif score <= 6:
            severity = "Moderate"
        elif score <= 10:
            severity = "High"
        else:
            severity = "Very High"

        row["severity"] = severity

        data.append(row)

    df = pd.DataFrame(data)

    return df