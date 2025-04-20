from watercount.logic import today_total, weekly
from watercount.storage import Entry


def make(ts: str, ml: int) -> Entry:
    return Entry(ts=ts, ml=ml)


def test_today_total_zeros_for_empty():
    assert today_total([]) == 0


def test_weekly_accumulates_by_day():
    entries = [
        make("2025-04-20T10:00:00+00:00", 100),
        make("2025-04-20T11:00:00+00:00", 150),
        make("2025-04-21T09:00:00+00:00", 200),
    ]
    stats = weekly(entries)
    days = {s.day: s.total for s in stats}
    assert days["2025-04-20"] == 250
    assert days["2025-04-21"] == 200

