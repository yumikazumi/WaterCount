from __future__ import annotations

import argparse
from typing import Optional

from . import storage
from .logic import today_total, recent, weekly


def _parse_args(argv: Optional[list[str]] = None) -> argparse.Namespace:
    p = argparse.ArgumentParser(prog="watercount", description="Track daily water intake")
    sub = p.add_subparsers(dest="cmd", required=True)

    a = sub.add_parser("add", help="Add water amount")
    a.add_argument("ml", type=int, nargs="?", help="milliliters to add")
    a.add_argument("--cups", type=float, default=0.0, help="cups to add (1 cup = 250 ml)")

    sub.add_parser("today", help="Show today total")
    sub.add_parser("log", help="List recent entries")
    sub.add_parser("stats", help="Weekly totals")
    cfg = sub.add_parser("path", help="Show data file location")

    return p.parse_args(argv)


def main(argv: Optional[list[str]] = None) -> int:
    ns = _parse_args(argv)
    if ns.cmd == "add":
        ml = (ns.ml or 0) + int(round(ns.cups * 250))
        if ml <= 0:
            print("Nothing to add.")
            return 1
        e = storage.append_entry(ml)
        print(f"Added {ml} ml at {e.ts}")
        return 0

    entries = storage.read_entries()
    if ns.cmd == "today":
        print(today_total(entries))
        return 0
    if ns.cmd == "path":
        print(storage.DEFAULT_FILE)
        return 0
    if ns.cmd == "log":
        for e in recent(entries):
            print(f"{e.ts} {e.ml} ml")
        return 0
    if ns.cmd == "stats":
        for s in weekly(entries):
            print(f"{s.day}: {s.total} ml")
        return 0

    return 1


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
