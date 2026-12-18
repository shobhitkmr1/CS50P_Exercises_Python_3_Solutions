"""Unit and CLI integration tests for all CS50 Exercises modules."""

from __future__ import annotations

import os
import pathlib
import subprocess
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from psets.ps0_functions import (
    Einstein,
    Hello_to_World,
    indoor_voice,
    making_faces,
    playback_speed,
)


def run_cli(script_rel_path: str, *args: str, stdin_text: str | None = None) -> subprocess.CompletedProcess[str]:
    """Run one of the exercise scripts in a UTF-8 subprocess."""
    env = os.environ.copy()
    env["PYTHONIOENCODING"] = "utf-8"
    return subprocess.run(
        [sys.executable, str(ROOT / script_rel_path), *args],
        input=stdin_text,
        capture_output=True,
        text=True,
        encoding="utf-8",
        env=env,
        check=False,
    )


class TestHelloToWorld(unittest.TestCase):
    def test_default_greeting(self) -> None:
        self.assertEqual(Hello_to_World.greet(), "Hello World")

    def test_custom_target_trims_whitespace(self) -> None:
        self.assertEqual(Hello_to_World.greet("  CS50  "), "Hello CS50")

    def test_invalid_targets(self) -> None:
        with self.assertRaises(TypeError):
            Hello_to_World.greet(123)  # type: ignore[arg-type]
        with self.assertRaises(ValueError):
            Hello_to_World.greet("   ")

    def test_cli_invocation(self) -> None:
        res_default = run_cli("psets/ps0_functions/Hello_to_World.py")
        self.assertEqual(res_default.returncode, 0)
        self.assertEqual(res_default.stdout.strip(), "Hello World")

        res_named = run_cli("psets/ps0_functions/Hello_to_World.py", "David")
        self.assertEqual(res_named.returncode, 0)
        self.assertEqual(res_named.stdout.strip(), "Hello David")

        res_blank = run_cli("psets/ps0_functions/Hello_to_World.py", "   ")
        self.assertEqual(res_blank.returncode, 1)


class TestIndoorVoice(unittest.TestCase):
    def test_case_conversions(self) -> None:
        self.assertEqual(indoor_voice.to_indoor_voice("HELLO, WORLD"), "hello, world")
        self.assertEqual(indoor_voice.to_uppercase("hello"), "HELLO")
        self.assertEqual(indoor_voice.transform_voice("Cs50P"), ("cs50p", "CS50P"))

    def test_non_string_raises_type_error(self) -> None:
        with self.assertRaises(TypeError):
            indoor_voice.to_indoor_voice(None)  # type: ignore[arg-type]

    def test_cli_argv_and_stdin(self) -> None:
        res = run_cli("psets/ps0_functions/indoor_voice.py", "THIS IS CS50")
        self.assertEqual(res.returncode, 0)
        self.assertIn("Convert into Lowercase: this is cs50", res.stdout)
        self.assertIn("Convert into Uppercase: THIS IS CS50", res.stdout)

        res_stdin = run_cli("psets/ps0_functions/indoor_voice.py", stdin_text="Quiet Down\n")
        self.assertEqual(res_stdin.returncode, 0)
        self.assertIn("Convert into Lowercase: quiet down", res_stdin.stdout)


class TestPlaybackSpeed(unittest.TestCase):
    def test_replacements(self) -> None:
        self.assertEqual(playback_speed.slow_down("This is CS50"), "This...is...CS50")
        self.assertEqual(playback_speed.slow_down("a b c", separator="-"), "a-b-c")
        self.assertEqual(playback_speed.spaces_to_underscores("hello world"), "hello_world")
        self.assertEqual(playback_speed.underscores_to_spaces("hello_world"), "hello world")
        self.assertEqual(
            playback_speed.format_playback("a b_c"),
            ("a...b_c", "a_b_c", "a b c"),
        )

    def test_non_string_raises_type_error(self) -> None:
        with self.assertRaises(TypeError):
            playback_speed.slow_down(42)  # type: ignore[arg-type]

    def test_cli_output(self) -> None:
        res = run_cli("psets/ps0_functions/playback_speed.py", "This is CS50")
        self.assertEqual(res.returncode, 0)
        self.assertEqual(res.stdout.splitlines(), ["This...is...CS50", "This_is_CS50", "This is CS50"])


class TestMakingFaces(unittest.TestCase):
    def test_emoticon_replacements(self) -> None:
        self.assertEqual(making_faces.convert("Hello :)"), "Hello \U0001F642")
        self.assertEqual(making_faces.convert("Goodbye :("), "Goodbye \u2639\uFE0F")
        self.assertEqual(making_faces.convert("Yay ^_^ :) :("), "Yay \U0001F60A \U0001F642 \u2639\uFE0F")
        self.assertEqual(making_faces.convert("No emoticons here"), "No emoticons here")

    def test_non_string_raises_type_error(self) -> None:
        with self.assertRaises(TypeError):
            making_faces.convert(["a"])  # type: ignore[arg-type]

    def test_cli_utf8_output(self) -> None:
        res = run_cli("psets/ps0_functions/making_faces.py", "Hello :) and :(")
        self.assertEqual(res.returncode, 0)
        self.assertEqual(res.stdout.strip(), "Hello \U0001F642 and \u2639\uFE0F")

        res_stdin = run_cli("psets/ps0_functions/making_faces.py", stdin_text="Happy ^_^\n")
        self.assertEqual(res_stdin.returncode, 0)
        self.assertEqual(res_stdin.stdout.strip(), "Happy \U0001F60A")


class TestEinstein(unittest.TestCase):
    def test_cs50_speed_of_light_and_energy(self) -> None:
        self.assertEqual(Einstein.SPEED_OF_LIGHT_MPS, 300_000_000)
        self.assertEqual(Einstein.compute_energy(0), 0)
        self.assertEqual(Einstein.compute_energy(1), 90_000_000_000_000_000)
        self.assertEqual(Einstein.compute_energy(50), 4_500_000_000_000_000_000)

    def test_si_exact_mode(self) -> None:
        self.assertEqual(
            Einstein.compute_energy(1, exact_c=True),
            299_792_458 ** 2,
        )

    def test_validation_guards(self) -> None:
        with self.assertRaises(TypeError):
            Einstein.compute_energy(True)  # type: ignore[arg-type]
        with self.assertRaises(TypeError):
            Einstein.compute_energy("50")  # type: ignore[arg-type]
        with self.assertRaises(ValueError):
            Einstein.compute_energy(-1)

    def test_cli_success_and_error_handling(self) -> None:
        res = run_cli("psets/ps0_functions/Einstein.py", "50")
        self.assertEqual(res.returncode, 0)
        self.assertEqual(res.stdout.strip(), "4500000000000000000")

        res_exact = run_cli("psets/ps0_functions/Einstein.py", "--exact", "1")
        self.assertEqual(res_exact.returncode, 0)
        self.assertEqual(res_exact.stdout.strip(), str(299_792_458 ** 2))

        res_neg = run_cli("psets/ps0_functions/Einstein.py", "-5")
        self.assertEqual(res_neg.returncode, 1)

        res_bad = run_cli("psets/ps0_functions/Einstein.py", "abc")
        self.assertEqual(res_bad.returncode, 1)


if __name__ == "__main__":
    unittest.main()
