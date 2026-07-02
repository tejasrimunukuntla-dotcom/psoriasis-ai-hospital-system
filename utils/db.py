import sqlite3
import os
from datetime import datetime

DB_PATH = "data/users.db"


def connect():
    os.makedirs("data", exist_ok=True)
    return sqlite3.connect(DB_PATH)


def init_db():
    conn = connect()
    cur = conn.cursor()

    # ---------------- USERS ----------------

    cur.execute("""
    CREATE TABLE IF NOT EXISTS users(
        username TEXT PRIMARY KEY,
        password TEXT
    )
    """)

    # ---------------- HISTORY ----------------

    cur.execute("""
    CREATE TABLE IF NOT EXISTS history(
        id INTEGER PRIMARY KEY AUTOINCREMENT,

        username TEXT,

        patient_name TEXT,

        age INTEGER,

        gender TEXT,

        diagnosis TEXT,

        severity TEXT,

        confidence REAL,

        created_at TEXT
    )
    """)

    conn.commit()
    conn.close()


# =====================================================
# REGISTER
# =====================================================

def register_user(username, password):

    conn = connect()
    cur = conn.cursor()

    try:

        cur.execute(
            "INSERT INTO users(username,password) VALUES(?,?)",
            (username, password)
        )

        conn.commit()

        return True

    except sqlite3.IntegrityError:

        return False

    finally:

        conn.close()


# =====================================================
# LOGIN
# =====================================================

def validate_user(username, password):

    conn = connect()
    cur = conn.cursor()

    cur.execute(

        "SELECT * FROM users WHERE username=? AND password=?",

        (username, password)

    )

    row = cur.fetchone()

    conn.close()

    return row is not None


# =====================================================
# SAVE HISTORY
# =====================================================

def save_history(

    username,

    patient_name,

    age,

    gender,

    diagnosis,

    severity,

    confidence

):

    conn = connect()

    cur = conn.cursor()

    cur.execute(

        """
        INSERT INTO history(

        username,
        patient_name,
        age,
        gender,
        diagnosis,
        severity,
        confidence,
        created_at

        )

        VALUES(?,?,?,?,?,?,?,?)

        """,

        (

            username,

            patient_name,

            age,

            gender,

            diagnosis,

            severity,

            round(confidence,2),

            datetime.now().strftime("%d-%m-%Y %I:%M %p")

        )

    )

    conn.commit()

    conn.close()


# =====================================================
# GET HISTORY
# =====================================================

def get_history(username):

    conn = connect()

    cur = conn.cursor()

    cur.execute(

        """
        SELECT

        patient_name,
        age,
        gender,
        diagnosis,
        severity,
        confidence,
        created_at

        FROM history

        WHERE username=?

        ORDER BY id DESC

        """,

        (username,)

    )

    rows = cur.fetchall()

    conn.close()

    return rows