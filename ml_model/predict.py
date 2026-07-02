"""
=========================================================
Psoriasis AI Analytics V2
Prediction Utility (Direct ML Inference)
=========================================================
"""

import numpy as np
import pickle
import os

from config import MODEL_FILE, LABEL_ENCODER_FILE

import pickle

with open(MODEL_FILE, "rb") as f:
    model = pickle.load(f)

# =========================================================
# LOAD MODEL
# =========================================================

def load_model():

    model_path = os.path.join(MODEL_FILE)

    if os.path.exists(model_path):
        with open(model_path, "rb") as f:
            return pickle.load(f)

    return None


def load_encoder():

    encoder_path = os.path.join(MODEL_FILE, "label_encoder.pkl")

    if os.path.exists(encoder_path):
        with open(encoder_path, "rb") as f:
            return pickle.load(f)

    return None


# =========================================================
# PREDICT FUNCTION
# =========================================================

def predict(symptoms_dict):

    model = load_model()
    encoder = load_encoder()

    X = np.array(list(symptoms_dict.values())).reshape(1, -1)

    # -----------------------------------------------------
    # If model exists → use ML
    # -----------------------------------------------------
    if model is not None:

        prediction_encoded = model.predict(X)[0]

        confidence = max(model.predict_proba(X)[0])

        if encoder:
            prediction = encoder.inverse_transform([prediction_encoded])[0]
        else:
            prediction = prediction_encoded

        return prediction, float(confidence)

    # -----------------------------------------------------
    # fallback logic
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