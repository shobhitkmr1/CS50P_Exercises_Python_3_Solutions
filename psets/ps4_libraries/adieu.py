"""CS50P Problem Set 4 — Adieu, Adieu."""

from __future__ import annotations

import argparse
import sys
from typing import Sequence

__all__ = ["farewell", "main"]


def farewell(names: Sequence[str]) -> str:
    """Format an English Oxford-comma farewell sentence matching CS50 Adieu spec."""
    cleaned = [n.strip() for n in names if isinstance(n, str) and n.strip()]
    if not cleaned:
        raise ValueError("At least one non-blank name is required.")
    if len(cleaned) == 1:
        joined = cleaned[0]
    elif len(cleaned) == 2:
        joined = f"{cleaned[0]} and {cleaned[1]}"
    else:
        joined = f"{', '.join(cleaned[:-1])}, and {cleaned[-1]}"
    return f"Adieu, adieu, to {joined}"


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point collecting names from args or stdin until EOF."""
    parser = argparse.ArgumentParser(description="Format Sound of Music farewells.")
    parser.add_argument("names", nargs="*", help="Names to bid farewell")
    args = parser.parse_args(list(argv) if argv is not None else None)

    if args.names:
        names = list(args.names)
    else:
        names = []
        while True:
            try:
                names.append(input("Name: " if sys.stdin.isatty() else ""))
            except EOFError:
                print()
                break

    try:
        print(farewell(names))
    except ValueError as exc:
        print(f"Error: {exc}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
