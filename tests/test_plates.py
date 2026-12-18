"""CS50P Problem Set 5 — Unit tests for psets.ps2_loops.plates."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from psets.ps2_loops.plates import is_valid


class TestPlates(unittest.TestCase):
    def test_valid_plates(self) -> None:
        for plate in ("CS50", "ECTO88", "NRVOUS", "AA"):
            with self.subTest(plate=plate):
                self.assertTrue(is_valid(plate))

    def test_length_and_alpha_prefix_rules(self) -> None:
        for plate in ("H", "OUTATIME", "A1", "50", "1A23"):
            with self.subTest(plate=plate):
                self.assertFalse(is_valid(plate))

    def test_number_placement_and_leading_zero(self) -> None:
        for plate in ("CS05", "CS50P", "PI3.14", "CS 50"):
            with self.subTest(plate=plate):
                self.assertFalse(is_valid(plate))


if __name__ == "__main__":
    unittest.main()
