"""CS50P Problem Set 2 — camelCase to snake_case."""

from __future__ import annotations

import argparse
import sys
from typing import Sequence

__all__ = ["camel_to_snake", "main"]


def camel_to_snake(name: str) -> str:
    """Convert camelCase (or PascalCase) identifier text into snake_case."""
    if not isinstance(name, str):
        raise TypeError("Identifier must be a string.")
    out: list[str] = []
    for idx, ch in enumerate(name.strip()):
        if ch.isupper():
            if idx > 0 and out and out[-1] != "_":
                out.append("_")
            out.append(ch.lower())
        else:
            out.append(ch)
    return "".join(out)


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point converting camelCase input into snake_case."""
    parser = argparse.ArgumentParser(description="Convert camelCase variable names to snake_case.")
    parser.add_argument("name", nargs="?", help="camelCase identifier")
    args = parser.parse_args(list(argv) if argv is not None else None)

    try:
        raw = args.name if args.name is not None else input("camelCase: " if sys.stdin.isatty() else "")
    except EOFError:
        print("Error: No identifier provided.")
        return 1

    print(f"snake_case: {camel_to_snake(raw)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
