from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Iterable, List, Tuple

from .storage import Entry


def _to_day(ts: str) -> str:
    dt = datetime.fromisoformat(ts)
    return dt.astimezone(timezone.utc).date().isoformat()


def today_total(entries: Iterable[Entry]) -> int:
    today = datetime.now(timezone.utc).date().isoformat()
    return sum(e.ml for e in entries if _to_day(e.ts) == today)


def recent(entries: List[Entry], n: int = 10) -> List[Entry]:
    return entries[-n:]


@dataclass
class DayStat:
    day: str
    total: int


def weekly(entries: Iterable[Entry]) -> List[DayStat]:
    by_day: defaultdict[str, int] = defaultdict(int)
    for e in entries:
        by_day[_to_day(e.ts)] += e.ml
    items: List[Tuple[str, int]] = sorted(by_day.items())[-7:]
    return [DayStat(day=k, total=v) for k, v in items]

