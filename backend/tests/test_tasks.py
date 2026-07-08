"""Tests for TaskFlow services.

NOTE (demo): the first two tests FAIL against the baseline because of the
off-by-one bug in services.paginate. Scenario 2 is to make them pass.
"""
from app.services import paginate


def test_paginate_first_page_returns_first_items():
    items = list(range(1, 51))  # 1..50
    result = paginate(items, page=1, page_size=10)
    assert result == list(range(1, 11))  # expect [1..10]


def test_paginate_second_page_returns_next_items():
    items = list(range(1, 51))
    result = paginate(items, page=2, page_size=10)
    assert result == list(range(11, 21))  # expect [11..20]


def test_paginate_respects_page_size():
    items = list(range(1, 51))
    assert len(paginate(items, page=1, page_size=5)) == 5
