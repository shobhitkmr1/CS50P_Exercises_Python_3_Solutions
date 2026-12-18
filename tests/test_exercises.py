"""Unit and CLI integration tests for CS50P Problem Set 0 root/Week 0 exercises."""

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


def run_script(rel_path: str, stdin_text: str | None = None) -> subprocess.CompletedProcess[str]:
    env = os.environ.copy()
    env["PYTHONIOENCODING"] = "utf-8"
    return subprocess.run(
        [sys.executable, str(ROOT / rel_path)],
        input=stdin_text,
        capture_output=True,
        text=True,
        encoding="utf-8",
        env=env,
        check=False,
    )


class TestWeek0Exercises(unittest.TestCase):
    def test_hello_to_world(self) -> None:
        res = run_script("psets/ps0_functions/Hello_to_World.py")
        self.assertEqual(res.returncode, 0)
        self.assertEqual(res.stdout.strip(), "Hello World")

    def test_indoor_voice(self) -> None:
        self.assertEqual(indoor_voice.to_indoor_voice("HELLO CS50"), "hello cs50")
        res = run_script("psets/ps0_functions/indoor_voice.py", stdin_text="Quiet Down\n")
        self.assertEqual(res.returncode, 0)
        self.assertIn("Convert into Lowercase: quiet down", res.stdout)
        self.assertIn("Convert into Uppercase: QUIET DOWN", res.stdout)

    def test_playback_speed(self) -> None:
        self.assertEqual(playback_speed.slow_down("This is CS50"), "This...is...CS50")
        res = run_script("psets/ps0_functions/playback_speed.py", stdin_text="This is CS50\n")
        self.assertEqual(res.returncode, 0)
        self.assertIn("This...is...CS50", res.stdout)
        self.assertIn("This_is_CS50", res.stdout)

    def test_making_faces(self) -> None:
        self.assertEqual(making_faces.convert("Hello :)"), "Hello 🙂")
        self.assertEqual(making_faces.convert("Goodbye :("), "Goodbye ☹️")
        self.assertEqual(making_faces.convert("Happy ^_^"), "Happy 😊")
        res = run_script("psets/ps0_functions/making_faces.py", stdin_text="Hi :) :(\n")
        self.assertEqual(res.returncode, 0)
        self.assertIn("Hi 🙂 ☹️", res.stdout)

    def test_einstein(self) -> None:
        self.assertEqual(Einstein.C, 300000000)
        self.assertEqual(Einstein.energy(1), 90000000000000000)
        self.assertEqual(Einstein.energy(50), 4500000000000000000)
        res = run_script("psets/ps0_functions/Einstein.py", stdin_text="50\n")
        self.assertEqual(res.returncode, 0)
        self.assertIn("4500000000000000000", res.stdout)


if __name__ == "__main__":
    unittest.main()
