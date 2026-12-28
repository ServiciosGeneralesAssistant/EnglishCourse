"""Capa de acceso a datos. SQLite puro, sin ORM (YAGNI: la app es
de un solo usuario local, un ORM completo seria sobre-ingenieria)."""
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "data.db"

SCHEMA = """
CREATE TABLE IF NOT EXISTS phrases (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    level TEXT NOT NULL,
    category TEXT NOT NULL,
    type TEXT NOT NULL,
    english TEXT NOT NULL,
    spanish TEXT NOT NULL,
    example_en TEXT,
    example_es TEXT,
    notes TEXT
);

CREATE TABLE IF NOT EXISTS progress (
    phrase_id INTEGER PRIMARY KEY REFERENCES phrases(id),
    box INTEGER NOT NULL DEFAULT 0,
    next_review TEXT NOT NULL,
    correct_count INTEGER NOT NULL DEFAULT 0,
    wrong_count INTEGER NOT NULL DEFAULT 0,
    last_seen TEXT
);

CREATE TABLE IF NOT EXISTS user_stats (
    id INTEGER PRIMARY KEY CHECK (id = 1),
    current_level TEXT NOT NULL DEFAULT 'A2',
    streak INTEGER NOT NULL DEFAULT 0,
    xp INTEGER NOT NULL DEFAULT 0,
    last_practice_date TEXT
);

CREATE TABLE IF NOT EXISTS speaking_attempts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    phrase_id INTEGER REFERENCES phrases(id),
    heard_text TEXT,
    score REAL,
    created_at TEXT
);
"""


def get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_schema(conn: sqlite3.Connection) -> None:
    conn.executescript(SCHEMA)
    conn.execute(
        """INSERT OR IGNORE INTO user_stats
           (id, current_level, streak, xp, last_practice_date)
           VALUES (1, 'A2', 0, 0, NULL)"""
    )
    conn.commit()
