"""Unit and integration tests for CS50P Problem Sets 0 through 8."""

from __future__ import annotations

from datetime import date
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import Mock, patch

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from psets.ps0_functions import tip
from psets.ps1_conditionals import deep, extensions, interpreter, meal
from psets.ps2_loops import camel, coke, nutrition
from psets.ps3_exceptions import grocery, outdated, taqueria
from psets.ps4_libraries import adieu, bitcoin, emojize, figlet, game, professor
from psets.ps6_file_io import lines, pizza, scourgify, shirt
from psets.ps7_regex import numb3rs, response, um, watch, working
from psets.ps8_oop import jar, seasons, shirtificate


def run_cli(rel_path: str, *args: str, stdin_text: str | None = None) -> subprocess.CompletedProcess[str]:
    env = os.environ.copy()
    env["PYTHONIOENCODING"] = "utf-8"
    return subprocess.run(
        [sys.executable, str(ROOT / rel_path), *args],
        input=stdin_text,
        capture_output=True,
        text=True,
        encoding="utf-8",
        env=env,
        check=False,
    )


class TestPS0AndPS1(unittest.TestCase):
    def test_tip(self) -> None:
        self.assertAlmostEqual(tip.dollars_to_float("$50.00"), 50.0)
        self.assertAlmostEqual(tip.percent_to_float("15%"), 0.15)
        res = run_cli("psets/ps0_functions/tip.py", stdin_text="$50.00\n15%\n")
        self.assertEqual(res.returncode, 0)
        self.assertIn("Leave $7.50", res.stdout)

    def test_deep_and_extensions(self) -> None:
        self.assertTrue(deep.is_forty_two("42"))
        self.assertTrue(deep.is_forty_two("forty-two"))
        self.assertTrue(deep.is_forty_two("Forty Two"))
        self.assertFalse(deep.is_forty_two("50"))

        self.assertEqual(extensions.get_media_type("cat.GIF"), "image/gif")
        self.assertEqual(extensions.get_media_type("doc.PDF"), "application/pdf")
        self.assertEqual(extensions.get_media_type("file.bin"), "application/octet-stream")

    def test_interpreter_and_meal(self) -> None:
        self.assertAlmostEqual(interpreter.calculate("3 / 2"), 1.5)
        with self.assertRaises(ZeroDivisionError):
            interpreter.calculate("5 / 0")
        self.assertAlmostEqual(meal.convert("7:30"), 7.5)
        self.assertAlmostEqual(meal.convert("6:30 p.m."), 18.5)
        res = run_cli("psets/ps1_conditionals/meal.py", stdin_text="7:30 a.m.\n")
        self.assertIn("breakfast time", res.stdout)


class TestPS2AndPS3(unittest.TestCase):
    def test_camel_coke_nutrition(self) -> None:
        self.assertEqual(camel.camel_to_snake("preferredFirstName"), "preferred_first_name")
        self.assertEqual(coke.calculate_due([25, 10, 10, 25]), -20)
        self.assertEqual(coke.calculate_due([5, 3, 10]), 35)
        self.assertEqual(nutrition.get_calories("Sweet Cherries"), 100)
        self.assertIsNone(nutrition.get_calories("tomato"))

    def test_taqueria_grocery_outdated(self) -> None:
        self.assertEqual(taqueria.lookup_price("baja taco"), 4.25)
        self.assertIsNone(taqueria.lookup_price("pizza"))
        self.assertEqual(grocery.count_items(["mango", "Apple", "mango"]), [("APPLE", 1), ("MANGO", 2)])
        self.assertEqual(outdated.to_iso_date("9/8/1636"), "1636-09-08")
        self.assertEqual(outdated.to_iso_date("September 8, 1636"), "1636-09-08")
        with self.assertRaises(ValueError):
            outdated.to_iso_date("September 8 1636")


class TestPS4Libraries(unittest.TestCase):
    def test_emojize_figlet_adieu(self) -> None:
        self.assertIn("🥇", emojize.emojize(":1st_place_medal:"))
        self.assertEqual(len(figlet.render("CS50", "block").splitlines()), 5)
        self.assertEqual(adieu.farewell(["Liesl"]), "Adieu, adieu, to Liesl")
        self.assertEqual(adieu.farewell(["Liesl", "Friedrich"]), "Adieu, adieu, to Liesl and Friedrich")
        self.assertEqual(
            adieu.farewell(["Liesl", "Friedrich", "Louisa"]),
            "Adieu, adieu, to Liesl, Friedrich, and Louisa",
        )

    def test_game_professor_bitcoin(self) -> None:
        self.assertEqual(game.evaluate_guess(5, 3), "Too small!")
        self.assertEqual(game.evaluate_guess(5, 9), "Too large!")
        self.assertEqual(game.evaluate_guess(5, 5), "Just right!")

        self.assertTrue(0 <= professor.generate_integer(1) <= 9)
        self.assertTrue(100 <= professor.generate_integer(3) <= 999)

        fake_response = Mock()
        fake_response.json.return_value = {"data": {"priceUsd": "50000.0"}}
        fake_response.raise_for_status.return_value = None
        with patch.object(bitcoin.requests, "get", return_value=fake_response):
            rate = bitcoin.get_bitcoin_price()
            self.assertEqual(bitcoin.calculate_cost(2, rate), 100000.0)


class TestPS6FileIO(unittest.TestCase):
    def test_lines_pizza_scourgify_shirt(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_dir = Path(tmp)
            self.assertEqual(lines.count_code_lines(["# c\n", "\n", "x = 1\n", "print(x)\n"]), 2)

            grid = pizza.format_grid_table([["Pizza", "Small", "Large"], ["Cheese", "$13.50", "$18.95"]])
            self.assertIn("+========+", grid)
            self.assertIn("Cheese", grid)

            cleaned = scourgify.clean_rows([{"name": "Potter, Harry", "house": "Gryffindor"}])
            self.assertEqual(cleaned, [{"first": "Harry", "last": "Potter", "house": "Gryffindor"}])

            from PIL import Image
            portrait = tmp_dir / "portrait.png"
            out_img = tmp_dir / "out.png"
            Image.new("RGB", (300, 300), (200, 200, 200)).save(portrait)
            shirt.overlay_shirt(str(portrait), str(out_img))
            with Image.open(out_img) as result_img:
                self.assertEqual(result_img.size, (600, 600))


class TestPS7Regex(unittest.TestCase):
    def test_numb3rs_watch_working_um_response(self) -> None:
        self.assertTrue(numb3rs.validate("255.255.255.0"))
        self.assertFalse(numb3rs.validate("275.3.6.28"))
        self.assertFalse(numb3rs.validate("192.168.001.1"))

        self.assertEqual(
            watch.parse('<iframe src="http://www.youtube.com/embed/xvFZjo5PgG0"></iframe>'),
            "https://youtu.be/xvFZjo5PgG0",
        )
        self.assertIsNone(watch.parse('<iframe src="https://example.com/embed/123"></iframe>'))

        self.assertEqual(working.convert("9:00 AM to 5:00 PM"), "09:00 to 17:00")
        self.assertEqual(working.convert("12 AM to 12 PM"), "00:00 to 12:00")
        with self.assertRaises(ValueError):
            working.convert("9:60 AM to 5:00 PM")

        self.assertEqual(um.count("Um, thanks, um... yummy album!"), 2)
        self.assertTrue(response.is_valid_email("malan@harvard.edu"))
        self.assertFalse(response.is_valid_email("invalid@@harvard..edu"))


class TestPS8OOP(unittest.TestCase):
    def test_seasons_jar_shirtificate(self) -> None:
        self.assertEqual(
            seasons.minutes_to_words("2025-01-01", today=date(2026, 1, 1)),
            "Five hundred twenty-five thousand, six hundred minutes",
        )
        with self.assertRaises(ValueError):
            seasons.minutes_to_words("2099-01-01", today=date(2026, 1, 1))

        cookie_jar = jar.Jar(4)
        cookie_jar.deposit(3)
        cookie_jar.withdraw(1)
        self.assertEqual(cookie_jar.size, 2)
        self.assertEqual(str(cookie_jar), "🍪🍪")
        with self.assertRaises(ValueError):
            cookie_jar.deposit(5)
        with self.assertRaises(ValueError):
            cookie_jar.withdraw(10)

        with tempfile.TemporaryDirectory() as tmp:
            pdf_path = Path(tmp) / "shirtificate.pdf"
            shirtificate.create_shirtificate("Shobhit Kumar", str(pdf_path))
            raw_pdf = pdf_path.read_bytes()
            self.assertTrue(raw_pdf.startswith(b"%PDF-1.4"))
            self.assertIn(b"CS50 Shirtificate", raw_pdf)
            self.assertIn(b"Shobhit Kumar took CS50", raw_pdf)


if __name__ == "__main__":
    unittest.main()
