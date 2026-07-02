"""
=========================================================
Psoriasis AI Analytics V2
Database Connection
=========================================================
"""

import sqlite3
from pathlib import Path
from config import DATABASE_PATH


def get_connection():
    """
    Create and return SQLite database connection.
    """

    db_path = Path(DATABASE_PATH)

    conn = sqlite3.connect(db_path, check_same_thread=False)
    conn.row_factory = sqlite3.Row

    return conn


def create_tables():
    """
    Create all required database tables.
    """

    conn = get_connection()
    cursor = conn.cursor()

    # =====================================================
    # Users Table
    # =====================================================

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        full_name TEXT NOT NULL,

        username TEXT UNIQUE NOT NULL,

        email TEXT NOT NULL,

        password TEXT NOT NULL,

        gender TEXT,

        age INTEGER,

        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

    )
    """)

    # =====================================================
    # Prediction History
    # =====================================================

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS prediction_history (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        user_id INTEGER,

        redness INTEGER,

        itching INTEGER,

        burning INTEGER,

        dry_skin INTEGER,

        scaling INTEGER,

        flaking INTEGER,

        cracked_skin INTEGER,

        bleeding INTEGER,

        swelling INTEGER,

        joint_pain INTEGER,

        nail_pitting INTEGER,

        thick_nails INTEGER,

        skin_tightness INTEGER,

        painful_skin INTEGER,

        white_scales INTEGER,

        prediction TEXT,

        confidence REAL,

        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

        FOREIGN KEY(user_id)
        REFERENCES users(id)

    )
    """)

    # =====================================================
    # User Profile
    # =====================================================

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS profile (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        user_id INTEGER UNIQUE,

        phone TEXT,

        address TEXT,

        profile_image TEXT,

        language TEXT DEFAULT 'English',

        FOREIGN KEY(user_id)
        REFERENCES users(id)

    )
    """)

    conn.commit()
    conn.close()


def execute_query(query, params=()):
    """
    Execute INSERT / UPDATE / DELETE query.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(query, params)

    conn.commit()

    last_id = cursor.lastrowid

    conn.close()

    return last_id


def fetch_one(query, params=()):
    """
    Fetch single record.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(query, params)

    result = cursor.fetchone()

    conn.close()

    return result


def fetch_all(query, params=()):
    """
    Fetch multiple records.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(query, params)

    result = cursor.fetchall()

    conn.close()

    return result


def execute_many(query, data):
    """
    Execute many records.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.executemany(query, data)

    conn.commit()

    conn.close()


def database_exists():
    """
    Check database exists.
    """

    return Path(DATABASE_PATH).exists()


def initialize_database():
    """
    Initialize complete database.
    """

    create_tables()


# =========================================================
# Run directly
# =========================================================

if __name__ == "__main__":

    initialize_database()

    print("===================================")
    print("Database initialized successfully.")
    print(f"Location : {DATABASE_PATH}")
    print("===================================")