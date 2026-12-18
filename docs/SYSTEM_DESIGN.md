# System Design & Architecture — CS50P Exercises (Problem Sets 0–8)

[<- Back to README](../README.md)

This master document describes the repository architecture, zero-bloat stdlib design philosophy, import-safe CLI patterns, testing abstractions, CI pipeline, and **complete index of all 42 CS50P module system designs** across **Problem Sets 0 through 8**.

---

## 1. Repository & Package Architecture

```mermaid
flowchart TB
    Root["CS50_Exercises Repository (PS0 - PS8)"] --> LegacyRoot["Root Week 0 Modules (5): Hello_to_World, indoor_voice, playback_speed, making_faces, Einstein"]
    Root --> PS01["ps0_functions (1) & ps1_conditionals (5)"]
    Root --> PS23["ps2_loops (5) & ps3_exceptions (4)"]
    Root --> PS4["ps4_libraries (6): emojize, figlet, adieu, game, professor, bitcoin"]
    Root --> PS6["ps6_file_io (4): lines, pizza, scourgify, shirt"]
    Root --> PS78["ps7_regex (5) & ps8_oop (3)"]
    LegacyRoot & PS01 & PS23 & PS4 & PS6 & PS78 --> Tests["tests/ (PS5 unit modules + test_exercises + test_cs50p_all)"]
    Tests --> CI["GitHub Actions CI (Python 3.10, 3.12, 3.13)"]
```

### Engineering Principles

1. **Backwards-Compatible Root Preservation + Modular `psets/` Hierarchy**: The original 5 Week 0 modules remain at repository root (`Hello_to_World.py`, `indoor_voice.py`, `playback_speed.py`, `making_faces.py`, `Einstein.py`) while the remaining 32 CS50P modules live inside clean Problem-Set packages under `psets/`, paired with the 4 Problem Set 5 test modules under `tests/`.
2. **Import-Safe Pure APIs + TTY-Aware CLIs**: Every module exposes typed pure functions behind `__all__` and guards interactive execution under `if __name__ == "__main__": raise SystemExit(main())`. Interactive prompts only print to stdout when `sys.stdin.isatty()` is `True`, keeping piped tests clean.
3. **Minimal Dependencies (`stdlib`-First)**: **37 of 38 implementation modules** (plus all unit tests aside from image compositing) use **Python 3.10+ standard library only** (`re`, `csv`, `datetime`, `urllib.request`, `random`, `pathlib`, `argparse`, `unittest`). Only `psets/ps6_file_io/shirt.py` uses `Pillow` (`PIL.ImageOps`), declared cleanly in `requirements.txt`.
4. **Deterministic Verification of Interactive & Network Problems**: `game.py`, `professor.py`, `bitcoin.py`, and `seasons.py` support injectable RNGs (`random.Random`), injectable I/O/rate callables, and fixed reference dates/rates so automated tests verify full execution deterministically without network flakes or stdin deadlocks.

---

## 2. CI & Verification Pipeline

```mermaid
flowchart LR
    Trigger["Push / PR to main"] --> Checkout["actions/checkout@v4"]
    Checkout --> Matrix["Python Matrix (3.10, 3.12, 3.13)"]
    Matrix --> Deps["pip install -r requirements.txt (Pillow)"]
    Deps --> Compile["python -m py_compile (all .py files)"]
    Compile --> Tests["python -m unittest discover -s tests -v"]
    Tests --> Smoke["CLI Smoke Checks Across Problem Sets 0-8"]
```

---

## 3. Per-Program System Design Index (`#1`–`#42`)

### Specification Volumes (`docs/system-designs/`)

| Part | Problem Sets | Module Range | Specification |
|---|---|---|---|
| Part 1 | Lecture 0, PS0 & PS1 | `#1`–`#11` | [ps0-ps1-foundations.md](system-designs/ps0-ps1-foundations.md) |
| Part 2 | PS2 & PS3 | `#12`–`#20` | [ps2-ps3-loops-exceptions.md](system-designs/ps2-ps3-loops-exceptions.md) |
| Part 3 | PS4, PS5 & PS6 | `#21`–`#34` | [ps4-ps5-ps6-libraries-tests-files.md](system-designs/ps4-ps5-ps6-libraries-tests-files.md) |
| Part 4 | PS7 & PS8 | `#35`–`#42` | [ps7-ps8-regex-oop.md](system-designs/ps7-ps8-regex-oop.md) |

### Master Index (`#1`–`#42`)

| # | Module | Problem Set | Design Focus | System Design |
|---|--------|-------------|--------------|---------------|
| 1 | `Hello_to_World` | Week 0 (Root) | Stripped greeting formatter + blank validation | [Spec](system-designs/ps0-ps1-foundations.md#1-hello_to_world) |
| 2 | `indoor_voice` | PS0 (Root) | Case conversion pipeline + TTY-safe input | [Spec](system-designs/ps0-ps1-foundations.md#2-indoor_voice) |
| 3 | `playback_speed` | PS0 (Root) | Parameterized delimiter replacer (line continuation fixed) | [Spec](system-designs/ps0-ps1-foundations.md#3-playback_speed) |
| 4 | `making_faces` | PS0 (Root) | Unicode escape table (`lib2to3` bug removed) | [Spec](system-designs/ps0-ps1-foundations.md#4-making_faces) |
| 5 | `Einstein` | PS0 (Root) | Arbitrary-precision `E = mc^2` (`300_000_000` m/s fix) | [Spec](system-designs/ps0-ps1-foundations.md#5-einstein) |
| 6 | `tip` | PS0 | Currency `$` & `%` parser (`dollars_to_float`, `percent_to_float`) | [Spec](system-designs/ps0-ps1-foundations.md#6-tip) |
| 7 | `deep` | PS1 | Normalized `frozenset` membership (`42`, `forty-two`) | [Spec](system-designs/ps0-ps1-foundations.md#7-deep) |
| 8 | `bank` | PS1 | Ordered prefix penalty tiers (`$0`, `$20`, `$100`) | [Spec](system-designs/ps0-ps1-foundations.md#8-bank) |
| 9 | `extensions` | PS1 | Case-insensitive MIME suffix lookup table | [Spec](system-designs/ps0-ps1-foundations.md#9-extensions) |
| 10 | `interpreter` | PS1 | Dispatch-table `x op z` floating-point evaluator | [Spec](system-designs/ps0-ps1-foundations.md#10-interpreter) |
| 11 | `meal` | PS1 | Dual 12h/24h regex clock & inclusive meal windows | [Spec](system-designs/ps0-ps1-foundations.md#11-meal) |
| 12 | `camel` | PS2 | Boundary-aware `camelCase` -> `snake_case` converter | [Spec](system-designs/ps2-ps3-loops-exceptions.md#12-camel) |
| 13 | `coke` | PS2 | Stateful `CokeMachine` coin accumulator (`50` cents) | [Spec](system-designs/ps2-ps3-loops-exceptions.md#13-coke) |
| 14 | `twttr` | PS2 | ASCII vowel `frozenset` stripper (`shorten`) | [Spec](system-designs/ps2-ps3-loops-exceptions.md#14-twttr) |
| 15 | `plates` | PS2 | Single-pass Massachusetts vanity plate validator (`is_valid`) | [Spec](system-designs/ps2-ps3-loops-exceptions.md#15-plates) |
| 16 | `nutrition` | PS2 | Case-insensitive 20-item FDA fruit calorie map | [Spec](system-designs/ps2-ps3-loops-exceptions.md#16-nutrition) |
| 17 | `fuel` | PS3 | Exception-safe `X/Y` parser (`convert`) & gauge (`E`/`%`/`F`) | [Spec](system-designs/ps2-ps3-loops-exceptions.md#17-fuel) |
| 18 | `taqueria` | PS3 | Case-folded menu lookup & `EOFError` accumulator | [Spec](system-designs/ps2-ps3-loops-exceptions.md#18-taqueria) |
| 19 | `grocery` | PS3 | `Counter` tally + uppercase sorted summary | [Spec](system-designs/ps2-ps3-loops-exceptions.md#19-grocery) |
| 20 | `outdated` | PS3 | Numeric/textual middle-endian date -> ISO `YYYY-MM-DD` | [Spec](system-designs/ps2-ps3-loops-exceptions.md#20-outdated) |
| 21 | `emojize` | PS4 | Regex `:alias:` Unicode table + optional `emoji` delegation | [Spec](system-designs/ps4-ps5-ps6-libraries-tests-files.md#21-emojize) |
| 22 | `figlet` | PS4 | Built-in 5x5 glyph matrix ASCII art banner renderer | [Spec](system-designs/ps4-ps5-ps6-libraries-tests-files.md#22-figlet) |
| 23 | `adieu` | PS4 | Pure-Python Oxford-comma farewell joiner | [Spec](system-designs/ps4-ps5-ps6-libraries-tests-files.md#23-adieu) |
| 24 | `game` | PS4 | Seedable guessing game (`generate_secret`, `evaluate_guess`) | [Spec](system-designs/ps4-ps5-ps6-libraries-tests-files.md#24-game) |
| 25 | `professor` | PS4 | Level-bounded addition quiz with injectable RNG/I/O | [Spec](system-designs/ps4-ps5-ps6-libraries-tests-files.md#25-professor) |
| 26 | `bitcoin` | PS4 | Stdlib `urllib.request` spot-rate fetcher & offline `--rate` | [Spec](system-designs/ps4-ps5-ps6-libraries-tests-files.md#26-bitcoin) |
| 27 | `test_twttr` | PS5 | Unit tests verifying `twttr.shorten` | [Spec](system-designs/ps4-ps5-ps6-libraries-tests-files.md#27-test_twttr) |
| 28 | `test_bank` | PS5 | Unit tests verifying `bank.value` | [Spec](system-designs/ps4-ps5-ps6-libraries-tests-files.md#28-test_bank) |
| 29 | `test_plates` | PS5 | Unit tests verifying `plates.is_valid` | [Spec](system-designs/ps4-ps5-ps6-libraries-tests-files.md#29-test_plates) |
| 30 | `test_fuel` | PS5 | Unit tests verifying `fuel.convert` & `fuel.gauge` | [Spec](system-designs/ps4-ps5-ps6-libraries-tests-files.md#30-test_fuel) |
| 31 | `lines` | PS6 | Effective Python SLOC counter (skipping comments/blanks) | [Spec](system-designs/ps4-ps5-ps6-libraries-tests-files.md#31-lines) |
| 32 | `pizza` | PS6 | Stdlib `csv` ASCII `grid` table formatter | [Spec](system-designs/ps4-ps5-ps6-libraries-tests-files.md#32-pizza) |
| 33 | `scourgify` | PS6 | CSV `"Last, First"` splitter into `first,last,house` | [Spec](system-designs/ps4-ps5-ps6-libraries-tests-files.md#33-scourgify) |
| 34 | `shirt` | PS6 | Bundled PNG overlay + `Pillow` `ImageOps.fit` compositor | [Spec](system-designs/ps4-ps5-ps6-libraries-tests-files.md#34-shirt) |
| 35 | `numb3rs` | PS7 | Strict IPv4 octet regex validator (no leading zeros) | [Spec](system-designs/ps7-ps8-regex-oop.md#35-numb3rs) |
| 36 | `watch` | PS7 | HTML `<iframe>` YouTube embed extractor (`youtu.be`) | [Spec](system-designs/ps7-ps8-regex-oop.md#36-watch) |
| 37 | `working` | PS7 | Strict 12-hour schedule regex -> 24-hour `HH:MM` converter | [Spec](system-designs/ps7-ps8-regex-oop.md#37-working) |
| 38 | `um` | PS7 | Case-insensitive `\bum\b` word-boundary counter | [Spec](system-designs/ps7-ps8-regex-oop.md#38-um) |
| 39 | `response` | PS7 | RFC-bound email validator (`Valid` / `Invalid`) | [Spec](system-designs/ps7-ps8-regex-oop.md#39-response) |
| 40 | `seasons` | PS8 | `date.fromisoformat` age-in-minutes & pure English words | [Spec](system-designs/ps7-ps8-regex-oop.md#40-seasons) |
| 41 | `jar` | PS8 | Encapsulated `Jar` cookie inventory class (`@property`) | [Spec](system-designs/ps7-ps8-regex-oop.md#41-jar) |
| 42 | `shirtificate` | PS8 | Dependency-free A4 PDF 1.4 graphic certificate writer | [Spec](system-designs/ps7-ps8-regex-oop.md#42-shirtificate) |
