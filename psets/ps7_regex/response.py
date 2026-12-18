"""CS50P Problem Set 7 — Response Validation (email syntax validator)."""

from __future__ import annotations

import argparse
import re
import sys
from typing import Sequence

__all__ = ["is_valid_email", "classify", "main"]

_EMAIL_RE = re.compile(
    r"^[A-Za-z0-9.!#$%&'*+/=?^_`{|}~-]+@"
    r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?"
    r"(?:\.[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?)+$"
)


def is_valid_email(email: str) -> bool:
    """Validate email syntax cleanly without consecutive dots or leading/trailing dots."""
    if not isinstance(email, str):
        return False
    candidate = email.strip()
    if not candidate or len(candidate) > 254 or ".." in candidate:
        return False
    local, _, domain = candidate.partition("@")
    if not local or not domain or len(local) > 64 or local.startswith(".") or local.endswith("."):
        return False
    tld = domain.rsplit(".", 1)[-1]
    if len(tld) < 2 or not tld.isalpha():
        return False
    return _EMAIL_RE.fullmatch(candidate) is not None


def classify(email: str) -> str:
    """Return 'Valid' or 'Invalid' per CS50P Response Validation spec."""
    return "Valid" if is_valid_email(email) else "Invalid"


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point classifying email validity."""
    parser = argparse.ArgumentParser(description="Validate an email address.")
    parser.add_argument("email", nargs="?", help="Email address candidate")
    args = parser.parse_args(list(argv) if argv is not None else None)

    try:
        raw = (
            args.email
            if args.email is not None
            else input("What's your email address? " if sys.stdin.isatty() else "")
        )
    except EOFError:
        return 1

    print(classify(raw))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
