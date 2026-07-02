"""
=========================================================
Psoriasis AI Analytics V2
Prediction Page (Animated Version)
=========================================================
"""

import streamlit as st

from config import SYMPTOMS
from utils.session_manager import get_current_user
from database.models import save_prediction
from utils.animations import loading_animation, success_animation, error_animation
from ml_model.placeholder import predict


# =========================================================
# PREDICTION PAGE
# =========================================================

def prediction_page():

    st.title("🧠 Psoriasis Risk Prediction")

    user = get_current_user()

    if not user:
        error_animation("Please login first")
        return

    st.markdown("Select symptoms below:")

    symptoms_input = {}

    cols = st.columns(3)

    for i, symptom in enumerate(SYMPTOMS):

        with cols[i % 3]:
            symptoms_input[symptom.lower().replace(" ", "_")] = st.checkbox(symptom)

    symptoms_dict = {k: int(v) for k, v in symptoms_input.items()}

    if st.button("Predict Risk"):

        loading_animation("Analyzing symptoms... 🧠")

        prediction, confidence = predict(symptoms_dict)

        success_animation(
            f"Prediction: {prediction} | Confidence: {confidence*100:.2f}%"
        )

        try:
            save_prediction(
                user["id"],
                symptoms_dict,
                prediction,
                confidence
            )
        except:
            pass