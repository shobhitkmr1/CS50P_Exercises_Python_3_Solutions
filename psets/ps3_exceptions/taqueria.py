"""CS50P Problem Set 3 — Felipe's Taqueria."""

from __future__ import annotations

import argparse
import sys
from typing import Iterable, Sequence

__all__ = ["MENU", "lookup_price", "process_order", "main"]

MENU: dict[str, float] = {
    "Baja Taco": 4.25,
    "Burrito": 7.50,
    "Bowl": 8.50,
    "Nachos": 11.00,
    "Quesadilla": 8.50,
    "Super Burrito": 8.50,
    "Super Quesadilla": 9.50,
    "Taco": 3.00,
    "Tortilla Salad": 8.00,
}

_NORMALIZED_MENU: dict[str, float] = {k.lower(): v for k, v in MENU.items()}


def lookup_price(item: str) -> float | None:
    """Return item price case-insensitively, or None if not on the menu."""
    if not isinstance(item, str):
        raise TypeError("Menu item must be a string.")
    return _NORMALIZED_MENU.get(item.strip().lower())


def process_order(items: Iterable[str]) -> list[float]:
    """Return running totals after each valid menu item."""
    running = 0.0
    totals: list[float] = []
    for item in items:
        price = lookup_price(item)
        if price is not None:
            running += price
            totals.append(round(running, 2))
    return totals


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point supporting item list args or Ctrl-D interactive session."""
    parser = argparse.ArgumentParser(description="Interactive menu order total calculator.")
    parser.add_argument("items", nargs="*", help="Ordered menu items")
    args = parser.parse_args(list(argv) if argv is not None else None)

    if args.items:
        for total in process_order(args.items):
            print(f"Total: ${total:.2f}")
        return 0

    total = 0.0
    while True:
        try:
            item = input("Item: " if sys.stdin.isatty() else "")
        except EOFError:
            print()
            return 0
        price = lookup_price(item)
        if price is not None:
            total += price
            print(f"Total: ${total:.2f}")


if __name__ == "__main__":
    raise SystemExit(main())
