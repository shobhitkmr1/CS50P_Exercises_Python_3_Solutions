"""CS50P Problem Set 4 — Little Professor arithmetic quiz."""

from __future__ import annotations

import argparse
import random
import sys
from typing import Callable, Sequence

__all__ = ["LEVEL_BOUNDS", "generate_integer", "run_quiz", "main"]

LEVEL_BOUNDS: dict[int, tuple[int, int]] = {
    1: (0, 9),
    2: (10, 99),
    3: (100, 999),
}


def generate_integer(level: int, rng: random.Random | None = None) -> int:
    """Return a random n-digit non-negative integer for level 1, 2, or 3."""
    if isinstance(level, bool) or level not in LEVEL_BOUNDS:
        raise ValueError("Level must be 1, 2, or 3.")
    low, high = LEVEL_BOUNDS[level]
    return (rng or random).randint(low, high)


def run_quiz(
    level: int,
    *,
    problems: int = 10,
    max_attempts: int = 3,
    rng: random.Random | None = None,
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = print,
) -> int:
    """Run arithmetic quiz with injectable I/O and RNG; return number solved cleanly."""
    if problems <= 0 or max_attempts <= 0:
        raise ValueError("Problems and attempts must be positive.")
    score = 0
    for _ in range(problems):
        x = generate_integer(level, rng=rng)
        y = generate_integer(level, rng=rng)
        expected = x + y
        solved = False
        for _ in range(max_attempts):
            try:
                raw = input_fn(f"{x} + {y} = ")
                if int(raw.strip()) == expected:
                    score += 1
                    solved = True
                    break
            except ValueError:
                pass
            output_fn("EEE")
        if not solved:
            output_fn(f"{x} + {y} = {expected}")
    output_fn(f"Score: {score}")
    return score


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point supporting --level, --problems, and --seed."""
    parser = argparse.ArgumentParser(description="Interactive CS50 Little Professor arithmetic quiz.")
    parser.add_argument("--level", type=int, choices=(1, 2, 3), help="Difficulty level (1..3)")
    parser.add_argument("--problems", type=int, default=10, help="Number of addition problems")
    parser.add_argument("--seed", type=int, help="Optional RNG seed")
    args = parser.parse_args(list(argv) if argv is not None else None)

    level = args.level
    while level not in LEVEL_BOUNDS:
        try:
            raw = input("Level: " if sys.stdin.isatty() else "")
            candidate = int(raw.strip())
            if candidate in LEVEL_BOUNDS:
                level = candidate
        except ValueError:
            continue
        except EOFError:
            return 1

    rng = random.Random(args.seed) if args.seed is not None else None
    try:
        run_quiz(level, problems=args.problems, rng=rng)
    except EOFError:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
