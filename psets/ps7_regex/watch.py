"""CS50P Problem Set 7 — Watch on YouTube embed URL extractor."""

from __future__ import annotations

import argparse
import re
import sys
from typing import Sequence

__all__ = ["parse", "main"]

_IFRAME_RE = re.compile(
    r"""<iframe\b[^>]*\bsrc=["']https?://(?:www\.)?youtube\.com/embed/([A-Za-z0-9_-]+)["'][^>]*>""",
    re.IGNORECASE,
)


def parse(html: str) -> str | None:
    """Extract YouTube video ID from an HTML <iframe> embed tag and return short youtu.be URL."""
    if not isinstance(html, str):
        return None
    match = _IFRAME_RE.search(html)
    if not match:
        return None
    return f"https://youtu.be/{match.group(1)}"


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point extracting a shortened youtu.be URL from HTML."""
    parser = argparse.ArgumentParser(description="Extract shortened YouTube URL from iframe HTML.")
    parser.add_argument("html", nargs="*", help="HTML snippet containing iframe tag")
    args = parser.parse_args(list(argv) if argv is not None else None)

    try:
        raw = " ".join(args.html) if args.html else input("HTML: " if sys.stdin.isatty() else "")
    except EOFError:
        return 1

    print(parse(raw))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
