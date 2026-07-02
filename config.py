"""
=========================================================
Psoriasis AI Analytics V2
Configuration File
=========================================================
"""

import os
from pathlib import Path

# --------------------------------------------------------
# Project Paths
# --------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent

ASSETS_DIR = BASE_DIR / "assets"
DATABASE_DIR = BASE_DIR / "database"
ML_MODEL_DIR = BASE_DIR / "ml_model"

# Create required folders if missing
ASSETS_DIR.mkdir(exist_ok=True)
DATABASE_DIR.mkdir(exist_ok=True)
ML_MODEL_DIR.mkdir(exist_ok=True)

# --------------------------------------------------------
# Application Information
# --------------------------------------------------------

APP_NAME = "Psoriasis AI Analytics"
APP_VERSION = "2.0.0"

PAGE_TITLE = "Psoriasis AI Analytics"
PAGE_ICON = "🩺"

LAYOUT = "wide"

INITIAL_SIDEBAR_STATE = "expanded"

# --------------------------------------------------------
# Database
# --------------------------------------------------------

DATABASE_NAME = "psoriasis_ai.db"

DATABASE_PATH = DATABASE_DIR / DATABASE_NAME

# --------------------------------------------------------
# Security
# --------------------------------------------------------

SECRET_KEY = "PSORIASIS_AI_ANALYTICS_2026"

PASSWORD_MIN_LENGTH = 8

MAX_LOGIN_ATTEMPTS = 5

SESSION_TIMEOUT_MINUTES = 30

# --------------------------------------------------------
# Machine Learning
# --------------------------------------------------------

# Machine Learning
MODEL_NAME = "Random Forest"

MODEL_FILE = ML_MODEL_DIR / "random_forest_model.pkl"
SCALER_FILE = ML_MODEL_DIR / "scaler.pkl"
LABEL_ENCODER_FILE = ML_MODEL_DIR / "label_encoder.pkl"
TRAIN_TEST_SPLIT = 0.20

RANDOM_STATE = 42

# --------------------------------------------------------
# Prediction
# --------------------------------------------------------

DEFAULT_THRESHOLD = 0.50

RISK_LEVELS = {
    "Low": "#2ECC71",
    "Moderate": "#F1C40F",
    "High": "#E67E22",
    "Very High": "#E74C3C"
}

# --------------------------------------------------------
# Dashboard
# --------------------------------------------------------

MAX_HISTORY_RECORDS = 100

DEFAULT_CHART_HEIGHT = 350

# --------------------------------------------------------
# Languages
# --------------------------------------------------------

SUPPORTED_LANGUAGES = {
    "English": "en",
    "తెలుగు": "te",
    "हिन्दी": "hi"
}

DEFAULT_LANGUAGE = "English"

# --------------------------------------------------------
# Theme
# --------------------------------------------------------

PRIMARY_COLOR = "#2E86DE"

SECONDARY_COLOR = "#1B4F72"

SUCCESS_COLOR = "#28A745"

WARNING_COLOR = "#FFC107"

ERROR_COLOR = "#DC3545"

BACKGROUND_COLOR = "#F5F7FA"

CARD_RADIUS = 12

# --------------------------------------------------------
# Symptoms
# --------------------------------------------------------

SYMPTOMS = [
    "Red Patches",
    "Itching",
    "Burning Sensation",
    "Dry Skin",
    "Scaling",
    "Flaking",
    "Cracked Skin",
    "Bleeding",
    "Swelling",
    "Joint Pain",
    "Nail Pitting",
    "Thick Nails",
    "Skin Tightness",
    "Painful Skin",
    "White Scales"
]

# --------------------------------------------------------
# Severity Labels
# --------------------------------------------------------

SEVERITY_CLASSES = [
    "Low",
    "Moderate",
    "High",
    "Very High"
]

# --------------------------------------------------------
# File Upload
# --------------------------------------------------------

MAX_IMAGE_SIZE_MB = 5

ALLOWED_IMAGE_TYPES = [
    "jpg",
    "jpeg",
    "png"
]

# --------------------------------------------------------
# Reports
# --------------------------------------------------------

REPORT_FOLDER = BASE_DIR / "reports"

REPORT_FOLDER.mkdir(exist_ok=True)

# --------------------------------------------------------
# Logging
# --------------------------------------------------------

LOG_FOLDER = BASE_DIR / "logs"

LOG_FOLDER.mkdir(exist_ok=True)

LOG_FILE = LOG_FOLDER / "application.log"

# --------------------------------------------------------
# Contact
# --------------------------------------------------------

PROJECT_AUTHOR = "Tejasri Munukuntla"

PROJECT_DESCRIPTION = (
    "Resume-level AI-powered Psoriasis Analytics System "
    "using Machine Learning, Streamlit, SQLite, "
    "Random Forest, Analytics Dashboard and Prediction History."
)

# --------------------------------------------------------
# End of Config
# --------------------------------------------------------