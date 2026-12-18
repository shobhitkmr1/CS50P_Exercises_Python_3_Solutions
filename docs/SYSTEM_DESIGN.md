# System Design & Architecture — CS50P Exercises

[<- Back to README](../README.md)

This document describes the repository-level package layout, cross-cutting runtime guarantees (import safety, TTY prompt hygiene, UTF-8 console support, deterministic testing), and CI verification pipeline for **CS50_Exercises**.

---

## 1. Repository Package Architecture

```mermaid
flowchart TB
    Root["CS50_Exercises (PS0 - PS8)"] --> PS0["psets/ps0_functions (6): Hello_to_World, indoor_voice, playback_speed, making_faces, Einstein, tip"]
    Root --> PS1["psets/ps1_conditionals (5): deep, bank, extensions, interpreter, meal"]
    Root --> PS2["psets/ps2_loops (5): camel, coke, twttr, plates, nutrition"]
    Root --> PS3["psets/ps3_exceptions (4): fuel, taqueria, grocery, outdated"]
    Root --> PS4["psets/ps4_libraries (6): emojize, figlet, adieu, game, professor, bitcoin"]
    Root --> PS6["psets/ps6_file_io (4): lines, pizza, scourgify, shirt"]
    Root --> PS7["psets/ps7_regex (5): numb3rs, watch, working, um, response"]
    Root --> PS8["psets/ps8_oop (3): seasons, jar, shirtificate"]
    PS0 & PS1 & PS2 & PS3 & PS4 & PS6 & PS7 & PS8 --> Tests["tests/ (PS5 unit modules + test_exercises + test_cs50p_all)"]
    Tests --> CI["GitHub Actions CI (Python 3.10, 3.12, 3.13)"]
```

### Core Engineering Decisions

1. **Unified Folder Hierarchy (`psets/` + `tests/`)**: All 38 implementation modules live cleanly grouped by CS50P Problem Set under `psets/ps0_functions/` through `psets/ps8_oop/`, paired with all 6 test suites (Problem Set 5 modules + integration runners) under `tests/` and zero loose `.py` scripts at repository root.
2. **Import-Safe Pure APIs + TTY-Aware CLIs**: Every module exposes typed public helpers behind `__all__` and executes interactive/CLI logic solely inside `main(argv)` under `if __name__ == "__main__": raise SystemExit(main())`. Interactive prompts check `sys.stdin.isatty()` so piped automated runs produce clean stdout.
3. **Standard-Library First**: 37 of 38 implementation modules run purely on Python 3.10+ standard library (including pure-Python emoji alias lookup, 5x5 ASCII banners, ASCII grid CSV tables, English cardinal words, and raw PDF 1.4 generation). Only `psets/ps6_file_io/shirt.py` depends on `Pillow`, isolated in `requirements.txt`.
4. **Deterministic Testing Abstraction**: `game.py`, `professor.py`, `bitcoin.py`, and `seasons.py` accept injectable RNGs, I/O callbacks, spot-rate providers/flags (`--rate`), and reference dates so `unittest` stays fast and completely deterministic.

---

## 2. Verification & CI Pipeline

```mermaid
flowchart LR
    Trigger["Push / PR to main"] --> Checkout["actions/checkout@v4"]
    Checkout --> Matrix["Python Matrix (3.10, 3.12, 3.13)"]
    Matrix --> Deps["pip install -r requirements.txt"]
    Deps --> Compile["python -m py_compile (all .py files)"]
    Compile --> Tests["python -m unittest discover -s tests -v"]
    Tests --> Smoke["Representative CLI Smoke Checks (PS0-PS8)"]
```
