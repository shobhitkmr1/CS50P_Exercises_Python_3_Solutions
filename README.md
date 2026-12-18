# CS50P Exercises — Complete Python 3 Collection (Problem Sets 0–8)

[![CI](https://github.com/shobhitkmr1/CS50_Exercises/actions/workflows/ci.yml/badge.svg)](https://github.com/shobhitkmr1/CS50_Exercises/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Exercises](https://img.shields.io/badge/CS50P-42%20Verified%20Modules-2EA44F)
![Tests](https://img.shields.io/badge/Tests-39%20Passed-2EA44F)
![License](https://img.shields.io/badge/License-MIT-blue)

A structured collection of **all 42 modules across Problem Sets 0–8** of Harvard's **CS50's Introduction to Programming with Python (CS50P)**—organized cleanly into topic packages under `psets/` and `tests/`, hardened with input validation, TTY-aware CLIs, automated tests, and GitHub Actions CI.

---

## Architecture Overview

See **[docs/SYSTEM_DESIGN.md](docs/SYSTEM_DESIGN.md)** for the repository folder architecture, engineering principles, dependency boundaries, and CI pipeline.

```mermaid
flowchart TB
    Repo["CS50_Exercises (PS0 - PS8)"] --> PS0["psets/ps0_functions/ (6 modules)"]
    Repo --> PS1["psets/ps1_conditionals/ (5 modules)"]
    Repo --> PS2["psets/ps2_loops/ (5 modules)"]
    Repo --> PS3["psets/ps3_exceptions/ (4 modules)"]
    Repo --> PS4["psets/ps4_libraries/ (6 modules)"]
    Repo --> PS6["psets/ps6_file_io/ (4 modules)"]
    Repo --> PS7["psets/ps7_regex/ (5 modules)"]
    Repo --> PS8["psets/ps8_oop/ (3 modules)"]
    PS0 & PS1 & PS2 & PS3 & PS4 & PS6 & PS7 & PS8 --> Tests["tests/ (4 PS5 modules + unit/CLI suites)"]
    Tests --> CI["GitHub Actions CI (Python 3.10, 3.12, 3.13)"]
```

---

## Program Catalog (42 CS50P Modules: Problem Sets 0–8)

### Problem Set 0 — Functions & Variables (`psets/ps0_functions/`)

| # | Module | Summary | Source |
|---|--------|---------|--------|
| 1 | `Hello_to_World` | Greeting formatter with whitespace normalization & blank guard | [`Hello_to_World.py`](psets/ps0_functions/Hello_to_World.py) |
| 2 | `indoor_voice` | Case converter returning lowercase indoor voice & uppercase | [`indoor_voice.py`](psets/ps0_functions/indoor_voice.py) |
| 3 | `playback_speed` | Space-to-ellipsis (`...`) & underscore delimiter utilities | [`playback_speed.py`](psets/ps0_functions/playback_speed.py) |
| 4 | `making_faces` | Emoticon converter (`:)`, `:(`, `^_^`) with UTF-8 console support | [`making_faces.py`](psets/ps0_functions/making_faces.py) |
| 5 | `Einstein` | Mass-energy equivalence `E = m * c^2` (`300,000,000 m/s` & `--exact`) | [`Einstein.py`](psets/ps0_functions/Einstein.py) |
| 6 | `tip` | Restaurant tip calculator parsing `$` amounts & `%` rates | [`tip.py`](psets/ps0_functions/tip.py) |

### Problem Set 1 — Conditionals (`psets/ps1_conditionals/`)

| # | Module | Summary | Source |
|---|--------|---------|--------|
| 7 | `deep` | Validates Answer to the Great Question (`42` / `forty-two`) | [`deep.py`](psets/ps1_conditionals/deep.py) |
| 8 | `bank` | Home Federal Savings Bank greeting penalty calculator (`$0`/`$20`/`$100`) | [`bank.py`](psets/ps1_conditionals/bank.py) |
| 9 | `extensions` | File extension to IANA MIME type classifier | [`extensions.py`](psets/ps1_conditionals/extensions.py) |
| 10 | `interpreter` | Binary arithmetic `'x op z'` evaluator with division guard | [`interpreter.py`](psets/ps1_conditionals/interpreter.py) |
| 11 | `meal` | 12-hour & 24-hour clock converter & meal schedule classifier | [`meal.py`](psets/ps1_conditionals/meal.py) |

### Problem Set 2 — Loops (`psets/ps2_loops/`)

| # | Module | Summary | Source |
|---|--------|---------|--------|
| 12 | `camel` | Converts `camelCase` identifiers to `snake_case` | [`camel.py`](psets/ps2_loops/camel.py) |
| 13 | `coke` | Stateful `CokeMachine` (`50` cents target, `{25, 10, 5}` coins) | [`coke.py`](psets/ps2_loops/coke.py) |
| 14 | `twttr` | Strips vowels (`AEIOUaeiou`) while keeping punctuation & digits | [`twttr.py`](psets/ps2_loops/twttr.py) |
| 15 | `plates` | Massachusetts vanity license plate syntax & leading-zero validator | [`plates.py`](psets/ps2_loops/plates.py) |
| 16 | `nutrition` | FDA top-20 raw fruits calorie dictionary lookup | [`nutrition.py`](psets/ps2_loops/nutrition.py) |

### Problem Set 3 — Exceptions (`psets/ps3_exceptions/`)

| # | Module | Summary | Source |
|---|--------|---------|--------|
| 17 | `fuel` | Fuel fraction `X/Y` parser & gauge formatter (`E` / `%` / `F`) | [`fuel.py`](psets/ps3_exceptions/fuel.py) |
| 18 | `taqueria` | Case-insensitive Baja Taqueria order total accumulator | [`taqueria.py`](psets/ps3_exceptions/taqueria.py) |
| 19 | `grocery` | Alphabetically sorted uppercase grocery item frequency tally | [`grocery.py`](psets/ps3_exceptions/grocery.py) |
| 20 | `outdated` | Converts `M/D/YYYY` and `"Month D, YYYY"` to ISO `YYYY-MM-DD` | [`outdated.py`](psets/ps3_exceptions/outdated.py) |

### Problem Set 4 — Libraries (`psets/ps4_libraries/`)

| # | Module | Summary | Source |
|---|--------|---------|--------|
| 21 | `emojize` | `:alias:` shortcode expander with stdlib dictionary & UTF-8 CLI | [`emojize.py`](psets/ps4_libraries/emojize.py) |
| 22 | `figlet` | Pure-Python 5x5 glyph ASCII art banner renderer (`block`, `slant`, `dotmatrix`) | [`figlet.py`](psets/ps4_libraries/figlet.py) |
| 23 | `adieu` | English Oxford-comma farewell list formatter | [`adieu.py`](psets/ps4_libraries/adieu.py) |
| 24 | `game` | Seedable integer guessing game over `[1, level]` | [`game.py`](psets/ps4_libraries/game.py) |
| 25 | `professor` | Interactive 10-problem Little Professor math quiz (`1..3` digits) | [`professor.py`](psets/ps4_libraries/professor.py) |
| 26 | `bitcoin` | Bitcoin USD valuation via stdlib HTTP API + offline `--rate` mode | [`bitcoin.py`](psets/ps4_libraries/bitcoin.py) |

### Problem Set 5 — Unit Tests (`tests/`)

| # | Test Suite | Target Verified | Source |
|---|------------|-----------------|--------|
| 27 | `test_twttr` | Tests `psets.ps2_loops.twttr.shorten` | [`test_twttr.py`](tests/test_twttr.py) |
| 28 | `test_bank` | Tests `psets.ps1_conditionals.bank.value` | [`test_bank.py`](tests/test_bank.py) |
| 29 | `test_plates` | Tests `psets.ps2_loops.plates.is_valid` | [`test_plates.py`](tests/test_plates.py) |
| 30 | `test_fuel` | Tests `psets.ps3_exceptions.fuel` (`convert` & `gauge`) | [`test_fuel.py`](tests/test_fuel.py) |

### Problem Set 6 — File I/O (`psets/ps6_file_io/`)

| # | Module | Summary | Source |
|---|--------|---------|--------|
| 31 | `lines` | Counts non-blank, non-comment lines in `.py` files | [`lines.py`](psets/ps6_file_io/lines.py) |
| 32 | `pizza` | Renders `.csv` menus into bordered ASCII `'grid'` tables | [`pizza.py`](psets/ps6_file_io/pizza.py) |
| 33 | `scourgify` | Normalizes `"Last, First", house` CSV into `first, last, house` | [`scourgify.py`](psets/ps6_file_io/scourgify.py) |
| 34 | `shirt` | Composites bundled `shirt.png` overlay onto cropped photos (`Pillow`) | [`shirt.py`](psets/ps6_file_io/shirt.py) |

### Problem Set 7 — Regular Expressions (`psets/ps7_regex/`)

| # | Module | Summary | Source |
|---|--------|---------|--------|
| 35 | `numb3rs` | Strict IPv4 dotted-quad validator (`0..255`, no leading zeroes) | [`numb3rs.py`](psets/ps7_regex/numb3rs.py) |
| 36 | `watch` | Extracts `<iframe>` YouTube embed URLs as `https://youtu.be/<id>` | [`watch.py`](psets/ps7_regex/watch.py) |
| 37 | `working` | Converts 12-hour schedules (`9:00 AM to 5:00 PM`) to 24-hour format | [`working.py`](psets/ps7_regex/working.py) |
| 38 | `um` | Case-insensitive whole-word `\bum\b` occurrence counter | [`um.py`](psets/ps7_regex/um.py) |
| 39 | `response` | Email address syntax validator (`Valid` / `Invalid`) | [`response.py`](psets/ps7_regex/response.py) |

### Problem Set 8 — Object-Oriented Programming (`psets/ps8_oop/`)

| # | Module | Summary | Source |
|---|--------|---------|--------|
| 40 | `seasons` | Computes age in minutes since `YYYY-MM-DD` as English words | [`seasons.py`](psets/ps8_oop/seasons.py) |
| 41 | `jar` | Bounded `Jar` cookie container (`deposit`, `withdraw`, `@property`) | [`jar.py`](psets/ps8_oop/jar.py) |
| 42 | `shirtificate` | Dependency-free A4 portrait PDF 1.4 graphic certificate generator | [`shirtificate.py`](psets/ps8_oop/shirtificate.py) |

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
python psets/ps0_functions/Hello_to_World.py "CS50"
python psets/ps0_functions/Einstein.py 50
python psets/ps0_functions/tip.py "$50.00" "15%"
python psets/ps1_conditionals/meal.py "7:30 a.m."
python psets/ps2_loops/plates.py CS50
python psets/ps3_exceptions/outdated.py "September 8, 1636"
python psets/ps4_libraries/figlet.py -f slant CS50
python psets/ps4_libraries/bitcoin.py 2 --rate 50000
python psets/ps6_file_io/lines.py psets/ps0_functions/Einstein.py
python psets/ps7_regex/working.py "9:00 AM to 5:00 PM"
python psets/ps8_oop/seasons.py 2000-01-01
```

---

## Contributing & License

Contributions are welcome—see [CONTRIBUTING.md](CONTRIBUTING.md).  
Licensed under the [MIT License](LICENSE).
