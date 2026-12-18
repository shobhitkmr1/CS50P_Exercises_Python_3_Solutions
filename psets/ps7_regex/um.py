"""CS50P Problem Set 7 — Regular, um, Expressions."""

from __future__ import annotations

import argparse
import re
import sys
from typing import Sequence

__all__ = ["count", "main"]

_UM_RE = re.compile(r"\bum\b", re.IGNORECASE)


def count(text: str) -> int:
    """Count standalone word occurrences of 'um' case-insensitively."""
    if not isinstance(text, str):
        raise TypeError("Text must be a string.")
    return len(_UM_RE.findall(text))


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point counting standalone 'um' tokens."""
    parser = argparse.ArgumentParser(description="Count standalone 'um' occurrences in text.")
    parser.add_argument("text", nargs="*", help="Input sentence")
    args = parser.parse_args(list(argv) if argv is not None else None)

    try:
        raw = " ".join(args.text) if args.text else input("Text: " if sys.stdin.isatty() else "")
    except EOFError:
        return 1

    print(count(raw))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
