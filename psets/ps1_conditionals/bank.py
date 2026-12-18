"""CS50P Problem Set 1 — Home Federal Savings Bank."""

from __future__ import annotations

import argparse
import sys
from typing import Sequence

__all__ = ["value", "main"]


def value(greeting: str) -> int:
    """Return penalty dollars: 0 if starts with 'hello', 20 if starts with 'h', else 100."""
    if not isinstance(greeting, str):
        raise TypeError("Greeting must be a string.")
    normalized = greeting.strip().lower()
    if normalized.startswith("hello"):
        return 0
    if normalized.startswith("h"):
        return 20
    return 100


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point printing '$<penalty>' for a greeting."""
    parser = argparse.ArgumentParser(description="Compute CS50 Bank greeting penalty.")
    parser.add_argument("greeting", nargs="*", help="Greeting phrase")
    args = parser.parse_args(list(argv) if argv is not None else None)

    try:
        raw = (
            " ".join(args.greeting)
            if args.greeting
            else input("Greeting: " if sys.stdin.isatty() else "")
        )
    except EOFError:
        print("Error: No greeting provided.")
        return 1

    print(f"${value(raw)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
