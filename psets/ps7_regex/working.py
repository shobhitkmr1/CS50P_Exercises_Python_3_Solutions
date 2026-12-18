"""CS50P Problem Set 7 — Working 9 to 5 schedule converter."""

from __future__ import annotations

import argparse
import re
import sys
from typing import Sequence

__all__ = ["convert", "main"]

_RANGE_RE = re.compile(
    r"^\s*(\d{1,2})(?::(\d{2}))?\s+(AM|PM)\s+to\s+(\d{1,2})(?::(\d{2}))?\s+(AM|PM)\s*$"
)


def _to_24h(hour_str: str, min_str: str | None, period: str) -> str:
    hour = int(hour_str)
    minute = int(min_str) if min_str is not None else 0
    if not (1 <= hour <= 12):
        raise ValueError(f"12-hour value out of range: {hour}")
    if not (0 <= minute < 60):
        raise ValueError(f"Minute value out of range: {minute}")
    if period == "AM":
        hour24 = 0 if hour == 12 else hour
    else:
        hour24 = 12 if hour == 12 else hour + 12
    return f"{hour24:02d}:{minute:02d}"


def convert(schedule: str) -> str:
    """Convert '9:00 AM to 5:00 PM' (or '9 AM to 5 PM') into 24-hour '09:00 to 17:00'."""
    if not isinstance(schedule, str):
        raise TypeError("Schedule must be a string.")
    match = _RANGE_RE.fullmatch(schedule)
    if not match:
        raise ValueError(f"Invalid 12-hour range format: {schedule!r}")
    start_24 = _to_24h(match.group(1), match.group(2), match.group(3))
    end_24 = _to_24h(match.group(4), match.group(5), match.group(6))
    return f"{start_24} to {end_24}"


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point converting 12-hour shift text to 24-hour format."""
    parser = argparse.ArgumentParser(description="Convert 12-hour work schedules to 24-hour format.")
    parser.add_argument("hours", nargs="*", help="Schedule e.g. '9:00 AM to 5:00 PM'")
    args = parser.parse_args(list(argv) if argv is not None else None)

    try:
        raw = " ".join(args.hours) if args.hours else input("Hours: " if sys.stdin.isatty() else "")
        print(convert(raw))
    except (EOFError, TypeError, ValueError) as exc:
        print(f"Error: {exc}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
