"""
=========================================================
Psoriasis AI Analytics V2
Password Security Module (bcrypt)
=========================================================
"""

import bcrypt


def hash_password(password: str) -> str:
    """
    Hash password using bcrypt
    """

    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode('utf-8'), salt)

    return hashed.decode('utf-8')


def verify_password(password: str, hashed: str) -> bool:
    """
    Verify bcrypt password
    """

    return bcrypt.checkpw(
        password.encode('utf-8'),
        hashed.encode('utf-8')
    )