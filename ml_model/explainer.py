"""
=========================================================
Psoriasis AI Analytics V2
Explainable AI Module (Feature Importance)
=========================================================
"""

import numpy as np


FEATURE_NAMES = [
    "redness", "itching", "burning", "dry_skin", "scaling",
    "flaking", "cracked_skin", "bleeding", "swelling",
    "joint_pain", "nail_pitting", "thick_nails",
    "skin_tightness", "painful_skin", "white_scales"
]


def explain_prediction(symptoms_dict):

    """
    Returns contribution score of each symptom
    (simple explainability simulation for resume-level project)
    """

    contributions = []

    values = list(symptoms_dict.values())

    total = sum(values) if sum(values) != 0 else 1

    for name, val in zip(FEATURE_NAMES, values):

        weight = val / total

        contributions.append({
            "feature": name,
            "value": val,
            "importance": round(weight, 3)
        })

    # sort by importance
    contributions = sorted(
        contributions,
        key=lambda x: x["importance"],
        reverse=True
    )

    return contributions