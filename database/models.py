"""
=========================================================
Psoriasis AI Analytics V2
Database Models Layer (High-level helpers)
=========================================================
"""

from database.db_connection import (
    execute_query,
    fetch_one,
    fetch_all
)

# =========================================================
# USER MODEL
# =========================================================

def create_user(full_name, username, email, password, gender=None, age=None):
    query = """
    INSERT INTO users (full_name, username, email, password, gender, age)
    VALUES (?, ?, ?, ?, ?, ?)
    """
    return execute_query(query, (full_name, username, email, password, gender, age))


def get_user_by_username(username):
    query = "SELECT * FROM users WHERE username = ?"
    return fetch_one(query, (username,))


def get_user_by_email(email):
    query = "SELECT * FROM users WHERE email = ?"
    return fetch_one(query, (email,))


def get_user_by_id(user_id):
    query = "SELECT * FROM users WHERE id = ?"
    return fetch_one(query, (user_id,))


# =========================================================
# PROFILE MODEL
# =========================================================

def create_profile(user_id, phone="", address="", profile_image="", language="English"):
    query = """
    INSERT INTO profile (user_id, phone, address, profile_image, language)
    VALUES (?, ?, ?, ?, ?)
    """
    return execute_query(query, (user_id, phone, address, profile_image, language))


def get_profile(user_id):
    query = "SELECT * FROM profile WHERE user_id = ?"
    return fetch_one(query, (user_id,))


def update_profile(user_id, phone, address, language):
    query = """
    UPDATE profile
    SET phone = ?, address = ?, language = ?
    WHERE user_id = ?
    """
    return execute_query(query, (phone, address, language, user_id))


# =========================================================
# PREDICTION HISTORY MODEL
# =========================================================

def save_prediction(user_id, symptoms, prediction, confidence):
    query = """
    INSERT INTO prediction_history (
        user_id,
        redness, itching, burning, dry_skin, scaling,
        flaking, cracked_skin, bleeding, swelling,
        joint_pain, nail_pitting, thick_nails,
        skin_tightness, painful_skin, white_scales,
        prediction, confidence
    )
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """

    data = (
        user_id,
        symptoms.get("redness", 0),
        symptoms.get("itching", 0),
        symptoms.get("burning", 0),
        symptoms.get("dry_skin", 0),
        symptoms.get("scaling", 0),
        symptoms.get("flaking", 0),
        symptoms.get("cracked_skin", 0),
        symptoms.get("bleeding", 0),
        symptoms.get("swelling", 0),
        symptoms.get("joint_pain", 0),
        symptoms.get("nail_pitting", 0),
        symptoms.get("thick_nails", 0),
        symptoms.get("skin_tightness", 0),
        symptoms.get("painful_skin", 0),
        symptoms.get("white_scales", 0),
        prediction,
        confidence
    )

    return execute_query(query, data)


def get_user_history(user_id, limit=50):
    query = """
    SELECT * FROM prediction_history
    WHERE user_id = ?
    ORDER BY created_at DESC
    LIMIT ?
    """
    return fetch_all(query, (user_id, limit))


def delete_history_record(record_id):
    query = "DELETE FROM prediction_history WHERE id = ?"
    return execute_query(query, (record_id,))