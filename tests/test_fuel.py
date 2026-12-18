"""CS50P Problem Set 5 — Unit tests for psets.ps3_exceptions.fuel."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from psets.ps3_exceptions.fuel import convert, gauge


class TestFuel(unittest.TestCase):
    def test_convert_valid_fractions(self) -> None:
        self.assertEqual(convert("3/4"), 75)
        self.assertEqual(convert("1/4"), 25)
        self.assertEqual(convert("1/1"), 100)
        self.assertEqual(convert("0/4"), 0)

    def test_convert_errors(self) -> None:
        with self.assertRaises(ZeroDivisionError):
            convert("1/0")
        for bad in ("three/four", "1.5/3", "5/4", "-1/4", "1/-4", "50"):
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    convert(bad)

    def test_gauge_thresholds(self) -> None:
        self.assertEqual(gauge(0), "E")
        self.assertEqual(gauge(1), "E")
        self.assertEqual(gauge(50), "50%")
        self.assertEqual(gauge(99), "F")
        self.assertEqual(gauge(100), "F")


if __name__ == "__main__":
    unittest.main()
