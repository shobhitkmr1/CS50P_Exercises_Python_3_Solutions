"""CS50P Problem Set 3 — Outdated middle-endian to ISO-8601 converter."""

from __future__ import annotations

import argparse
from datetime import date
import re
import sys
from typing import Sequence

__all__ = ["MONTHS", "to_iso_date", "main"]

MONTHS: tuple[str, ...] = (
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December",
)

_MONTH_INDEX: dict[str, int] = {name.lower(): idx for idx, name in enumerate(MONTHS, start=1)}
_NUMERIC_RE = re.compile(r"^\s*(\d{1,2})/(\d{1,2})/(\d{1,4})\s*$")
_TEXTUAL_RE = re.compile(r"^\s*([A-Za-z]+)\s+(\d{1,2}),\s*(\d{1,4})\s*$")


def to_iso_date(raw: str) -> str:
    """Convert 'M/D/YYYY' or 'Month D, YYYY' date strings into ISO 'YYYY-MM-DD'."""
    if not isinstance(raw, str):
        raise TypeError("Date input must be a string.")
    num_match = _NUMERIC_RE.match(raw)
    if num_match:
        month, day, year = (int(num_match.group(1)), int(num_match.group(2)), int(num_match.group(3)))
    else:
        txt_match = _TEXTUAL_RE.match(raw)
        if not txt_match:
            raise ValueError(f"Unsupported date format: {raw!r}")
        month_name = txt_match.group(1).lower()
        if month_name not in _MONTH_INDEX:
            raise ValueError(f"Unknown month: {txt_match.group(1)!r}")
        month = _MONTH_INDEX[month_name]
        day = int(txt_match.group(2))
        year = int(txt_match.group(3))

    return date(year, month, day).isoformat()


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point supporting direct date arg or interactive reprompt loop."""
    parser = argparse.ArgumentParser(description="Convert middle-endian dates into ISO 8601 (YYYY-MM-DD).")
    parser.add_argument("date", nargs="*", help="Date in 'M/D/YYYY' or 'Month D, YYYY' format")
    args = parser.parse_args(list(argv) if argv is not None else None)

    if args.date:
        try:
            print(to_iso_date(" ".join(args.date)))
        except (TypeError, ValueError) as exc:
            print(f"Error: {exc}")
            return 1
        return 0

    while True:
        try:
            raw = input("Date: " if sys.stdin.isatty() else "")
            iso = to_iso_date(raw)
        except EOFError:
            return 1
        except ValueError:
            continue
        print(iso)
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
