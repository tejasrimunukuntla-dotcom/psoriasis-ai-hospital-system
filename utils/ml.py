import numpy as np
import joblib
import os
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

MODEL_PATH = "model/psoriasis_model.pkl"

LABELS = [
    "Guttate Psoriasis",
    "Plaque Psoriasis",
    "Inverse Psoriasis",
    "Pustular Psoriasis",
    "Erythrodermic Psoriasis"
]

# ================= DATASET =================
def generate_dataset(n=3000):
    X, y = [], []

    for _ in range(n):
        f = np.random.randint(0, 11, 15)

        score = (
            f[0]*1.2 + f[1]*1.1 + f[2]*1.0 + f[3]*1.1 + f[4]*1.0 +
            f[5]*1.2 + f[6]*1.1 + f[7]*1.0 +
            f[8]*1.3 + f[9]*1.0 + f[10]*1.4 +
            f[11]*1.0 + f[12]*1.1 + f[13]*1.0 + f[14]*1.2
        )

        if score < 35:
            label = LABELS[0]
        elif score < 55:
            label = LABELS[1]
        elif score < 70:
            label = LABELS[2]
        elif score < 85:
            label = LABELS[3]
        else:
            label = LABELS[4]

        X.append(f)
        y.append(label)

    return np.array(X), np.array(y)


# ================= TRAIN MODEL =================
def train_model():
    X, y = generate_dataset(8000)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = RandomForestClassifier(
        n_estimators=500,
        max_depth=25,
        random_state=42
    )

    model.fit(X_train, y_train)

    acc = model.score(X_test, y_test)
    print("🔥 Model Accuracy:", acc)

    os.makedirs("model", exist_ok=True)
    joblib.dump(model, MODEL_PATH)

    return model

# ================= LOAD MODEL =================
def load_model():
    if os.path.exists(MODEL_PATH):
        return joblib.load(MODEL_PATH)
    return train_model()
# ================= SEVERITY CALCULATION =================
def calculate_severity(features):
    total_score = sum(features)

    if total_score <= 35:
        return "Mild"
    elif total_score <= 70:
        return "Moderate"
    elif total_score <= 105:
        return "Severe"
    else:
        return "Very Severe"


# ================= PREDICTION =================
def predict_disease(model, features):

    prediction = model.predict([features])[0]

    probabilities = model.predict_proba([features])[0]

    confidence = round(float(np.max(probabilities) * 100), 2)

    severity = calculate_severity(features)

    return {
        "diagnosis": prediction,
        "severity": severity,
        "confidence": confidence
    }