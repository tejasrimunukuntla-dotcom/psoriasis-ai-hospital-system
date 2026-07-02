"""
=========================================================
Psoriasis AI Analytics V2
FastAPI Backend Layer
=========================================================
"""

from fastapi import FastAPI
from pydantic import BaseModel

from ml_model.predict import predict
from ml_model.explainer import explain_prediction


app = FastAPI(title="Psoriasis AI API")


# =========================================================
# INPUT SCHEMA
# =========================================================

class SymptomInput(BaseModel):
    redness: int
    itching: int
    burning: int
    dry_skin: int
    scaling: int
    flaking: int
    cracked_skin: int
    bleeding: int
    swelling: int
    joint_pain: int
    nail_pitting: int
    thick_nails: int
    skin_tightness: int
    painful_skin: int
    white_scales: int


# =========================================================
# PREDICT ENDPOINT
# =========================================================

@app.post("/predict")
def predict_api(data: SymptomInput):

    symptoms = data.dict()

    prediction, confidence = predict(symptoms)

    explanation = explain_prediction(symptoms)

    return {
        "prediction": prediction,
        "confidence": confidence,
        "explanation": explanation
    }


# =========================================================
# HEALTH CHECK
# =========================================================

@app.get("/")
def home():

    return {
        "status": "running",
        "message": "Psoriasis AI API is active"
    }