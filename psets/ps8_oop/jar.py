"""CS50P Problem Set 8 — Cookie Jar OOP model."""

from __future__ import annotations

__all__ = ["Jar"]


class Jar:
    """Bounded cookie jar tracking capacity and discrete cookie inventory."""

    def __init__(self, capacity: int = 12) -> None:
        if isinstance(capacity, bool) or not isinstance(capacity, int) or capacity < 0:
            raise ValueError("Capacity must be a non-negative integer.")
        self._capacity = capacity
        self._size = 0

    def __str__(self) -> str:
        return "\U0001F36A" * self._size

    def deposit(self, n: int) -> None:
        """Add n cookies to the jar if within capacity."""
        if isinstance(n, bool) or not isinstance(n, int) or n < 0:
            raise ValueError("Deposit count must be a non-negative integer.")
        if self._size + n > self._capacity:
            raise ValueError("Deposit exceeds cookie jar capacity.")
        self._size += n

    def withdraw(self, n: int) -> None:
        """Remove n cookies from the jar if sufficient cookies remain."""
        if isinstance(n, bool) or not isinstance(n, int) or n < 0:
            raise ValueError("Withdrawal count must be a non-negative integer.")
        if n > self._size:
            raise ValueError("Not enough cookies in the jar.")
        self._size -= n

    @property
    def capacity(self) -> int:
        return self._capacity

    @property
    def size(self) -> int:
        return self._size
