"""CS50P Problem Set 2 — Coke Machine."""

from __future__ import annotations

import argparse
import sys
from typing import Iterable, Sequence

__all__ = ["COIN_VALUES", "CokeMachine", "simulate_coins", "main"]

COIN_VALUES: frozenset[int] = frozenset({25, 10, 5})


class CokeMachine:
    """Stateful vending machine accepting 25, 10, and 5 cent coins until target price."""

    def __init__(self, price_cents: int = 50) -> None:
        if isinstance(price_cents, bool) or not isinstance(price_cents, int) or price_cents <= 0:
            raise ValueError("Price must be a positive integer in cents.")
        self._amount_due = price_cents

    @property
    def amount_due(self) -> int:
        return max(0, self._amount_due)

    @property
    def change_owed(self) -> int:
        return max(0, -self._amount_due)

    @property
    def paid(self) -> bool:
        return self._amount_due <= 0

    def insert_coin(self, cents: int) -> None:
        """Accept valid coins {25, 10, 5}; ignore unsupported denominations cleanly."""
        if isinstance(cents, bool) or not isinstance(cents, int):
            raise TypeError("Coin value must be an integer.")
        if cents in COIN_VALUES and not self.paid:
            self._amount_due -= cents


def simulate_coins(coins: Iterable[int], price_cents: int = 50) -> tuple[int, int]:
    """Process an iterable of integer coins and return (remaining_due, change_owed)."""
    machine = CokeMachine(price_cents=price_cents)
    for coin in coins:
        machine.insert_coin(coin)
        if machine.paid:
            break
    return machine.amount_due, machine.change_owed


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point accepting coin list args or interactive prompt loop."""
    parser = argparse.ArgumentParser(description="Simulate a 50-cent Coke vending machine.")
    parser.add_argument("coins", nargs="*", help="Coin values in cents (25, 10, 5)")
    args = parser.parse_args(list(argv) if argv is not None else None)

    machine = CokeMachine(50)
    if args.coins:
        for token in args.coins:
            try:
                machine.insert_coin(int(token))
            except ValueError:
                continue
            if not machine.paid:
                print(f"Amount Due: {machine.amount_due}")
            else:
                break
        if machine.paid:
            print(f"Change Owed: {machine.change_owed}")
            return 0
        print(f"Amount Due: {machine.amount_due}")
        return 1

    while not machine.paid:
        print(f"Amount Due: {machine.amount_due}")
        try:
            raw = input("Insert Coin: " if sys.stdin.isatty() else "")
            machine.insert_coin(int(raw.strip()))
        except ValueError:
            continue
        except EOFError:
            return 1

    print(f"Change Owed: {machine.change_owed}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
