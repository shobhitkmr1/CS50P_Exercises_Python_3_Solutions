# System Designs — PS4, PS5 & PS6: Libraries, Unit Tests & File I/O (`#21`–`#34`)

[<- Back to Master System Design](../SYSTEM_DESIGN.md) | [<- Back to README](../../README.md)

Covers **6 library modules** (emoji expansion, pure-Python FIGlet banners, grammatical joins, testable RNG quizzes, stdlib Bitcoin API), **4 dedicated PS5 test suites**, and **4 File I/O processors** (Python SLOC counter, ASCII CSV grid renderer, roster CSV normalizer, Pillow shirt compositor).

```mermaid
flowchart TB
    L["PS4 Libraries"] --> PureLib["Stdlib Implementations: 21. emojize / 22. figlet / 23. adieu"]
    L --> Injectable["Injectable RNG / API: 24. game / 25. professor / 26. bitcoin"]
    T["PS5 Unit Tests"] --> Suites["27. test_twttr / 28. test_bank / 29. test_plates / 30. test_fuel"]
    F["PS6 File I/O"] --> IO["31. lines (.py) / 32. pizza (.csv) / 33. scourgify (CSV transform) / 34. shirt (RGBA composite)"]
```

## Module Index

| # | Module | Core Technique | Dependencies | Source |
|---|--------|----------------|--------------|--------|
| 21 | [`emojize`](#21-emojize) | Regex `:alias:` table + optional `emoji` | Stdlib | [`emojize.py`](../../psets/ps4_libraries/emojize.py) |
| 22 | [`figlet`](#22-figlet) | 5x5 font matrix + `block`/`slant`/`dotmatrix` | Stdlib | [`figlet.py`](../../psets/ps4_libraries/figlet.py) |
| 23 | [`adieu`](#23-adieu) | Grammatical Oxford-comma formatter | Stdlib | [`adieu.py`](../../psets/ps4_libraries/adieu.py) |
| 24 | [`game`](#24-game) | Seedable `random.Random` guessing FSM | Stdlib | [`game.py`](../../psets/ps4_libraries/game.py) |
| 25 | [`professor`](#25-professor) | Injectable RNG/IO 10-question quiz | Stdlib | [`professor.py`](../../psets/ps4_libraries/professor.py) |
| 26 | [`bitcoin`](#26-bitcoin) | `urllib.request` + schema adapter + `--rate` | Stdlib | [`bitcoin.py`](../../psets/ps4_libraries/bitcoin.py) |
| 27 | [`test_twttr`](#27-test_twttr) | PS5 `twttr.shorten` unit suite | Stdlib `unittest` | [`test_twttr.py`](../../tests/test_twttr.py) |
| 28 | [`test_bank`](#28-test_bank) | PS5 `bank.value` unit suite | Stdlib `unittest` | [`test_bank.py`](../../tests/test_bank.py) |
| 29 | [`test_plates`](#29-test_plates) | PS5 `plates.is_valid` unit suite | Stdlib `unittest` | [`test_plates.py`](../../tests/test_plates.py) |
| 30 | [`test_fuel`](#30-test_fuel) | PS5 `fuel.convert` & `gauge` unit suite | Stdlib `unittest` | [`test_fuel.py`](../../tests/test_fuel.py) |
| 31 | [`lines`](#31-lines) | `.py` effective SLOC counter | Stdlib `pathlib` | [`lines.py`](../../psets/ps6_file_io/lines.py) |
| 32 | [`pizza`](#32-pizza) | Pure-Python ASCII `'grid'` CSV formatter | Stdlib `csv` | [`pizza.py`](../../psets/ps6_file_io/pizza.py) |
| 33 | [`scourgify`](#33-scourgify) | `DictReader` -> normalized `DictWriter` | Stdlib `csv` | [`scourgify.py`](../../psets/ps6_file_io/scourgify.py) |
| 34 | [`shirt`](#34-shirt) | Extension validation + Pillow RGBA paste | `pillow` | [`shirt.py`](../../psets/ps6_file_io/shirt.py) |

---

### 21. emojize

- **Source**: [`emojize.py`](../../psets/ps4_libraries/emojize.py)
- **Design**: Built-in `EMOJI_ALIASES` resolves common CS50 `:alias:` shortcodes via single regex scan `_CODE_RE`, optionally cascading to third-party `emoji` if installed.
- **Complexity & Guards**: `O(n)` regex pass; `TypeError` on non-`str`, UTF-8 `stdout` safe reconfigure.

### 22. figlet

- **Source**: [`figlet.py`](../../psets/ps4_libraries/figlet.py)
- **Design**: Self-contained 5-row character glyph dictionary `_GLYPHS_5X5` renders `block`, `slant`, and `dotmatrix` styles cleanly without external `pyfiglet` binaries.
- **Complexity & Guards**: `O(n)` character join; validates `FONTS` raising `ValueError` or `"Invalid usage"` exit code `1` on unknown flags/fonts.

### 23. adieu

- **Source**: [`adieu.py`](../../psets/ps4_libraries/adieu.py)
- **Design**: Pure-Python English conjunction builder handling 1 (`"A"`), 2 (`"A and B"`), and 3+ (`"A, B, and C"`) names identically to `inflect.join()`.
- **Complexity & Guards**: `O(n)` total string join; raises `ValueError` when no non-blank names exist.

### 24. game

- **Source**: [`game.py`](../../psets/ps4_libraries/game.py)
- **Design**: Accepts injectable `random.Random` (`--seed`) and optional `--level`/`--guess` CLI flags alongside the reprompt loop (`Too small!`, `Too large!`, `Just right!`).
- **Complexity & Guards**: `O(1)` comparison; rejects `bool` and non-positive integers (`ValueError`).

### 25. professor

- **Source**: [`professor.py`](../../psets/ps4_libraries/professor.py)
- **Design**: `LEVEL_BOUNDS` maps difficulty `1..3` to exact ranges `(0,9)`, `(10,99)`, `(100,999)`. `run_quiz` injects `rng`, `input_fn`, and `output_fn` so full 10-question scoring + `EEE` retry logic is unit-testable without stalling stdin.
- **Complexity & Guards**: `O(problems * max_attempts)`; validates positive counts and difficulty `1..3`.

### 26. bitcoin

- **Source**: [`bitcoin.py`](../../psets/ps4_libraries/bitcoin.py)
- **Design**: Uses stdlib `urllib.request` with JSON schema normalization (`extract_usd_rate` supports both CoinCap `data.priceUsd` and legacy CoinDesk `bpi.USD.rate_float`) plus injectable `rate_provider` and offline `--rate` flag for deterministic tests.
- **Complexity & Guards**: `O(1)` formatting `f"${amount * rate:,.4f}"`; rejects missing/negative quantities and network/schema failures with exit code `1`.

### 27. test_twttr

- **Source**: [`test_twttr.py`](../../tests/test_twttr.py)
- **Design**: Dedicated PS5 `unittest.TestCase` testing vowel stripping across mixed case, punctuation/digits retention, empty strings, and vowel-only strings (`psets.ps2_loops.twttr.shorten`).

### 28. test_bank

- **Source**: [`test_bank.py`](../../tests/test_bank.py)
- **Design**: Dedicated PS5 `unittest.TestCase` verifying `$0` (`"hello"`), `$20` (`"h..."`), and `$100` tiers on `psets.ps1_conditionals.bank.value`.

### 29. test_plates

- **Source**: [`test_plates.py`](../../tests/test_plates.py)
- **Design**: Dedicated PS5 `unittest.TestCase` checking length bounds, 2-letter prefixes, zero-placement, interior digit interruptions, and punctuation rejection via `psets.ps2_loops.plates.is_valid`.

### 30. test_fuel

- **Source**: [`test_fuel.py`](../../tests/test_fuel.py)
- **Design**: Dedicated PS5 `unittest.TestCase` validating fraction conversions, `ZeroDivisionError`/`ValueError` propagation, and `E`/`%`/`F` gauge labels in `psets.ps3_exceptions.fuel`.

### 31. lines

- **Source**: [`lines.py`](../../psets/ps6_file_io/lines.py)
- **Design**: Separates pure string line counter `count_code_lines(source)` (skipping whitespace-only and `#`-prefixed trimmed lines) from `.py` path validation `count_file_lines`.
- **Complexity & Guards**: `O(L)` lines; rejects wrong arg count, non-`.py` suffix, and missing files with exit code `1`.

### 32. pizza

- **Source**: [`pizza.py`](../../psets/ps6_file_io/pizza.py)
- **Design**: Parses CSV rows via stdlib `csv.reader` and renders exact `tabulate`-compatible `+===+` / `+---+` bordered columns cleanly in pure Python.
- **Complexity & Guards**: `O(R * C)` grid sizing & rendering; enforces `.csv` extension and existing file path.

### 33. scourgify

- **Source**: [`scourgify.py`](../../psets/ps6_file_io/scourgify.py)
- **Design**: Splits `"Last, First"` column names with `split(",", 1)` into normalized `first`, `last`, `house` columns and auto-creates output parent directories cleanly.
- **Complexity & Guards**: `O(R)` CSV streaming; validates `name`/`house` column presence and exact 2-arg `.csv` paths.

### 34. shirt

- **Source**: [`shirt.py`](../../psets/ps6_file_io/shirt.py)
- **Design**: Bundles transparent `600x600` RGBA asset `shirt.png`, resizes/crops portraits via `ImageOps.fit`, alpha-composites the overlay, and handles `.jpg`/`.jpeg` RGB conversion automatically on save.
- **Complexity & Guards**: `O(W * H)` pixel composition; rejects unsupported extensions, mismatched input/output suffixes, missing files, and missing Pillow dependency cleanly.
