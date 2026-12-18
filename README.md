# CS50P Exercises — Complete Python 3 Collection (Problem Sets 0–8)

[![CI](https://github.com/shobhitkmr1/CS50_Exercises/actions/workflows/ci.yml/badge.svg)](https://github.com/shobhitkmr1/CS50_Exercises/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Exercises](https://img.shields.io/badge/CS50P-42%20Verified%20Modules-2EA44F)
![Tests](https://img.shields.io/badge/Tests-39%20Passed-2EA44F)
![License](https://img.shields.io/badge/License-MIT-blue)

Complete, modular implementations and automated test suites covering **all Problem Sets (0–8)** from Harvard's **CS50's Introduction to Programming with Python (CS50P)**—upgraded with import-safe APIs, strict type/boundary validation, TTY-aware CLI drivers, GitHub Actions CI, and individual system design specifications for every module.

---

## Architecture Overview

See **[docs/SYSTEM_DESIGN.md](docs/SYSTEM_DESIGN.md)** for repository architecture, bug fixes over the baseline scripts, deterministic testing patterns, and the complete **42-module System Design Index**.

```mermaid
flowchart TB
    Repo["CS50_Exercises (PS0 - PS8)"] --> Core["Root Week 0 (5): Hello_to_World, indoor_voice, playback_speed, making_faces, Einstein"]
    Repo --> Foundations["PS0-PS1 (6): tip, deep, bank, extensions, interpreter, meal"]
    Repo --> Flow["PS2-PS3 (9): camel, coke, twttr, plates, nutrition, fuel, taqueria, grocery, outdated"]
    Repo --> LibFiles["PS4 & PS6 (10): emojize, figlet, adieu, game, professor, bitcoin, lines, pizza, scourgify, shirt"]
    Repo --> RegexOOP["PS7-PS8 (8): numb3rs, watch, working, um, response, seasons, jar, shirtificate"]
    Core & Foundations & Flow & LibFiles & RegexOOP --> Tests["tests/ (PS5 4 suites + test_exercises + test_cs50p_all)"]
    Tests --> CI["GitHub Actions CI (Python 3.10, 3.12, 3.13)"]
```

---

## Program Catalog (42 CS50P Modules: Problem Sets 0–8)

### Problem Set 0 — Functions & Variables ([Design Spec](docs/system-designs/ps0-ps1-foundations.md))

| # | Module | Summary | Source | System Design |
|---|--------|---------|--------|---------------|
| 1 | `Hello_to_World` | Greeting formatter with whitespace normalization & blank guard | [`Hello_to_World.py`](Hello_to_World.py) | [Design](docs/system-designs/ps0-ps1-foundations.md#1-hello_to_world) |
| 2 | `indoor_voice` | Case converter returning lowercase indoor voice & uppercase | [`indoor_voice.py`](indoor_voice.py) | [Design](docs/system-designs/ps0-ps1-foundations.md#2-indoor_voice) |
| 3 | `playback_speed` | Space-to-ellipsis (`...`) & underscore delimiter utilities | [`playback_speed.py`](playback_speed.py) | [Design](docs/system-designs/ps0-ps1-foundations.md#3-playback_speed) |
| 4 | `making_faces` | Emoticon converter (`:)`, `:(`, `^_^`) with UTF-8 console support | [`making_faces.py`](making_faces.py) | [Design](docs/system-designs/ps0-ps1-foundations.md#4-making_faces) |
| 5 | `Einstein` | Mass-energy equivalence `E = m * c^2` (`300,000,000 m/s` & `--exact`) | [`Einstein.py`](Einstein.py) | [Design](docs/system-designs/ps0-ps1-foundations.md#5-einstein) |
| 6 | `tip` | Restaurant tip calculator parsing `$` amounts & `%` rates | [`tip.py`](psets/ps0_functions/tip.py) | [Design](docs/system-designs/ps0-ps1-foundations.md#6-tip) |

### Problem Set 1 — Conditionals ([Design Spec](docs/system-designs/ps0-ps1-foundations.md))

| # | Module | Summary | Source | System Design |
|---|--------|---------|--------|---------------|
| 7 | `deep` | Validates Answer to the Great Question (`42` / `forty-two`) | [`deep.py`](psets/ps1_conditionals/deep.py) | [Design](docs/system-designs/ps0-ps1-foundations.md#7-deep) |
| 8 | `bank` | Home Federal Savings Bank greeting penalty calculator (`$0`/`$20`/`$100`) | [`bank.py`](psets/ps1_conditionals/bank.py) | [Design](docs/system-designs/ps0-ps1-foundations.md#8-bank) |
| 9 | `extensions` | File extension to IANA MIME type classifier | [`extensions.py`](psets/ps1_conditionals/extensions.py) | [Design](docs/system-designs/ps0-ps1-foundations.md#9-extensions) |
| 10 | `interpreter` | Binary arithmetic `'x op z'` evaluator with division guard | [`interpreter.py`](psets/ps1_conditionals/interpreter.py) | [Design](docs/system-designs/ps0-ps1-foundations.md#10-interpreter) |
| 11 | `meal` | 12-hour & 24-hour clock converter & meal schedule classifier | [`meal.py`](psets/ps1_conditionals/meal.py) | [Design](docs/system-designs/ps0-ps1-foundations.md#11-meal) |

### Problem Set 2 — Loops ([Design Spec](docs/system-designs/ps2-ps3-loops-exceptions.md))

| # | Module | Summary | Source | System Design |
|---|--------|---------|--------|---------------|
| 12 | `camel` | Converts `camelCase` identifiers to `snake_case` | [`camel.py`](psets/ps2_loops/camel.py) | [Design](docs/system-designs/ps2-ps3-loops-exceptions.md#12-camel) |
| 13 | `coke` | Stateful `CokeMachine` (`50` cents target, `{25, 10, 5}` coins) | [`coke.py`](psets/ps2_loops/coke.py) | [Design](docs/system-designs/ps2-ps3-loops-exceptions.md#13-coke) |
| 14 | `twttr` | Strips vowels (`AEIOUaeiou`) while keeping punctuation & digits | [`twttr.py`](psets/ps2_loops/twttr.py) | [Design](docs/system-designs/ps2-ps3-loops-exceptions.md#14-twttr) |
| 15 | `plates` | Massachusetts vanity license plate syntax & leading-zero validator | [`plates.py`](psets/ps2_loops/plates.py) | [Design](docs/system-designs/ps2-ps3-loops-exceptions.md#15-plates) |
| 16 | `nutrition` | FDA top-20 raw fruits calorie dictionary lookup | [`nutrition.py`](psets/ps2_loops/nutrition.py) | [Design](docs/system-designs/ps2-ps3-loops-exceptions.md#16-nutrition) |

### Problem Set 3 — Exceptions ([Design Spec](docs/system-designs/ps2-ps3-loops-exceptions.md))

| # | Module | Summary | Source | System Design |
|---|--------|---------|--------|---------------|
| 17 | `fuel` | Fuel fraction `X/Y` parser & gauge formatter (`E` / `%` / `F`) | [`fuel.py`](psets/ps3_exceptions/fuel.py) | [Design](docs/system-designs/ps2-ps3-loops-exceptions.md#17-fuel) |
| 18 | `taqueria` | Case-insensitive Baja Taqueria order total accumulator | [`taqueria.py`](psets/ps3_exceptions/taqueria.py) | [Design](docs/system-designs/ps2-ps3-loops-exceptions.md#18-taqueria) |
| 19 | `grocery` | Alphabetically sorted uppercase grocery item frequency tally | [`grocery.py`](psets/ps3_exceptions/grocery.py) | [Design](docs/system-designs/ps2-ps3-loops-exceptions.md#19-grocery) |
| 20 | `outdated` | Converts `M/D/YYYY` and `"Month D, YYYY"` to ISO `YYYY-MM-DD` | [`outdated.py`](psets/ps3_exceptions/outdated.py) | [Design](docs/system-designs/ps2-ps3-loops-exceptions.md#20-outdated) |

### Problem Set 4 — Libraries ([Design Spec](docs/system-designs/ps4-ps5-ps6-libraries-tests-files.md))

| # | Module | Summary | Source | System Design |
|---|--------|---------|--------|---------------|
| 21 | `emojize` | `:alias:` shortcode expander with stdlib dictionary & UTF-8 CLI | [`emojize.py`](psets/ps4_libraries/emojize.py) | [Design](docs/system-designs/ps4-ps5-ps6-libraries-tests-files.md#21-emojize) |
| 22 | `figlet` | Pure-Python 5x5 glyph ASCII art banner renderer (`block`, `slant`, `dotmatrix`) | [`figlet.py`](psets/ps4_libraries/figlet.py) | [Design](docs/system-designs/ps4-ps5-ps6-libraries-tests-files.md#22-figlet) |
| 23 | `adieu` | English Oxford-comma farewell list formatter | [`adieu.py`](psets/ps4_libraries/adieu.py) | [Design](docs/system-designs/ps4-ps5-ps6-libraries-tests-files.md#23-adieu) |
| 24 | `game` | Seedable integer guessing game over `[1, level]` | [`game.py`](psets/ps4_libraries/game.py) | [Design](docs/system-designs/ps4-ps5-ps6-libraries-tests-files.md#24-game) |
| 25 | `professor` | Interactive 10-problem Little Professor math quiz (`1..3` digits) | [`professor.py`](psets/ps4_libraries/professor.py) | [Design](docs/system-designs/ps4-ps5-ps6-libraries-tests-files.md#25-professor) |
| 26 | `bitcoin` | Bitcoin USD valuation via stdlib HTTP API + offline `--rate` mode | [`bitcoin.py`](psets/ps4_libraries/bitcoin.py) | [Design](docs/system-designs/ps4-ps5-ps6-libraries-tests-files.md#26-bitcoin) |

### Problem Set 5 — Unit Tests ([Design Spec](docs/system-designs/ps4-ps5-ps6-libraries-tests-files.md))

| # | Test Suite | Target Verified | Source | System Design |
|---|------------|-----------------|--------|---------------|
| 27 | `test_twttr` | Tests `psets.ps2_loops.twttr.shorten` | [`test_twttr.py`](tests/test_twttr.py) | [Design](docs/system-designs/ps4-ps5-ps6-libraries-tests-files.md#27-test_twttr) |
| 28 | `test_bank` | Tests `psets.ps1_conditionals.bank.value` | [`test_bank.py`](tests/test_bank.py) | [Design](docs/system-designs/ps4-ps5-ps6-libraries-tests-files.md#28-test_bank) |
| 29 | `test_plates` | Tests `psets.ps2_loops.plates.is_valid` | [`test_plates.py`](tests/test_plates.py) | [Design](docs/system-designs/ps4-ps5-ps6-libraries-tests-files.md#29-test_plates) |
| 30 | `test_fuel` | Tests `psets.ps3_exceptions.fuel` (`convert` & `gauge`) | [`test_fuel.py`](tests/test_fuel.py) | [Design](docs/system-designs/ps4-ps5-ps6-libraries-tests-files.md#30-test_fuel) |

### Problem Set 6 — File I/O ([Design Spec](docs/system-designs/ps4-ps5-ps6-libraries-tests-files.md))

| # | Module | Summary | Source | System Design |
|---|--------|---------|--------|---------------|
| 31 | `lines` | Counts non-blank, non-comment lines in `.py` files | [`lines.py`](psets/ps6_file_io/lines.py) | [Design](docs/system-designs/ps4-ps5-ps6-libraries-tests-files.md#31-lines) |
| 32 | `pizza` | Renders `.csv` menus into bordered ASCII `'grid'` tables | [`pizza.py`](psets/ps6_file_io/pizza.py) | [Design](docs/system-designs/ps4-ps5-ps6-libraries-tests-files.md#32-pizza) |
| 33 | `scourgify` | Normalizes `"Last, First", house` CSV into `first, last, house` | [`scourgify.py`](psets/ps6_file_io/scourgify.py) | [Design](docs/system-designs/ps4-ps5-ps6-libraries-tests-files.md#33-scourgify) |
| 34 | `shirt` | Composites bundled `shirt.png` overlay onto cropped photos (`Pillow`) | [`shirt.py`](psets/ps6_file_io/shirt.py) | [Design](docs/system-designs/ps4-ps5-ps6-libraries-tests-files.md#34-shirt) |

### Problem Set 7 — Regular Expressions ([Design Spec](docs/system-designs/ps7-ps8-regex-oop.md))

| # | Module | Summary | Source | System Design |
|---|--------|---------|--------|---------------|
| 35 | `numb3rs` | Strict IPv4 dotted-quad validator (`0..255`, no leading zeroes) | [`numb3rs.py`](psets/ps7_regex/numb3rs.py) | [Design](docs/system-designs/ps7-ps8-regex-oop.md#35-numb3rs) |
| 36 | `watch` | Extracts `<iframe>` YouTube embed URLs as `https://youtu.be/<id>` | [`watch.py`](psets/ps7_regex/watch.py) | [Design](docs/system-designs/ps7-ps8-regex-oop.md#36-watch) |
| 37 | `working` | Converts 12-hour schedules (`9:00 AM to 5:00 PM`) to 24-hour format | [`working.py`](psets/ps7_regex/working.py) | [Design](docs/system-designs/ps7-ps8-regex-oop.md#37-working) |
| 38 | `um` | Case-insensitive whole-word `\bum\b` occurrence counter | [`um.py`](psets/ps7_regex/um.py) | [Design](docs/system-designs/ps7-ps8-regex-oop.md#38-um) |
| 39 | `response` | Email address syntax validator (`Valid` / `Invalid`) | [`response.py`](psets/ps7_regex/response.py) | [Design](docs/system-designs/ps7-ps8-regex-oop.md#39-response) |

### Problem Set 8 — Object-Oriented Programming ([Design Spec](docs/system-designs/ps7-ps8-regex-oop.md))

| # | Module | Summary | Source | System Design |
|---|--------|---------|--------|---------------|
| 40 | `seasons` | Computes age in minutes since `YYYY-MM-DD` as English words | [`seasons.py`](psets/ps8_oop/seasons.py) | [Design](docs/system-designs/ps7-ps8-regex-oop.md#40-seasons) |
| 41 | `jar` | Bounded `Jar` cookie container (`deposit`, `withdraw`, `@property`) | [`jar.py`](psets/ps8_oop/jar.py) | [Design](docs/system-designs/ps7-ps8-regex-oop.md#41-jar) |
| 42 | `shirtificate` | Dependency-free A4 portrait PDF 1.4 graphic certificate generator | [`shirtificate.py`](psets/ps8_oop/shirtificate.py) | [Design](docs/system-designs/ps7-ps8-regex-oop.md#42-shirtificate) |

---

## Getting Started

### Prerequisites

- **Python 3.10+** (verified on **Python 3.14.7**; CI runs **Python 3.10, 3.12, and 3.13**)
- Optional for `psets/ps6_file_io/shirt.py`: `pip install -r requirements.txt` (`pillow>=10.0.0`). Every other module runs strictly on Python standard library.

### Compile & Run All Tests

```bash
python -m unittest discover -s tests -v
```

### Run Representative Modules from the CLI

```bash
python Einstein.py 50
python psets/ps0_functions/tip.py "$50.00" "15%"
python psets/ps1_conditionals/meal.py "7:30 a.m."
python psets/ps2_loops/plates.py CS50
python psets/ps3_exceptions/outdated.py "September 8, 1636"
python psets/ps4_libraries/figlet.py -f slant CS50
python psets/ps4_libraries/bitcoin.py 2 --rate 50000
python psets/ps6_file_io/lines.py Einstein.py
python psets/ps7_regex/working.py "9:00 AM to 5:00 PM"
python psets/ps8_oop/seasons.py 2000-01-01
```

---

## Contributing & License

Contributions are welcome—see [CONTRIBUTING.md](CONTRIBUTING.md).  
Licensed under the [MIT License](LICENSE).
