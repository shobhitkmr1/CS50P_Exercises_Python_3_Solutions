"""CS50P Problem Set 5 — Unit tests for psets.ps2_loops.twttr."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from psets.ps2_loops.twttr import shorten


class TestTwttr(unittest.TestCase):
    def test_lowercase_and_uppercase_vowels(self) -> None:
        self.assertEqual(shorten("twitter"), "twttr")
        self.assertEqual(shorten("TWITTER"), "TWTTR")
        self.assertEqual(shorten("CS50P Python"), "CS50P Pythn")

    def test_preserves_numbers_and_punctuation(self) -> None:
        self.assertEqual(shorten("What's your name? 123!"), "Wht's yr nm? 123!")

    def test_empty_and_all_vowels(self) -> None:
        self.assertEqual(shorten(""), "")
        self.assertEqual(shorten("aeiouAEIOU"), "")


if __name__ == "__main__":
    unittest.main()
