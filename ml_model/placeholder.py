"""
=========================================================
Psoriasis AI Analytics V2
Machine Learning Placeholder Module
(Ready for Random Forest Integration)
=========================================================
"""

import numpy as np
import os
import pickle

from config import (
    MODEL_FILE,
    SCALER_FILE,
    LABEL_ENCODER_FILE,
    DEFAULT_THRESHOLD
)


# =========================================================
# LOAD MODEL UTILITIES
# =========================================================

def load_model():
    if os.path.exists(MODEL_FILE):
        with open(MODEL_FILE, "rb") as f:
            return pickle.load(f)
    return None


def load_scaler():
    if os.path.exists(SCALER_FILE):
        with open(SCALER_FILE, "rb") as f:
            return pickle.load(f)
    return None


def load_label_encoder():
    if os.path.exists(LABEL_ENCODER_FILE):
        with open(LABEL_ENCODER_FILE, "rb") as f:
            return pickle.load(f)
    return None


# =========================================================
# FEATURE ENGINEERING
# =========================================================

def prepare_features(symptoms_dict):

    """
    Convert symptom dictionary into ML-ready numpy array
    """

    return np.array(list(symptoms_dict.values())).reshape(1, -1)


# =========================================================
# PREDICTION ENGINE
# =========================================================

def predict(symptoms_dict):

    model = load_model()

    features = prepare_features(symptoms_dict)

    # -----------------------------------------------------
    # If trained model exists → use it
    # -----------------------------------------------------
    if model is not None:

        try:
            prediction = model.predict(features)[0]

            confidence = max(model.predict_proba(features)[0])

            return prediction, float(confidence)

        except Exception as e:
            print("Model prediction error:", e)

    # -----------------------------------------------------
    # FALLBACK LOGIC (when model not available)
    # -----------------------------------------------------

    score = sum(symptoms_dict.values())

    if score <= 3:
        return "Low", 0.85

    elif score <= 6:
        return "Moderate", 0.80

    elif score <= 10:
        return "High", 0.78

    else:
        return "Very High", 0.90


# =========================================================
# MODEL INFO
# =========================================================

def model_info():

    model = load_model()

    if model:
        return {
            "status": "Loaded",
            "type": str(type(model)),
            "message": "Random Forest model active"
        }

    return {
        "status": "Fallback",
        "type": "Rule-based",
        "message": "Using heuristic scoring system"
    }