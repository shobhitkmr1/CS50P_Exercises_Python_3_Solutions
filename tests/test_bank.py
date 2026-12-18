"""CS50P Problem Set 5 — Unit tests for psets.ps1_conditionals.bank."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from psets.ps1_conditionals.bank import value


class TestBank(unittest.TestCase):
    def test_hello_returns_zero(self) -> None:
        self.assertEqual(value("hello"), 0)
        self.assertEqual(value("  HELLO, David "), 0)

    def test_starts_with_h_returns_twenty(self) -> None:
        self.assertEqual(value("Hey!"), 20)
        self.assertEqual(value("how's it going?"), 20)

    def test_other_greetings_return_hundred(self) -> None:
        self.assertEqual(value("What's up?"), 100)
        self.assertEqual(value("Good morning"), 100)


if __name__ == "__main__":
    unittest.main()
