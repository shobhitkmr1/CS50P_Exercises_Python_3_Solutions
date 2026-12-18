"""CS50P Week 0 — Making Faces emoticon-to-emoji converter."""

from __future__ import annotations

import argparse
import sys
from typing import Sequence

__all__ = ["EMOTICON_MAP", "convert", "main"]

EMOTICON_MAP: dict[str, str] = {
    ":)": "\U0001F642",
    ":(": "\u2639\uFE0F",
    "^_^": "\U0001F60A",
}


def convert(faces: str) -> str:
    """Replace supported ASCII emoticons (:), :(, ^_^) with Unicode emojis."""
    if not isinstance(faces, str):
        raise TypeError("Input must be a string.")
    result = faces
    for emoticon, emoji in EMOTICON_MAP.items():
        result = result.replace(emoticon, emoji)
    return result


def _configure_utf8_stdout() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point supporting positional text or interactive prompt."""
    _configure_utf8_stdout()
    parser = argparse.ArgumentParser(description="Convert ASCII emoticons into Unicode emojis.")
    parser.add_argument("text", nargs="*", help="Text to convert (prompts interactively if omitted)")
    args = parser.parse_args(list(argv) if argv is not None else None)

    try:
        prompt = "Enter text with emoticons: " if sys.stdin.isatty() else ""
        raw = " ".join(args.text) if args.text else input(prompt)
    except EOFError:
        print("Error: No input provided.")
        return 1

    print(convert(raw))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
