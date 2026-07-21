"""
database.py
Simple SQLite storage — logs every resume-job match analysis so you
have a history. SQLite needs zero setup (no server, just a file).
"""

import sqlite3
from datetime import datetime
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "history.db")


def init_db():
    """Create the table if it doesn't already exist. Call this once at startup."""
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS analyses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            job_title TEXT,
            match_score REAL,
            matched_skills TEXT,
            missing_skills TEXT,
            created_at TEXT
        )
    """)
    conn.commit()
    conn.close()


def save_analysis(job_title: str, match_score: float, matched: list, missing: list):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO analyses (job_title, match_score, matched_skills, missing_skills, created_at) "
        "VALUES (?, ?, ?, ?, ?)",
        (job_title, match_score, ", ".join(matched), ", ".join(missing), datetime.now().isoformat()),
    )
    conn.commit()
    conn.close()


def get_history():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("SELECT job_title, match_score, created_at FROM analyses ORDER BY id DESC")
    rows = cur.fetchall()
    conn.close()
    return rows


if __name__ == "__main__":
    init_db()
    save_analysis("Test Job", 72.5, ["python", "sql"], ["java", "aws"])
    print(get_history())
