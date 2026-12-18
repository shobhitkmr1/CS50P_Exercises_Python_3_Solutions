"""CS50P Problem Set 0 — Tip Calculator."""

from __future__ import annotations

import argparse
import sys
from typing import Sequence

__all__ = ["dollars_to_float", "percent_to_float", "compute_tip", "main"]


def dollars_to_float(dollars: str) -> float:
    """Convert '$##.##' currency string into a non-negative float."""
    if not isinstance(dollars, str):
        raise TypeError("Dollars value must be a string.")
    cleaned = dollars.strip().removeprefix("$")
    amount = float(cleaned)
    if amount < 0:
        raise ValueError("Meal cost cannot be negative.")
    return amount


def percent_to_float(percent: str) -> float:
    """Convert '##%' percentage string into a fractional multiplier."""
    if not isinstance(percent, str):
        raise TypeError("Percent value must be a string.")
    cleaned = percent.strip().removesuffix("%")
    rate = float(cleaned)
    if rate < 0:
        raise ValueError("Tip percentage cannot be negative.")
    return rate / 100.0


def compute_tip(dollars: str, percent: str) -> float:
    """Calculate dollar tip from formatted meal cost and percentage strings."""
    return dollars_to_float(dollars) * percent_to_float(percent)


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point accepting optional cost/percent arguments or prompts."""
    parser = argparse.ArgumentParser(description="Compute restaurant tip from dollar cost and percentage.")
    parser.add_argument("dollars", nargs="?", help="Meal cost (e.g. $50.00)")
    parser.add_argument("percent", nargs="?", help="Tip percentage (e.g. 15%%)")
    args = parser.parse_args(list(argv) if argv is not None else None)

    try:
        raw_dollars = (
            args.dollars
            if args.dollars is not None
            else input("How much was the meal? " if sys.stdin.isatty() else "")
        )
        raw_percent = (
            args.percent
            if args.percent is not None
            else input("What percentage would you like to tip? " if sys.stdin.isatty() else "")
        )
        tip = compute_tip(raw_dollars, raw_percent)
    except EOFError:
        print("Error: Incomplete input.")
        return 1
    except (TypeError, ValueError) as exc:
        print(f"Error: {exc}")
        return 1

    print(f"Leave ${tip:.2f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
