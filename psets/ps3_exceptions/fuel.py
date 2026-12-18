"""CS50P Problem Set 3 — Fuel Gauge."""

from __future__ import annotations

import argparse
import sys
from typing import Sequence

__all__ = ["convert", "gauge", "main"]


def convert(fraction: str) -> int:
    """Parse 'X/Y' integers (0 <= X <= Y, Y > 0) and return nearest rounded percentage."""
    if not isinstance(fraction, str):
        raise TypeError("Fraction must be a string.")
    parts = fraction.strip().split("/")
    if len(parts) != 2:
        raise ValueError("Expected 'X/Y' integer fraction.")
    x = int(parts[0])
    y = int(parts[1])
    if y == 0:
        raise ZeroDivisionError("Denominator cannot be zero.")
    if x < 0 or y < 0 or x > y:
        raise ValueError("Fraction must be within [0, 1] with non-negative integers.")
    return round((x / y) * 100)


def gauge(percentage: int) -> str:
    """Format rounded percentage into 'E', 'F', or '<n>%'."""
    if isinstance(percentage, bool) or not isinstance(percentage, int):
        raise TypeError("Percentage must be an integer.")
    if percentage <= 1:
        return "E"
    if percentage >= 99:
        return "F"
    return f"{percentage}%"


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point supporting direct fraction arg or interactive reprompt loop."""
    parser = argparse.ArgumentParser(description="Convert 'X/Y' fuel fraction into gauge indicator.")
    parser.add_argument("fraction", nargs="?", help="Fraction formatted as X/Y")
    args = parser.parse_args(list(argv) if argv is not None else None)

    if args.fraction is not None:
        try:
            print(gauge(convert(args.fraction)))
        except (TypeError, ValueError, ZeroDivisionError) as exc:
            print(f"Error: {exc}")
            return 1
        return 0

    while True:
        try:
            raw = input("Fraction: " if sys.stdin.isatty() else "")
            pct = convert(raw)
        except EOFError:
            return 1
        except (ValueError, ZeroDivisionError):
            continue
        print(gauge(pct))
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
