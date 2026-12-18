"""CS50P Problem Set 1 — Meal Time."""

from __future__ import annotations

import argparse
import re
import sys
from typing import Sequence

__all__ = ["convert", "classify_meal", "main"]

_TIME_RE = re.compile(r"^\s*(\d{1,2}):(\d{2})(?:\s*(a\.?m\.?|p\.?m\.?))?\s*$", re.IGNORECASE)


def convert(time: str) -> float:
    """Convert 24-hour 'H:MM' or 12-hour 'H:MM a.m./p.m.' into fractional hours."""
    if not isinstance(time, str):
        raise TypeError("Time must be a string.")
    match = _TIME_RE.match(time)
    if not match:
        raise ValueError(f"Invalid time format: {time!r}")
    hours = int(match.group(1))
    minutes = int(match.group(2))
    meridiem = match.group(3)

    if not (0 <= minutes < 60):
        raise ValueError("Minutes must be in [0, 59].")

    if meridiem is not None:
        if not (1 <= hours <= 12):
            raise ValueError("12-hour clock hours must be in [1, 12].")
        suffix = meridiem.replace(".", "").lower()
        if suffix == "am" and hours == 12:
            hours = 0
        elif suffix == "pm" and hours != 12:
            hours += 12
    else:
        if not (0 <= hours <= 23):
            raise ValueError("24-hour clock hours must be in [0, 23].")

    return hours + minutes / 60.0


def classify_meal(hours: float) -> str | None:
    """Return 'breakfast time', 'lunch time', 'dinner time', or None."""
    if 7.0 <= hours <= 8.0:
        return "breakfast time"
    if 12.0 <= hours <= 13.0:
        return "lunch time"
    if 18.0 <= hours <= 19.0:
        return "dinner time"
    return None


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point printing the meal window matching the given time."""
    parser = argparse.ArgumentParser(description="Classify meal window for a 24h or 12h time string.")
    parser.add_argument("time", nargs="*", help="Time string such as '7:30' or '7:30 a.m.'")
    args = parser.parse_args(list(argv) if argv is not None else None)

    try:
        raw = (
            " ".join(args.time)
            if args.time
            else input("What time is it? " if sys.stdin.isatty() else "")
        )
        hours = convert(raw)
    except EOFError:
        print("Error: No time input provided.")
        return 1
    except (TypeError, ValueError) as exc:
        print(f"Error: {exc}")
        return 1

    meal = classify_meal(hours)
    if meal is not None:
        print(meal)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
