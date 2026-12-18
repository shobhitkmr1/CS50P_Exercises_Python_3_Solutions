"""CS50P Week 0 — Einstein mass-energy equivalence calculator (E = m * c^2)."""

from __future__ import annotations

import argparse
import sys
from typing import Sequence

__all__ = [
    "SPEED_OF_LIGHT_MPS",
    "EXACT_SPEED_OF_LIGHT_MPS",
    "compute_energy",
    "main",
]

# CS50P Problem Set 0 sets c = 300,000,000 m/s (replacing the previous 800,000,000 bug).
SPEED_OF_LIGHT_MPS: int = 300_000_000
EXACT_SPEED_OF_LIGHT_MPS: int = 299_792_458


def compute_energy(mass_kg: int, *, exact_c: bool = False) -> int:
    """Compute energy in Joules via E = m * c^2 for a non-negative integer mass (kg)."""
    if isinstance(mass_kg, bool) or not isinstance(mass_kg, int):
        raise TypeError("Mass must be an integer (kg).")
    if mass_kg < 0:
        raise ValueError("Mass in kilograms cannot be negative.")
    speed = EXACT_SPEED_OF_LIGHT_MPS if exact_c else SPEED_OF_LIGHT_MPS
    return mass_kg * (speed ** 2)


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point supporting mass argument, --exact SI constant, or interactive prompt."""
    parser = argparse.ArgumentParser(description="Compute mass-energy equivalence E = m * c^2 (Joules).")
    parser.add_argument("mass", nargs="?", type=str, help="Integer mass in kilograms")
    parser.add_argument(
        "--exact",
        action="store_true",
        help="Use SI exact c (299,792,458 m/s) instead of CS50P 300,000,000 m/s",
    )
    args = parser.parse_args(list(argv) if argv is not None else None)

    try:
        prompt = "m (kg): " if sys.stdin.isatty() else ""
        raw = args.mass if args.mass is not None else input(prompt)
        mass_kg = int(raw.strip())
        energy = compute_energy(mass_kg, exact_c=args.exact)
    except EOFError:
        print("Error: No mass input provided.")
        return 1
    except ValueError as exc:
        print(f"Error: Invalid integer mass ({exc}).")
        return 1

    print(energy)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
