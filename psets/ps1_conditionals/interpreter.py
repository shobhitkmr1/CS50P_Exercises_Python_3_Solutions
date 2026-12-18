"""CS50P Problem Set 1 — Math Interpreter."""

from __future__ import annotations

import argparse
import operator
import sys
from typing import Callable, Sequence

__all__ = ["evaluate", "main"]

_OPERATORS: dict[str, Callable[[float, float], float]] = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
    "/": operator.truediv,
}


def evaluate(expression: str) -> float:
    """Evaluate a space-delimited binary arithmetic expression 'x op z'."""
    if not isinstance(expression, str):
        raise TypeError("Expression must be a string.")
    parts = expression.strip().split()
    if len(parts) != 3:
        raise ValueError("Expression must have exact format 'x op z'.")
    left_str, op, right_str = parts
    if op not in _OPERATORS:
        raise ValueError(f"Unsupported operator: {op}")
    left = float(left_str)
    right = float(right_str)
    if op == "/" and right == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return _OPERATORS[op](left, right)


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point computing 'x op z' rounded to one decimal place."""
    parser = argparse.ArgumentParser(description="Evaluate simple 'x op z' arithmetic expressions.")
    parser.add_argument("expression", nargs="*", help="Expression such as '1 + 1'")
    args = parser.parse_args(list(argv) if argv is not None else None)

    try:
        raw = (
            " ".join(args.expression)
            if args.expression
            else input("Expression: " if sys.stdin.isatty() else "")
        )
        result = evaluate(raw)
    except EOFError:
        print("Error: No expression provided.")
        return 1
    except (TypeError, ValueError, ZeroDivisionError) as exc:
        print(f"Error: {exc}")
        return 1

    print(f"{result:.1f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
