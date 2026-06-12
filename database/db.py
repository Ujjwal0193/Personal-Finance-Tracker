import sqlite3
import os
from flask import g
from werkzeug.security import generate_password_hash

DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "expenses.db")


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DB_PATH)
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")
    return g.db


def close_db(e=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    db = sqlite3.connect(DB_PATH)
    db.execute("PRAGMA foreign_keys = ON")
    db.executescript("""
        CREATE TABLE IF NOT EXISTS users (
            id            INTEGER PRIMARY KEY AUTOINCREMENT,
            name          TEXT    NOT NULL,
            email         TEXT    NOT NULL UNIQUE,
            password_hash TEXT    NOT NULL,
            created_at    TEXT    DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS expenses (
            id         INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id    INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
            title      TEXT    NOT NULL,
            amount     REAL    NOT NULL,
            category   TEXT    NOT NULL,
            date       TEXT    NOT NULL,
            note       TEXT,
            created_at TEXT    DEFAULT CURRENT_TIMESTAMP
        );
    """)
    db.commit()
    db.close()


def seed_db():
    db = sqlite3.connect(DB_PATH)
    db.execute("PRAGMA foreign_keys = ON")

    count = db.execute("SELECT COUNT(*) FROM users").fetchone()[0]
    if count > 0:
        db.close()
        return

    db.execute(
        "INSERT INTO users (name, email, password_hash) VALUES (?, ?, ?)",
        ("Demo User", "demo@example.com", generate_password_hash("password123")),
    )
    user_id = db.execute("SELECT last_insert_rowid()").fetchone()[0]

    expenses = [
        (user_id, "Groceries",       1850.00, "Food",          "2026-06-01", "Weekly groceries"),
        (user_id, "Metro card",       500.00, "Transport",     "2026-06-03", None),
        (user_id, "Netflix",          649.00, "Entertainment", "2026-06-05", "Monthly subscription"),
        (user_id, "Electricity bill", 1200.00, "Utilities",    "2026-06-07", None),
        (user_id, "Dinner out",       780.00, "Food",          "2026-06-10", "Birthday dinner"),
    ]
    db.executemany(
        "INSERT INTO expenses (user_id, title, amount, category, date, note) VALUES (?,?,?,?,?,?)",
        expenses,
    )
    db.commit()
    db.close()
