"""CS50P Problem Set 3 — Grocery List."""

from __future__ import annotations

import argparse
from collections import Counter
import sys
from typing import Iterable, Sequence

__all__ = ["summarize_items", "main"]


def summarize_items(items: Iterable[str]) -> list[tuple[int, str]]:
    """Tally non-blank items case-insensitively and return sorted (count, UPPER_ITEM) pairs."""
    counts: Counter[str] = Counter()
    for item in items:
        if not isinstance(item, str):
            raise TypeError("Grocery item must be a string.")
        cleaned = item.strip().upper()
        if cleaned:
            counts[cleaned] += 1
    return [(counts[key], key) for key in sorted(counts)]


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point reading items from args or stdin until EOF."""
    parser = argparse.ArgumentParser(description="Tally and alphabetically sort grocery items.")
    parser.add_argument("items", nargs="*", help="Grocery items")
    args = parser.parse_args(list(argv) if argv is not None else None)

    if args.items:
        collected = list(args.items)
    else:
        collected = []
        while True:
            try:
                collected.append(input())
            except EOFError:
                break

    for count, name in summarize_items(collected):
        print(f"{count} {name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
