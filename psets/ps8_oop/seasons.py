"""CS50P Problem Set 8 — Seasons of Love."""

from __future__ import annotations

import argparse
from datetime import date
import sys
from typing import Sequence

__all__ = ["minutes_since_birth", "number_to_words", "format_age_minutes", "main"]

_ONES = (
    "zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine",
    "ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen",
    "seventeen", "eighteen", "nineteen",
)
_TENS = ("", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety")
_SCALES = ("", "thousand", "million", "billion", "trillion")


def _hundreds_to_words(chunk: int) -> str:
    parts: list[str] = []
    if chunk >= 100:
        parts.append(f"{_ONES[chunk // 100]} hundred")
        chunk %= 100
    if chunk >= 20:
        tens_word = _TENS[chunk // 10]
        ones = chunk % 10
        parts.append(f"{tens_word}-{_ONES[ones]}" if ones else tens_word)
    elif chunk > 0:
        parts.append(_ONES[chunk])
    return " ".join(parts)


def number_to_words(n: int) -> str:
    """Convert non-negative integer into English cardinal words without 'and'."""
    if isinstance(n, bool) or not isinstance(n, int) or n < 0:
        raise ValueError("Number must be a non-negative integer.")
    if n == 0:
        return "zero"

    groups: list[str] = []
    scale_idx = 0
    rem = n
    while rem > 0:
        if scale_idx >= len(_SCALES):
            raise ValueError("Number exceeds supported scale.")
        chunk = rem % 1000
        if chunk > 0:
            chunk_words = _hundreds_to_words(chunk)
            scale = _SCALES[scale_idx]
            groups.append(f"{chunk_words} {scale}".strip())
        rem //= 1000
        scale_idx += 1

    return ", ".join(reversed(groups))


def minutes_since_birth(birth_iso: str, reference_date: date | None = None) -> int:
    """Compute non-negative elapsed minutes from YYYY-MM-DD birth date to today."""
    if not isinstance(birth_iso, str):
        raise TypeError("Birth date must be a string in YYYY-MM-DD format.")
    born = date.fromisoformat(birth_iso.strip())
    today = reference_date if reference_date is not None else date.today()
    if born > today:
        raise ValueError("Birth date cannot be in the future.")
    return (today - born).days * 1440


def format_age_minutes(birth_iso: str, reference_date: date | None = None) -> str:
    """Format elapsed age in minutes as capitalized English words."""
    mins = minutes_since_birth(birth_iso, reference_date=reference_date)
    words = number_to_words(mins)
    return f"{words[:1].upper()}{words[1:]} minutes"


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point taking optional YYYY-MM-DD birth date arg or interactive prompt."""
    parser = argparse.ArgumentParser(description="Convert age since YYYY-MM-DD birth date into words.")
    parser.add_argument("birth_date", nargs="?", help="Date of birth (YYYY-MM-DD)")
    args = parser.parse_args(list(argv) if argv is not None else None)

    try:
        raw = (
            args.birth_date
            if args.birth_date is not None
            else input("Date of Birth: " if sys.stdin.isatty() else "")
        )
        print(format_age_minutes(raw))
    except (EOFError, TypeError, ValueError) as exc:
        print(f"Invalid date: {exc}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
