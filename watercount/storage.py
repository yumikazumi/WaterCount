from __future__ import annotations

import json
import os
from dataclasses import dataclass, asdict
from datetime import datetime, timezone
from pathlib import Path
from typing import List


DEFAULT_DIR = Path(os.path.expanduser("~/.local/share/watercount"))
DEFAULT_FILE = DEFAULT_DIR / "log.json"


@dataclass
class Entry:
    ts: str  # ISO8601
    ml: int


def _ensure_dir(p: Path) -> None:
    p.mkdir(parents=True, exist_ok=True)


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def read_entries(path: Path = DEFAULT_FILE) -> List[Entry]:
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8") as f:
        data = json.load(f)
    return [Entry(**e) for e in data]


def write_entries(entries: List[Entry], path: Path = DEFAULT_FILE) -> None:
    _ensure_dir(path.parent)
    with path.open("w", encoding="utf-8") as f:
        json.dump([asdict(e) for e in entries], f, indent=2)


def append_entry(ml: int, path: Path = DEFAULT_FILE) -> Entry:
    entries = read_entries(path)
    e = Entry(ts=now_iso(), ml=ml)
    entries.append(e)
    write_entries(entries, path)
    return e

