# System Design & Architecture — CS50P Exercises

[<- Back to README](../README.md)

This document describes the folder structure, simple beginner-friendly CS50P coding conventions, dependency choices, and CI workflow for **CS50_Exercises**.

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

1. **Unified Folder Structure (`psets/` + `tests/`)**: All 38 Problem Set scripts live inside topic packages under `psets/ps0_functions/` through `psets/ps8_oop/`, paired with Problem Set 5 and integration suites under `tests/`.
2. **Clean, Readable CS50P Python Style**: Each exercise uses short, idiomatic Python functions (`def main():`, standard `input()`, basic exception handling) guarded with `if __name__ == "__main__": main()` so every script is simple to read and cleanly importable by `tests/`.
3. **Minimal Dependencies**: Standard library covers string formatting, loops, regex validation, CSV tables, calendar math, and PDF 1.4 generation; `Pillow` (`shirt.py`) and `requests` (`bitcoin.py`) are isolated in `requirements.txt`.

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
