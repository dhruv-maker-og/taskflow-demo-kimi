"""Business logic for TaskFlow.

NOTE (demo): `paginate` contains an off-by-one bug. Two tests in
tests/test_tasks.py fail because of it. This is the target of
Scenario 2 (bug fix from a failing test).
"""
from typing import List, Optional

from . import db


def paginate(items: list, page: int = 1, page_size: int = 20) -> list:
    # BUG (demo): should be (page - 1) * page_size for 1-based pages.
    start = page * page_size
    end = start + page_size
    return items[start:end]


def list_tasks(
    status: Optional[str] = None,
    search: Optional[str] = None,
    page: Optional[int] = None,
    page_size: Optional[int] = None,
) -> List[dict]:
    rows = db.get_tasks(status=status, search=search)
    if page is None or page_size is None:
        return rows
    return paginate(rows, page=page, page_size=page_size)


def create_task(payload) -> dict:
    due = payload.due_date.isoformat() if payload.due_date else None
    return db.insert_task(payload.title, payload.status, payload.priority, due)
