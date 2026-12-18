"""CS50P Problem Set 2 — Vanity Plates."""

from __future__ import annotations

import argparse
import sys
from typing import Sequence

__all__ = ["is_valid", "main"]


def is_valid(plate: str) -> bool:
    """Validate Massachusetts-style CS50 vanity license plates."""
    if not isinstance(plate, str):
        return False
    if not (2 <= len(plate) <= 6):
        return False
    if not plate[:2].isascii() or not plate[:2].isalpha():
        return False
    if not plate.isascii() or not plate.isalnum():
        return False

    seen_digit = False
    for ch in plate:
        if ch.isdigit():
            if not seen_digit:
                if ch == "0":
                    return False
                seen_digit = True
        elif seen_digit:
            return False
    return True


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point validating a candidate vanity plate."""
    parser = argparse.ArgumentParser(description="Check CS50 vanity plate rules.")
    parser.add_argument("plate", nargs="?", help="Plate string")
    args = parser.parse_args(list(argv) if argv is not None else None)

    try:
        raw = args.plate if args.plate is not None else input("Plate: " if sys.stdin.isatty() else "")
    except EOFError:
        print("Invalid")
        return 1

    print("Valid" if is_valid(raw.strip()) else "Invalid")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
