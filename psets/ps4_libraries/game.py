"""CS50P Problem Set 4 — Guessing Game."""

from __future__ import annotations

import argparse
import random
import sys
from typing import Sequence

__all__ = ["generate_secret", "evaluate_guess", "main"]


def generate_secret(level: int, rng: random.Random | None = None) -> int:
    """Generate a random integer in [1, level] for a positive integer level."""
    if isinstance(level, bool) or not isinstance(level, int) or level < 1:
        raise ValueError("Level must be a positive integer.")
    generator = rng or random
    return generator.randint(1, level)


def evaluate_guess(secret: int, guess: int) -> str:
    """Compare guess against secret and return CS50 feedback message."""
    if guess < secret:
        return "Too small!"
    if guess > secret:
        return "Too large!"
    return "Just right!"


def _prompt_positive_int(prompt: str) -> int | None:
    while True:
        try:
            raw = input(prompt if sys.stdin.isatty() else "")
            val = int(raw.strip())
            if val >= 1:
                return val
        except ValueError:
            continue
        except EOFError:
            return None


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point supporting deterministic --secret test mode or interactive play."""
    parser = argparse.ArgumentParser(description="Number guessing game over [1, level].")
    parser.add_argument("--level", type=int, help="Positive upper bound")
    parser.add_argument("--guess", type=int, help="Single non-interactive guess")
    parser.add_argument("--seed", type=int, help="Deterministic RNG seed")
    args = parser.parse_args(list(argv) if argv is not None else None)

    rng = random.Random(args.seed) if args.seed is not None else None
    level = args.level if args.level is not None else _prompt_positive_int("Level: ")
    if level is None or level < 1:
        return 1

    secret = generate_secret(level, rng=rng)
    if args.guess is not None:
        if args.guess < 1:
            return 1
        print(evaluate_guess(secret, args.guess))
        return 0

    while True:
        guess = _prompt_positive_int("Guess: ")
        if guess is None:
            return 1
        feedback = evaluate_guess(secret, guess)
        print(feedback)
        if feedback == "Just right!":
            return 0


if __name__ == "__main__":
    raise SystemExit(main())
