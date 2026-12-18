"""CS50P Week 0 — Hello World exercise."""

from __future__ import annotations

import argparse
from typing import Sequence

__all__ = ["greet", "main"]


def greet(target: str = "World") -> str:
    """Return a greeting phrase for a non-blank target name."""
    if not isinstance(target, str):
        raise TypeError("Target must be a string.")
    cleaned = target.strip()
    if not cleaned:
        raise ValueError("Target name cannot be blank.")
    return f"Hello {cleaned}"


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point supporting an optional positional name argument."""
    parser = argparse.ArgumentParser(description="Print a CS50 greeting message.")
    parser.add_argument("name", nargs="?", default="World", help="Name to greet (default: World)")
    args = parser.parse_args(list(argv) if argv is not None else None)
    try:
        print(greet(args.name))
    except (TypeError, ValueError) as exc:
        print(f"Error: {exc}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
