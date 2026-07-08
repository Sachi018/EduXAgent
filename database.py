import sqlite3
import hashlib
import os
import secrets
from datetime import datetime


DB_NAME = "eduxagent.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def hash_password(password):
    salt = os.urandom(16)
    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        100000
    )
    return salt.hex() + ":" + password_hash.hex()


def verify_password(password, stored_password):
    try:
        salt_hex, hash_hex = stored_password.split(":")
        salt = bytes.fromhex(salt_hex)

        new_hash = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode("utf-8"),
            salt,
            100000
        ).hex()

        return secrets.compare_digest(new_hash, hash_hex)

    except Exception:
        return False


def create_database():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS recommendations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            date TEXT NOT NULL,
            career_goal TEXT,
            learning_level TEXT,
            match_score REAL,
            readiness_score REAL,
            recommended_courses TEXT,
            recommended_projects TEXT,
            trust_score INTEGER,
            acceptance TEXT,
            FOREIGN KEY(user_id) REFERENCES users(user_id)
        )
    """)

    # Add missing columns safely if database already exists
    cursor.execute("PRAGMA table_info(recommendations)")
    existing_columns = [column[1] for column in cursor.fetchall()]

    if "selected_course" not in existing_columns:
        cursor.execute("ALTER TABLE recommendations ADD COLUMN selected_course TEXT")

    if "completed_courses" not in existing_columns:
        cursor.execute("ALTER TABLE recommendations ADD COLUMN completed_courses TEXT")

    if "progress_percent" not in existing_columns:
        cursor.execute("ALTER TABLE recommendations ADD COLUMN progress_percent INTEGER DEFAULT 0")

    conn.commit()
    conn.close()


def register_user(name, email, password):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            INSERT INTO users (name, email, password_hash, created_at)
            VALUES (?, ?, ?, ?)
        """, (
            name,
            email.lower().strip(),
            hash_password(password),
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ))

        conn.commit()
        return True, "Registration successful."

    except sqlite3.IntegrityError:
        return False, "Email already registered."

    finally:
        conn.close()


def login_user(email, password):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT user_id, name, email, password_hash
        FROM users
        WHERE email = ?
    """, (email.lower().strip(),))

    user = cursor.fetchone()
    conn.close()

    if not user:
        return False, None, "Invalid email or password."

    user_id, name, email, stored_password = user

    if verify_password(password, stored_password):
        return True, {
            "user_id": user_id,
            "name": name,
            "email": email
        }, "Login successful."

    return False, None, "Invalid email or password."


def save_recommendation(
    user_id,
    career_goal,
    learning_level,
    match_score,
    readiness_score,
    recommended_courses,
    recommended_projects,
    trust_score,
    acceptance,
    selected_course,
    completed_courses,
    progress_percent
):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO recommendations (
            user_id,
            date,
            career_goal,
            learning_level,
            match_score,
            readiness_score,
            recommended_courses,
            recommended_projects,
            trust_score,
            acceptance,
            selected_course,
            completed_courses,
            progress_percent
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        user_id,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        career_goal,
        learning_level,
        match_score,
        readiness_score,
        ", ".join(recommended_courses),
        ", ".join(recommended_projects),
        trust_score,
        acceptance,
        selected_course,
        ", ".join(completed_courses),
        progress_percent
    ))

    conn.commit()
    conn.close()


def fetch_recommendations(user_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            date,
            career_goal,
            learning_level,
            match_score,
            readiness_score,
            recommended_courses,
            recommended_projects,
            trust_score,
            acceptance,
            selected_course,
            completed_courses,
            progress_percent
        FROM recommendations
        WHERE user_id = ?
        ORDER BY id DESC
    """, (user_id,))

    data = cursor.fetchall()
    conn.close()

    return data