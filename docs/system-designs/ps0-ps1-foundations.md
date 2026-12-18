# System Designs — Lecture 0, PS0 & PS1: Functions & Conditionals (`#1`–`#11`)

[<- Back to Master System Design](../SYSTEM_DESIGN.md) | [<- Back to README](../../README.md)

Covers all **11 foundational Python modules** spanning strings, formatted currency/math expressions, conditional branching, MIME extension lookup, and 12/24-hour clock parsing.

```mermaid
flowchart LR
    Fnd["PS0 & PS1 Modules"] --> IO["Greeting & Text: 1. Hello_to_World / 2. indoor_voice / 3. playback_speed / 4. making_faces"]
    Fnd --> Calc["Physics & Tipping: 5. Einstein / 6. tip"]
    Fnd --> Logic["Conditionals & Parsing: 7. deep / 8. bank / 9. extensions / 10. interpreter / 11. meal"]
```

## Module Index

| # | Module | Core Technique | Time Complexity | Space Complexity | Source |
|---|--------|----------------|-----------------|------------------|--------|
| 1 | [`Hello_to_World`](#1-hello_to_world) | Stripped string greeting | `O(n)` | `O(n)` | [`Hello_to_World.py`](../../Hello_to_World.py) |
| 2 | [`indoor_voice`](#2-indoor_voice) | Case conversion pipeline | `O(n)` | `O(n)` | [`indoor_voice.py`](../../indoor_voice.py) |
| 3 | [`playback_speed`](#3-playback_speed) | Substring delimiter replacement | `O(n)` | `O(n)` | [`playback_speed.py`](../../playback_speed.py) |
| 4 | [`making_faces`](#4-making_faces) | Static `EMOTICON_MAP` + UTF-8 IO | `O(k * n)` | `O(n)` | [`making_faces.py`](../../making_faces.py) |
| 5 | [`Einstein`](#5-einstein) | Integer `m * c^2` (`300_000_000` m/s) | `O(1)` | `O(1)` | [`Einstein.py`](../../Einstein.py) |
| 6 | [`tip`](#6-tip) | Currency/percent string parsing | `O(n)` | `O(n)` | [`tip.py`](../../psets/ps0_functions/tip.py) |
| 7 | [`deep`](#7-deep) | Normalized set membership | `O(n)` | `O(n)` | [`deep.py`](../../psets/ps1_conditionals/deep.py) |
| 8 | [`bank`](#8-bank) | Prefix tier branching (`$0/$20/$100`) | `O(n)` | `O(n)` | [`bank.py`](../../psets/ps1_conditionals/bank.py) |
| 9 | [`extensions`](#9-extensions) | `MIME_TYPES` suffix table lookup | `O(k + n)` | `O(n)` | [`extensions.py`](../../psets/ps1_conditionals/extensions.py) |
| 10 | [`interpreter`](#10-interpreter) | Dispatch map arithmetic evaluator | `O(1)` | `O(1)` | [`interpreter.py`](../../psets/ps1_conditionals/interpreter.py) |
| 11 | [`meal`](#11-meal) | Regex 12h/24h fractional hours | `O(1)` | `O(1)` | [`meal.py`](../../psets/ps1_conditionals/meal.py) |

---

### 1. Hello_to_World

- **Source**: [`Hello_to_World.py`](../../Hello_to_World.py)
- **API Contract**: `greet(target: str = "World") -> str`, `main(argv=None) -> int`
- **Design**: Validates non-blank strings via `str.strip()`, emits `Hello {cleaned}`, and guards execution under `__main__`.
- **Complexity & Guards**: `O(n)` time/space; raises `TypeError` on non-`str` and `ValueError` on blank targets.

### 2. indoor_voice

- **Source**: [`indoor_voice.py`](../../indoor_voice.py)
- **API Contract**: `to_indoor_voice(text: str) -> str`, `to_uppercase(text: str) -> str`, `transform_voice(text: str) -> tuple[str, str]`
- **Design**: Validates string input via `_require_str`, handles empty string CLI arguments safely via `" ".join(args.text)`, and uses TTY-aware prompting (`sys.stdin.isatty()`).
- **Complexity & Guards**: `O(n)` time/space; raises `TypeError` on non-`str`, handles `EOFError` returning exit code `1`.

### 3. playback_speed

- **Source**: [`playback_speed.py`](../../playback_speed.py)
- **API Contract**: `slow_down(text, separator="...")`, `spaces_to_underscores`, `underscores_to_spaces`, `format_playback`
- **Design**: Fixed trailing line-continuation syntax quirk and decomposed string delimiter transformations into pure parameterized functions.
- **Complexity & Guards**: `O(n)` time/space; raises `TypeError` for non-string text or separator.

### 4. making_faces

- **Source**: [`making_faces.py`](../../making_faces.py)
- **API Contract**: `EMOTICON_MAP: dict[str, str]`, `convert(faces: str) -> str`
- **Design**: Removed Python 3.13+-incompatible `lib2to3.pytree.convert` import, mapped `:)`, `:(`, and `^_^` to explicit Unicode escape constants, and reconfigures `stdout` UTF-8 safely on CLI run.
- **Complexity & Guards**: `O(k * n)` (`k = 3`); raises `TypeError` on non-`str`.

### 5. Einstein

- **Source**: [`Einstein.py`](../../Einstein.py)
- **API Contract**: `SPEED_OF_LIGHT_MPS = 300_000_000`, `EXACT_SPEED_OF_LIGHT_MPS = 299_792_458`, `compute_energy(mass_kg: int, *, exact_c: bool = False) -> int`
- **Design**: Fixed legacy `800000000` bug to CS50P's exact integer `300_000_000` m/s (with `--exact` option for SI speed of light) using exact arbitrary-precision integers.
- **Complexity & Guards**: `O(1)` integer math; explicitly rejects `bool` and non-`int` via `TypeError` and negative mass via `ValueError`.

### 6. tip

- **Source**: [`tip.py`](../../psets/ps0_functions/tip.py)
- **API Contract**: `dollars_to_float(dollars: str) -> float`, `percent_to_float(percent: str) -> float`, `compute_tip(dollars: str, percent: str) -> float`
- **Design**: Strips `$` and `%` affixes cleanly with `removeprefix`/`removesuffix` prior to `float` conversion.
- **Complexity & Guards**: `O(n)` parse; raises `TypeError` on non-`str` and `ValueError` on non-numeric or negative inputs.

### 7. deep

- **Source**: [`deep.py`](../../psets/ps1_conditionals/deep.py)
- **API Contract**: `VALID_ANSWERS: frozenset[str]`, `answer_thought(answer: str) -> str`
- **Design**: Collapses internal whitespace and case-folds with `.strip().lower().split()` before O(1) `frozenset` membership check against `{"42", "forty-two", "forty two"}`.
- **Complexity & Guards**: `O(n)` normalization; raises `TypeError` on non-`str`.

### 8. bank

- **Source**: [`bank.py`](../../psets/ps1_conditionals/bank.py)
- **API Contract**: `value(greeting: str) -> int`
- **Design**: Normalizes `.strip().lower()` once and orders `"hello"` (`$0`) before `"h"` (`$20`) fallback (`$100`) so prefix overlap never misroutes.
- **Complexity & Guards**: `O(n)` time/space; raises `TypeError` on non-`str`.

### 9. extensions

- **Source**: [`extensions.py`](../../psets/ps1_conditionals/extensions.py)
- **API Contract**: `MIME_TYPES: dict[str, str]`, `media_type(filename: str) -> str`
- **Design**: Suffix-scans normalized filenames against `MIME_TYPES` (supporting `.jpg`/`.jpeg` aliases cleanly) defaulting to `"application/octet-stream"`.
- **Complexity & Guards**: `O(n + k)` (`k = 7` MIME entries); raises `TypeError` on non-`str`.

### 10. interpreter

- **Source**: [`interpreter.py`](../../psets/ps1_conditionals/interpreter.py)
- **API Contract**: `evaluate(expression: str) -> float`
- **Design**: Replaces branching with an operator dispatch table `_OPERATORS` (`+`, `-`, `*`, `/` -> `operator` functions) on exact 3-token `'x op z'` expressions.
- **Complexity & Guards**: `O(1)` arithmetic evaluation; raises `ValueError` on malformed token counts/operators and `ZeroDivisionError` on divisor `0`.

### 11. meal

- **Source**: [`meal.py`](../../psets/ps1_conditionals/meal.py)
- **API Contract**: `convert(time: str) -> float`, `classify_meal(hours: float) -> str | None`
- **Design**: Unified regex `_TIME_RE` handles both 24-hour `H:MM` and 12-hour `H:MM a.m./p.m.` formats cleanly (mapping `12 AM -> 0`, `12 PM -> 12`) and evaluates inclusive CS50 meal windows `[7, 8]`, `[12, 13]`, `[18, 19]`.
- **Complexity & Guards**: `O(1)` bounded parse; raises `ValueError` on out-of-range hours/minutes or malformed patterns.
