"""CS50P Problem Set 6 — Lines of Code counter."""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Sequence

__all__ = ["count_code_lines", "count_file_lines", "main"]


def count_code_lines(source: str) -> int:
    """Count non-blank, non-'#'-comment lines in Python source text."""
    if not isinstance(source, str):
        raise TypeError("Source must be a string.")
    count = 0
    for line in source.splitlines():
        stripped = line.lstrip()
        if not stripped or stripped.startswith("#"):
            continue
        count += 1
    return count


def count_file_lines(path: str | Path) -> int:
    """Validate '.py' file path and return effective code line count."""
    target = Path(path)
    if target.suffix != ".py":
        raise ValueError("Not a Python file (.py required).")
    if not target.is_file():
        raise FileNotFoundError(f"File does not exist: {target}")
    return count_code_lines(target.read_text(encoding="utf-8"))


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point requiring exactly one Python file path."""
    parser = argparse.ArgumentParser(description="Count lines of code in a Python source file.")
    parser.add_argument("path", nargs="?", help="Path to a .py file")
    parser.add_argument("extra", nargs="*", help=argparse.SUPPRESS)
    args = parser.parse_args(list(argv) if argv is not None else None)

    if args.path is None or args.extra:
        msg = "Too few command-line arguments" if args.path is None else "Too many command-line arguments"
        print(msg)
        return 1

    try:
        print(count_file_lines(args.path))
    except (ValueError, FileNotFoundError, OSError) as exc:
        print(exc)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
