"""Comprehensive unit and CLI integration tests for remaining CS50P PS0-PS8 exercises."""

from __future__ import annotations

from datetime import date
import os
from pathlib import Path
import random
import subprocess
import sys
import tempfile
import unittest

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


def run_module_cli(rel_path: str, *args: str, stdin_text: str | None = None) -> subprocess.CompletedProcess[str]:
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


class TestPS0ToPS1(unittest.TestCase):
    def test_tip(self) -> None:
        self.assertAlmostEqual(tip.compute_tip("$50.00", "15%"), 7.50)
        res = run_module_cli("psets/ps0_functions/tip.py", "$100.00", "18%")
        self.assertEqual(res.returncode, 0)
        self.assertEqual(res.stdout.strip(), "Leave $18.00")

    def test_deep_and_extensions(self) -> None:
        self.assertEqual(deep.answer_thought("42"), "Yes")
        self.assertEqual(deep.answer_thought("Forty Two"), "Yes")
        self.assertEqual(deep.answer_thought("forty-two"), "Yes")
        self.assertEqual(deep.answer_thought("50"), "No")

        self.assertEqual(extensions.media_type("cat.GIF"), "image/gif")
        self.assertEqual(extensions.media_type("photo.jpeg"), "image/jpeg")
        self.assertEqual(extensions.media_type("archive.tar.gz"), "application/octet-stream")

    def test_interpreter_and_meal(self) -> None:
        self.assertAlmostEqual(interpreter.evaluate("3 / 2"), 1.5)
        with self.assertRaises(ZeroDivisionError):
            interpreter.evaluate("5 / 0")
        self.assertAlmostEqual(meal.convert("7:30"), 7.5)
        self.assertAlmostEqual(meal.convert("6:30 p.m."), 18.5)
        self.assertEqual(meal.classify_meal(meal.convert("12:00 a.m.")), None)
        self.assertEqual(meal.classify_meal(meal.convert("12:45 p.m.")), "lunch time")
        self.assertEqual(meal.classify_meal(meal.convert("7:00 p.m.")), "dinner time")
        self.assertIsNone(meal.classify_meal(meal.convert("7:15 p.m.")))


class TestPS2ToPS3(unittest.TestCase):
    def test_camel_coke_nutrition(self) -> None:
        self.assertEqual(camel.camel_to_snake("preferredFirstName"), "preferred_first_name")
        self.assertEqual(coke.simulate_coins([25, 10, 10, 25]), (0, 20))
        self.assertEqual(coke.simulate_coins([5, 3, 10]), (35, 0))
        self.assertEqual(nutrition.get_calories("Sweet Cherries"), 100)
        self.assertIsNone(nutrition.get_calories("tomato"))

    def test_taqueria_grocery_outdated(self) -> None:
        self.assertEqual(taqueria.process_order(["baja taco", "invalid", "taco"]), [4.25, 7.25])
        self.assertEqual(
            grocery.summarize_items(["mango", "Apple", "mango"]),
            [(1, "APPLE"), (2, "MANGO")],
        )
        self.assertEqual(outdated.to_iso_date("9/8/1636"), "1636-09-08")
        self.assertEqual(outdated.to_iso_date("September 8, 1636"), "1636-09-08")
        with self.assertRaises(ValueError):
            outdated.to_iso_date("September 8 1636")
        with self.assertRaises(ValueError):
            outdated.to_iso_date("2/30/2020")


class TestPS4Libraries(unittest.TestCase):
    def test_emojize_figlet_adieu(self) -> None:
        self.assertIn("\U0001F947", emojize.emojize(":1st_place_medal:"))
        art = figlet.render("CS50", font="block")
        self.assertEqual(len(art.splitlines()), 5)
        self.assertEqual(adieu.farewell(["Liesl"]), "Adieu, adieu, to Liesl")
        self.assertEqual(adieu.farewell(["Liesl", "Friedrich"]), "Adieu, adieu, to Liesl and Friedrich")
        self.assertEqual(
            adieu.farewell(["Liesl", "Friedrich", "Louisa"]),
            "Adieu, adieu, to Liesl, Friedrich, and Louisa",
        )

    def test_game_professor_bitcoin(self) -> None:
        rng = random.Random(42)
        secret = game.generate_secret(10, rng=rng)
        self.assertTrue(1 <= secret <= 10)
        self.assertEqual(game.evaluate_guess(secret, secret), "Just right!")

        self.assertTrue(0 <= professor.generate_integer(1, rng=random.Random(1)) <= 9)
        self.assertTrue(100 <= professor.generate_integer(3, rng=random.Random(1)) <= 999)
        quiz_rng = random.Random(7)
        probe_rng = random.Random(7)
        expected_answers = [
            str(professor.generate_integer(1, rng=probe_rng) + professor.generate_integer(1, rng=probe_rng))
            for _ in range(3)
        ]
        answers_iter = iter(expected_answers)
        outputs: list[str] = []
        score = professor.run_quiz(
            1,
            problems=3,
            rng=quiz_rng,
            input_fn=lambda _: next(answers_iter),
            output_fn=outputs.append,
        )
        self.assertEqual(score, 3)

        self.assertEqual(bitcoin.calculate_cost(2.5, 50000.0), "$125,000.0000")
        res = run_module_cli("psets/ps4_libraries/bitcoin.py", "2", "--rate", "40000")
        self.assertEqual(res.returncode, 0)
        self.assertEqual(res.stdout.strip(), "$80,000.0000")


class TestPS6FileIO(unittest.TestCase):
    def test_lines_pizza_scourgify_shirt(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_dir = Path(tmp)
            py_file = tmp_dir / "sample.py"
            py_file.write_text("# comment\n\nx = 1\n  # indented comment\nprint(x)\n", encoding="utf-8")
            self.assertEqual(lines.count_file_lines(py_file), 2)

            menu_csv = tmp_dir / "regular.csv"
            menu_csv.write_text("Pizza,Small,Large\nCheese,$13.50,$18.95\n", encoding="utf-8")
            grid = pizza.format_grid_table(pizza.read_csv_rows(menu_csv))
            self.assertIn("+========+", grid)
            self.assertIn("Cheese", grid)

            raw_roster = tmp_dir / "before.csv"
            out_roster = tmp_dir / "after.csv"
            raw_roster.write_text('name,house\n"Potter, Harry",Gryffindor\n', encoding="utf-8")
            self.assertEqual(scourgify.scourgify_csv(raw_roster, out_roster), 1)
            self.assertIn("Harry,Potter,Gryffindor", out_roster.read_text(encoding="utf-8"))

            from PIL import Image
            portrait = tmp_dir / "portrait.png"
            out_img = tmp_dir / "out.png"
            Image.new("RGB", (300, 300), (200, 200, 200)).save(portrait)
            saved = shirt.overlay_shirt(portrait, out_img)
            self.assertTrue(saved.is_file())
            with Image.open(saved) as result_img:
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
        self.assertEqual(response.classify("malan@harvard.edu"), "Valid")
        self.assertEqual(response.classify("invalid@@harvard..edu"), "Invalid")


class TestPS8OOP(unittest.TestCase):
    def test_seasons_jar_shirtificate(self) -> None:
        self.assertEqual(
            seasons.format_age_minutes("2025-01-01", reference_date=date(2026, 1, 1)),
            "Five hundred twenty-five thousand, six hundred minutes",
        )
        with self.assertRaises(ValueError):
            seasons.minutes_since_birth("2099-01-01", reference_date=date(2026, 1, 1))

        cookie_jar = jar.Jar(4)
        cookie_jar.deposit(3)
        cookie_jar.withdraw(1)
        self.assertEqual(cookie_jar.size, 2)
        self.assertEqual(str(cookie_jar), "\U0001F36A\U0001F36A")
        with self.assertRaises(ValueError):
            cookie_jar.deposit(5)
        with self.assertRaises(ValueError):
            cookie_jar.withdraw(10)

        with tempfile.TemporaryDirectory() as tmp:
            pdf_path = Path(tmp) / "shirtificate.pdf"
            cert = shirtificate.Shirtificate("Shobhit Kumar")
            cert.save(pdf_path)
            raw_pdf = pdf_path.read_bytes()
            self.assertTrue(raw_pdf.startswith(b"%PDF-1.4"))
            self.assertIn(b"CS50 Shirtificate", raw_pdf)
            self.assertIn(b"Shobhit Kumar took CS50", raw_pdf)


if __name__ == "__main__":
    unittest.main()
