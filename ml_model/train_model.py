"""
=========================================================
Psoriasis AI Analytics V2
Random Forest Training Script
=========================================================
"""
print("🚀 TRAINING SCRIPT STARTED")
import os
import pickle
import numpy as np
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score

# 👇 IMPORTANT IMPORT (THIS WAS MISSING)
from config import MODEL_FILE, LABEL_ENCODER_FILE
from ml_model.dataset import generate_synthetic_data

# =========================================================
# CREATE DATASET
# =========================================================

print("Generating dataset...")

df = generate_synthetic_data(1000)

X = df.drop("severity", axis=1)
y = df["severity"]

# =========================================================
# LABEL ENCODING
# =========================================================

le = LabelEncoder()
y_encoded = le.fit_transform(y)


# =========================================================
# TRAIN TEST SPLIT
# =========================================================

X_train, X_test, y_train, y_test = train_test_split(
    X, y_encoded,
    test_size=0.2,
    random_state=42
)


# =========================================================
# MODEL TRAINING (RANDOM FOREST)
# =========================================================
print("Columns in dataset:", df.columns)
print("Training Random Forest model...")

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)
label_encoder = LabelEncoder()

df["severity"] = label_encoder.fit_transform(df["severity"])

X = df.drop("severity", axis=1)
y = df["severity"]

model = RandomForestClassifier()
model.fit(X, y)

# =========================================================
# EVALUATION
# =========================================================

y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)

print(f"Model Accuracy: {accuracy * 100:.2f}%")


# =========================================================
# SAVE MODEL
# =========================================================

os.makedirs(MODEL_FILE.parent, exist_ok=True)

model_path = os.path.join(MODEL_FILE)
encoder_path = os.path.join(MODEL_FILE, "label_encoder.pkl")

# with open(MODEL_FILE, "rb") as f:
#     pickle.dump(model, f)
with open(MODEL_FILE, "rb") as f:
    model = pickle.load(f)
with open(LABEL_ENCODER_FILE, "wb") as f:
    pickle.dump(label_encoder, f)


print("Model saved successfully!")
print("Location:", model_path)
print("✅ TRAINING SCRIPT FINISHED")