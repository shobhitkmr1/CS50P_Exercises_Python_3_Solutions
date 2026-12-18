"""CS50P Problem Set 1 — File Extensions MIME lookup."""

from __future__ import annotations

import argparse
import sys
from typing import Sequence

__all__ = ["MIME_TYPES", "media_type", "main"]

MIME_TYPES: dict[str, str] = {
    ".gif": "image/gif",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".png": "image/png",
    ".pdf": "application/pdf",
    ".txt": "text/plain",
    ".zip": "application/zip",
}


def media_type(filename: str) -> str:
    """Return IANA MIME type for supported file extensions, defaulting to octet-stream."""
    if not isinstance(filename, str):
        raise TypeError("Filename must be a string.")
    normalized = filename.strip().lower()
    for ext, mime in MIME_TYPES.items():
        if normalized.endswith(ext):
            return mime
    return "application/octet-stream"


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point printing the MIME type for a given filename."""
    parser = argparse.ArgumentParser(description="Determine MIME media type from file extension.")
    parser.add_argument("filename", nargs="?", help="File name or path")
    args = parser.parse_args(list(argv) if argv is not None else None)

    try:
        raw = (
            args.filename
            if args.filename is not None
            else input("File name: " if sys.stdin.isatty() else "")
        )
    except EOFError:
        print("Error: No filename provided.")
        return 1

    print(media_type(raw))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
