"""CS50P Week 0 — Playback Speed delimiter replacement utility."""

from __future__ import annotations

import argparse
import sys
from typing import Sequence

__all__ = [
    "slow_down",
    "spaces_to_underscores",
    "underscores_to_spaces",
    "format_playback",
    "main",
]


def _require_str(text: str, label: str = "Input") -> str:
    if not isinstance(text, str):
        raise TypeError(f"{label} must be a string.")
    return text


def slow_down(text: str, separator: str = "...") -> str:
    """Replace spaces in text with a slow-playback delimiter ('...')."""
    return _require_str(text).replace(" ", _require_str(separator, "Separator"))


def spaces_to_underscores(text: str) -> str:
    """Replace spaces with underscores."""
    return _require_str(text).replace(" ", "_")


def underscores_to_spaces(text: str) -> str:
    """Replace underscores with spaces."""
    return _require_str(text).replace("_", " ")


def format_playback(text: str) -> tuple[str, str, str]:
    """Return (slow_down, spaces_to_underscores, underscores_to_spaces) outputs."""
    validated = _require_str(text)
    return (
        slow_down(validated),
        spaces_to_underscores(validated),
        underscores_to_spaces(validated),
    )


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point supporting positional text or interactive prompt."""
    parser = argparse.ArgumentParser(description="Format text separators for CS50 Playback Speed.")
    parser.add_argument("text", nargs="*", help="Text to transform (prompts interactively if omitted)")
    args = parser.parse_args(list(argv) if argv is not None else None)

    try:
        prompt = "Enter text: " if sys.stdin.isatty() else ""
        raw = " ".join(args.text) if args.text else input(prompt)
    except EOFError:
        print("Error: No input provided.")
        return 1

    slowed, underscored, spaced = format_playback(raw)
    print(slowed)
    print(underscored)
    print(spaced)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
