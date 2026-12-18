"""CS50P Problem Set 2 — Just setting up my twttr."""

from __future__ import annotations

import argparse
import sys
from typing import Sequence

__all__ = ["VOWELS", "shorten", "main"]

VOWELS: frozenset[str] = frozenset("AEIOUaeiou")


def shorten(word: str) -> str:
    """Return text with all ASCII vowels (A, E, I, O, U) removed."""
    if not isinstance(word, str):
        raise TypeError("Input must be a string.")
    return "".join(ch for ch in word if ch not in VOWELS)


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point stripping vowels from user input."""
    parser = argparse.ArgumentParser(description="Remove vowels from input text.")
    parser.add_argument("text", nargs="*", help="Input string to shorten")
    args = parser.parse_args(list(argv) if argv is not None else None)

    try:
        raw = " ".join(args.text) if args.text else input("Input: " if sys.stdin.isatty() else "")
    except EOFError:
        print("Error: No input provided.")
        return 1

    print(f"Output: {shorten(raw)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
