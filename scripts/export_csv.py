from __future__ import annotations

import csv
from pathlib import Path
from watercount.storage import read_entries, DEFAULT_FILE


def export_csv(src: Path = DEFAULT_FILE, out: Path | None = None) -> Path:
    entries = read_entries(src)
    if out is None:
        out = src.with_suffix(".csv")
    with out.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["timestamp", "ml"])
        for e in entries:
            w.writerow([e.ts, e.ml])
    return out


if __name__ == "__main__":
    p = export_csv()
    print(p)

