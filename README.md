# CS50P Exercises — Python 3 Solutions (Problem Sets 0–8)

[![CI](https://github.com/shobhitkmr1/CS50_Exercises/actions/workflows/ci.yml/badge.svg)](https://github.com/shobhitkmr1/CS50_Exercises/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Exercises](https://img.shields.io/badge/CS50P-42%20Verified%20Modules-2EA44F)
![Tests](https://img.shields.io/badge/Tests-27%20Passed-2EA44F)
![License](https://img.shields.io/badge/License-MIT-blue)

Simple, readable Python 3 solutions for **Problem Sets 0–8** of Harvard's **CS50's Introduction to Programming with Python (CS50P)**—organized cleanly into `psets/` week folders, accompanied by Problem Set 5 unit tests, automated integration tests, and GitHub Actions CI.

---

## Architecture Overview

See **[docs/SYSTEM_DESIGN.md](docs/SYSTEM_DESIGN.md)** for the repository layout, CS50P style conventions, and CI workflow.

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
    PS0 & PS1 & PS2 & PS3 & PS4 & PS6 & PS7 & PS8 --> Tests["tests/ (4 PS5 suites + integration tests)"]
    Tests --> CI["GitHub Actions CI (Python 3.10, 3.12, 3.13)"]
```

---

## Program Catalog (42 CS50P Modules: Problem Sets 0–8)

### Problem Set 0 — Functions & Variables (`psets/ps0_functions/`)

| # | Module | Summary | Source |
|---|--------|---------|--------|
| 1 | `Hello_to_World` | Prints Hello World greeting | [`Hello_to_World.py`](psets/ps0_functions/Hello_to_World.py) |
| 2 | `indoor_voice` | Converts text to lowercase and uppercase | [`indoor_voice.py`](psets/ps0_functions/indoor_voice.py) |
| 3 | `playback_speed` | Replaces spaces with `...` and underscores | [`playback_speed.py`](psets/ps0_functions/playback_speed.py) |
| 4 | `making_faces` | Converts `:)` `☹` `^_^` emoticons into emojis | [`making_faces.py`](psets/ps0_functions/making_faces.py) |
| 5 | `Einstein` | Computes `E = m * c^2` (`c = 300,000,000` m/s) | [`Einstein.py`](psets/ps0_functions/Einstein.py) |
| 6 | `tip` | Parses `$` meal cost and `%` tip rate | [`tip.py`](psets/ps0_functions/tip.py) |

### Problem Set 1 — Conditionals (`psets/ps1_conditionals/`)

| # | Module | Summary | Source |
|---|--------|---------|--------|
| 7 | `deep` | Checks `42` / `forty-two` / `forty two` | [`deep.py`](psets/ps1_conditionals/deep.py) |
| 8 | `bank` | Bank greeting fee (`$0`, `$20`, or `$100`) | [`bank.py`](psets/ps1_conditionals/bank.py) |
| 9 | `extensions` | Maps filename extensions to MIME types | [`extensions.py`](psets/ps1_conditionals/extensions.py) |
| 10 | `interpreter` | Evaluates simple `'x op z'` math expressions | [`interpreter.py`](psets/ps1_conditionals/interpreter.py) |
| 11 | `meal` | Classifies 12-hour or 24-hour time into meals | [`meal.py`](psets/ps1_conditionals/meal.py) |

### Problem Set 2 — Loops (`psets/ps2_loops/`)

| # | Module | Summary | Source |
|---|--------|---------|--------|
| 12 | `camel` | Converts `camelCase` to `snake_case` | [`camel.py`](psets/ps2_loops/camel.py) |
| 13 | `coke` | 50-cent coin vending machine loop (`25`, `10`, `5`) | [`coke.py`](psets/ps2_loops/coke.py) |
| 14 | `twttr` | Removes vowels (`A`, `E`, `I`, `O`, `U`) from text | [`twttr.py`](psets/ps2_loops/twttr.py) |
| 15 | `plates` | Validates vanity license plate format rules | [`plates.py`](psets/ps2_loops/plates.py) |
| 16 | `nutrition` | FDA top-20 raw fruits calorie dictionary lookup | [`nutrition.py`](psets/ps2_loops/nutrition.py) |

### Problem Set 3 — Exceptions (`psets/ps3_exceptions/`)

| # | Module | Summary | Source |
|---|--------|---------|--------|
| 17 | `fuel` | Fuel fraction `X/Y` percentage & gauge (`E`, `%`, `F`) | [`fuel.py`](psets/ps3_exceptions/fuel.py) |
| 18 | `taqueria` | Running total order calculator ending on `Ctrl-D` | [`taqueria.py`](psets/ps3_exceptions/taqueria.py) |
| 19 | `grocery` | Sorted uppercase grocery count summary | [`grocery.py`](psets/ps3_exceptions/grocery.py) |
| 20 | `outdated` | Formats `M/D/YYYY` or `"Month D, YYYY"` as `YYYY-MM-DD` | [`outdated.py`](psets/ps3_exceptions/outdated.py) |

### Problem Set 4 — Libraries (`psets/ps4_libraries/`)

| # | Module | Summary | Source |
|---|--------|---------|--------|
| 21 | `emojize` | Converts `:alias:` codes into Unicode emojis | [`emojize.py`](psets/ps4_libraries/emojize.py) |
| 22 | `figlet` | Renders 5x5 ASCII banners (`block`, `slant`, `dotmatrix`) | [`figlet.py`](psets/ps4_libraries/figlet.py) |
| 23 | `adieu` | Joins names with English Oxford commas | [`adieu.py`](psets/ps4_libraries/adieu.py) |
| 24 | `game` | Interactive random guessing game | [`game.py`](psets/ps4_libraries/game.py) |
| 25 | `professor` | 10-question Little Professor addition quiz | [`professor.py`](psets/ps4_libraries/professor.py) |
| 26 | `bitcoin` | Calculates USD value of `N` Bitcoin via live API | [`bitcoin.py`](psets/ps4_libraries/bitcoin.py) |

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
| 31 | `lines` | Counts code lines in `.py` files (excluding blanks & comments) | [`lines.py`](psets/ps6_file_io/lines.py) |
| 32 | `pizza` | Displays `.csv` menus as ASCII bordered grid tables | [`pizza.py`](psets/ps6_file_io/pizza.py) |
| 33 | `scourgify` | Splits `"Last, First", house` CSV into `first, last, house` | [`scourgify.py`](psets/ps6_file_io/scourgify.py) |
| 34 | `shirt` | Overlays `shirt.png` onto cropped portrait photos (`Pillow`) | [`shirt.py`](psets/ps6_file_io/shirt.py) |

### Problem Set 7 — Regular Expressions (`psets/ps7_regex/`)

| # | Module | Summary | Source |
|---|--------|---------|--------|
| 35 | `numb3rs` | Regex validation for IPv4 addresses (`0..255`) | [`numb3rs.py`](psets/ps7_regex/numb3rs.py) |
| 36 | `watch` | Shortens YouTube `<iframe>` embed URLs to `youtu.be` | [`watch.py`](psets/ps7_regex/watch.py) |
| 37 | `working` | Converts `9:00 AM to 5:00 PM` into 24-hour `09:00 to 17:00` | [`working.py`](psets/ps7_regex/working.py) |
| 38 | `um` | Counts standalone `"um"` words case-insensitively | [`um.py`](psets/ps7_regex/um.py) |
| 39 | `response` | Validates email address format (`Valid` / `Invalid`) | [`response.py`](psets/ps7_regex/response.py) |

### Problem Set 8 — Object-Oriented Programming (`psets/ps8_oop/`)

| # | Module | Summary | Source |
|---|--------|---------|--------|
| 40 | `seasons` | Prints age in minutes since birth date in English words | [`seasons.py`](psets/ps8_oop/seasons.py) |
| 41 | `jar` | `Jar` cookie container class (`deposit`, `withdraw`, `size`) | [`jar.py`](psets/ps8_oop/jar.py) |
| 42 | `shirtificate` | Generates `shirtificate.pdf` with centered CS50 shirt graphic | [`shirtificate.py`](psets/ps8_oop/shirtificate.py) |

---

## Getting Started

### Prerequisites

- **Python 3.10+** (verified on **Python 3.14.7**)
- Install dependencies for `shirt.py` & `bitcoin.py`:
  ```bash
  pip install -r requirements.txt
  ```

### Run Any Exercise

```bash
python psets/ps0_functions/Hello_to_World.py
python psets/ps0_functions/Einstein.py
python psets/ps1_conditionals/meal.py
python psets/ps2_loops/plates.py
python psets/ps4_libraries/figlet.py -f slant
python psets/ps6_file_io/lines.py psets/ps0_functions/Einstein.py
python psets/ps8_oop/seasons.py
```

### Run All Unit Tests

```bash
python -m unittest discover -s tests -v
```

---

## Contributing & License

Contributions are welcome—see [CONTRIBUTING.md](CONTRIBUTING.md).  
Licensed under the [MIT License](LICENSE).
