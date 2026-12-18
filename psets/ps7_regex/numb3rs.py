"""CS50P Problem Set 7 — NUMB3RS IPv4 validator."""

from __future__ import annotations

import argparse
import re
import sys
from typing import Sequence

__all__ = ["validate", "main"]

_OCTET = r"(?:25[0-5]|2[0-4]\d|1\d\d|[1-9]\d|\d)"
_IPV4_RE = re.compile(rf"^{_OCTET}\.{_OCTET}\.{_OCTET}\.{_OCTET}$")


def validate(ip: str) -> bool:
    """Return True if ip is a strictly valid dotted-quad IPv4 address (no leading zeros)."""
    if not isinstance(ip, str):
        return False
    return _IPV4_RE.fullmatch(ip) is not None


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point printing True or False for an IPv4 candidate."""
    parser = argparse.ArgumentParser(description="Validate dotted-quad IPv4 address format.")
    parser.add_argument("ip", nargs="?", help="IPv4 address candidate")
    args = parser.parse_args(list(argv) if argv is not None else None)

    try:
        raw = args.ip if args.ip is not None else input("IPv4 Address: " if sys.stdin.isatty() else "")
    except EOFError:
        return 1

    print(validate(raw.strip()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
