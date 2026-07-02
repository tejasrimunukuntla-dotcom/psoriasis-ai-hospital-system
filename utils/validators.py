"""
=========================================================
Psoriasis AI Analytics V2
Input Validation Utilities
=========================================================
"""

import re
from config import PASSWORD_MIN_LENGTH


def is_valid_email(email):
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    return re.match(pattern, email) is not None


def is_valid_username(username):
    return len(username) >= 3 and username.isalnum()


def is_valid_password(password):
    if len(password) < PASSWORD_MIN_LENGTH:
        return False
    if not re.search(r"[A-Z]", password):
        return False
    if not re.search(r"[a-z]", password):
        return False
    if not re.search(r"[0-9]", password):
        return False
    return True


def is_valid_age(age):
    try:
        age = int(age)
        return 1 <= age <= 120
    except:
        return False


def is_valid_phone(phone):
    pattern = r"^[6-9]\d{9}$"
    return re.match(pattern, phone) is not None


def validate_symptoms(symptoms):
    """
    Ensure all symptom values are 0 or 1
    """
    for value in symptoms.values():
        if value not in [0, 1]:
            return False
    return True