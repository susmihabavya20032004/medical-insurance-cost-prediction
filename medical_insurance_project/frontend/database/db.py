import sqlite3
import hashlib
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH  = os.path.join(BASE_DIR, "users.db")


def connect_db():
    return sqlite3.connect(DB_PATH, check_same_thread=False)


def create_table():
    conn = connect_db()
    c = conn.cursor()
    c.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id       INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT    NOT NULL,
        email    TEXT    UNIQUE NOT NULL,
        password TEXT    NOT NULL,
        role     TEXT    NOT NULL DEFAULT 'user'
    )
    """)
    conn.commit()
    conn.close()


def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()


def add_user(username: str, email: str, password: str, role: str = "user") -> bool:
    conn = connect_db()
    c = conn.cursor()
    try:
        c.execute(
            "INSERT INTO users VALUES (NULL, ?, ?, ?, ?)",
            (username, email, hash_password(password), role),
        )
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        # Email already exists (UNIQUE constraint)
        return False
    finally:
        conn.close()


def login_user(email: str, password: str):
    """Returns the user row tuple or None."""
    conn = connect_db()
    c = conn.cursor()
    c.execute(
        "SELECT * FROM users WHERE email=? AND password=?",
        (email, hash_password(password)),
    )
    user = c.fetchone()
    conn.close()
    return user


def update_password(email: str, new_password: str) -> bool:
    """Returns True if a matching account was found and updated, False otherwise."""
    conn = connect_db()
    c = conn.cursor()
    c.execute(
        "UPDATE users SET password=? WHERE email=?",
        (hash_password(new_password), email),
    )
    conn.commit()
    updated = c.rowcount > 0   # 0 means no row matched that email
    conn.close()
    return updated


def get_all_users():
    conn = connect_db()
    c = conn.cursor()
    c.execute("SELECT username, email, role FROM users")   # fixed: email instead of password
    data = c.fetchall()
    conn.close()
    return data


def delete_user(username: str) -> bool:
    conn = connect_db()
    c = conn.cursor()
    c.execute("DELETE FROM users WHERE username=?", (username,))
    conn.commit()
    deleted = c.rowcount > 0
    conn.close()
    return deleted


def admin_exists() -> bool:
    conn = connect_db()
    c = conn.cursor()
    c.execute("SELECT 1 FROM users WHERE role='admin' LIMIT 1")
    result = c.fetchone()
    conn.close()
    return result is not None


# ── Auto-initialise the DB when this module is first imported ──────────────────
create_table()