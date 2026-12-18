"""CS50P Week 0 — Indoor Voice case transformation utility."""

from __future__ import annotations

import argparse
import sys
from typing import Sequence

__all__ = ["to_indoor_voice", "to_uppercase", "transform_voice", "main"]


def _require_str(text: str) -> str:
    if not isinstance(text, str):
        raise TypeError("Input must be a string.")
    return text


def to_indoor_voice(text: str) -> str:
    """Convert text to lowercase ('indoor voice')."""
    return _require_str(text).lower()


def to_uppercase(text: str) -> str:
    """Convert text to uppercase."""
    return _require_str(text).upper()


def transform_voice(text: str) -> tuple[str, str]:
    """Return (lowercase, uppercase) representations of text."""
    validated = _require_str(text)
    return validated.lower(), validated.upper()


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point supporting positional text or interactive prompt."""
    parser = argparse.ArgumentParser(description="Convert text to lowercase indoor voice and uppercase.")
    parser.add_argument("text", nargs="*", help="Text to transform (prompts interactively if omitted)")
    args = parser.parse_args(list(argv) if argv is not None else None)

    try:
        prompt = "Enter some input: " if sys.stdin.isatty() else ""
        raw = " ".join(args.text) if args.text else input(prompt)
    except EOFError:
        print("Error: No input provided.")
        return 1

    lower_text, upper_text = transform_voice(raw)
    print(f"Convert into Lowercase: {lower_text}")
    print(f"Convert into Uppercase: {upper_text}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
