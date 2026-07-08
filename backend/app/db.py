"""SQLite data access for TaskFlow.

NOTE (demo): `get_tasks` builds SQL with string interpolation, which is a
SQL-injection vulnerability. This is the target of Scenario 4 (security review).
"""
import os
import sqlite3
from typing import List, Optional

DB_PATH = os.path.join(os.path.dirname(__file__), "..", "taskflow.db")

SEED_TASKS = [
    ("Design login screen", "done", "high", "2026-06-20"),
    ("Set up CI pipeline", "todo", "medium", "2026-07-15"),
    ("Fix pagination bug", "in_progress", "high", "2026-07-02"),
    ("Write API documentation", "todo", "low", None),
    ("Review security report", "in_progress", "high", "2026-07-01"),
    ("Add dark mode toggle", "todo", "low", "2026-08-01"),
    ("Migrate to Pydantic v2", "todo", "medium", "2026-07-20"),
    ("Ship release 1.0", "done", "medium", "2026-06-30"),
    ("Refactor board component", "in_progress", "medium", "2026-07-10"),
    ("Onboard new teammate", "todo", "low", "2026-07-25"),
]


def get_conn() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    conn = get_conn()
    cur = conn.cursor()
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'todo',
            priority TEXT NOT NULL DEFAULT 'medium',
            due_date TEXT
        )
        """
    )
    cur.execute("SELECT COUNT(*) AS n FROM tasks")
    if cur.fetchone()["n"] == 0:
        cur.executemany(
            "INSERT INTO tasks (title, status, priority, due_date) VALUES (?, ?, ?, ?)",
            SEED_TASKS,
        )
    conn.commit()
    conn.close()


def get_tasks(status: Optional[str] = None, search: Optional[str] = None) -> List[dict]:
    conn = get_conn()
    cur = conn.cursor()
    # NOTE (demo): string-interpolated SQL — Scenario 4 target.
    query = "SELECT * FROM tasks WHERE 1=1"
    if status:
        query += f" AND status = '{status}'"
    if search:
        query += f" AND title LIKE '%{search}%'"
    query += " ORDER BY id"
    cur.execute(query)
    rows = [dict(row) for row in cur.fetchall()]
    conn.close()
    return rows


def insert_task(
    title: str, status: str, priority: str, due_date: Optional[str]
) -> dict:
    conn = get_conn()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO tasks (title, status, priority, due_date) VALUES (?, ?, ?, ?)",
        (title, status, priority, due_date),
    )
    conn.commit()
    task_id = cur.lastrowid
    cur.execute("SELECT * FROM tasks WHERE id = ?", (task_id,))
    row = dict(cur.fetchone())
    conn.close()
    return row
