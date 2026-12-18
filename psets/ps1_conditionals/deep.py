"""CS50P Problem Set 1 — Deep Thought."""

from __future__ import annotations

import argparse
import sys
from typing import Sequence

__all__ = ["VALID_ANSWERS", "answer_thought", "main"]

VALID_ANSWERS: frozenset[str] = frozenset({"42", "forty-two", "forty two"})


def answer_thought(answer: str) -> str:
    """Return 'Yes' for 42/forty-two/forty two (case/space-insensitive), else 'No'."""
    if not isinstance(answer, str):
        raise TypeError("Answer must be a string.")
    normalized = " ".join(answer.strip().lower().split())
    return "Yes" if normalized in VALID_ANSWERS else "No"


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point prompting for the Answer to the Great Question."""
    parser = argparse.ArgumentParser(description="Validate the Answer to the Great Question of Life.")
    parser.add_argument("answer", nargs="*", help="Candidate answer text")
    args = parser.parse_args(list(argv) if argv is not None else None)

    try:
        raw = (
            " ".join(args.answer)
            if args.answer
            else input("What is the Answer to the Great Question? " if sys.stdin.isatty() else "")
        )
    except EOFError:
        print("Error: No answer provided.")
        return 1

    print(answer_thought(raw))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
