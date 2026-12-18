"""CS50P Problem Set 2 — Nutrition Facts."""

from __future__ import annotations

import argparse
import sys
from typing import Sequence

__all__ = ["FRUIT_CALORIES", "get_calories", "main"]

FRUIT_CALORIES: dict[str, int] = {
    "apple": 130,
    "avocado": 50,
    "banana": 110,
    "cantaloupe": 50,
    "grapefruit": 60,
    "grapes": 90,
    "honeydew melon": 50,
    "kiwifruit": 90,
    "lemon": 15,
    "lime": 20,
    "nectarine": 60,
    "orange": 80,
    "peach": 60,
    "pear": 100,
    "pineapple": 50,
    "plums": 70,
    "strawberries": 50,
    "sweet cherries": 100,
    "tangerine": 50,
    "watermelon": 80,
}


def get_calories(fruit: str) -> int | None:
    """Return calories per serving for top-20 FDA fruits (case-insensitive), or None."""
    if not isinstance(fruit, str):
        raise TypeError("Fruit name must be a string.")
    return FRUIT_CALORIES.get(fruit.strip().lower())


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point displaying calorie count if the fruit is on the FDA list."""
    parser = argparse.ArgumentParser(description="Look up FDA raw fruit calorie counts.")
    parser.add_argument("item", nargs="*", help="Fruit name (case-insensitive)")
    args = parser.parse_args(list(argv) if argv is not None else None)

    try:
        raw = " ".join(args.item) if args.item else input("Item: " if sys.stdin.isatty() else "")
    except EOFError:
        return 1

    calories = get_calories(raw)
    if calories is not None:
        print(f"Calories: {calories}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
