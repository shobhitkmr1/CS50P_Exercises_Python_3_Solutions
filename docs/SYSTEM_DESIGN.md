# System Design & Architecture — CS50 Exercises

[<- Back to README](../README.md)

This document defines the overall repository architecture, cross-cutting runtime guarantees (import safety, TTY prompt hygiene, UTF-8 handling, and validation), and dedicated per-program system designs for every module in **CS50_Exercises**.

---

## 1. System Architecture & Engineering Principles

```mermaid
flowchart LR
    Caller["Python Importer or CLI User"] --> Guard{"Invocation Mode"}
    Guard -- "import module" --> PureAPI["Pure Public Functions (__all__)"]
    Guard -- "CLI argv provided" --> ArgParser["argparse Entry Point -> main()"]
    Guard -- "CLI no argv + TTY" --> Prompt["Interactive input(prompt)"]
    Guard -- "CLI no argv + Pipe" --> CleanStdin["Silent input('') for clean stdout"]
    PureAPI & ArgParser & Prompt & CleanStdin --> Output["Exit Code 0 / Formatted stdout"]
```

1. **Zero External Runtime Dependencies**: All 5 modules rely strictly on Python 3.10+ standard library primitives (`argparse`, `sys`, `typing`), ensuring zero-setup execution on any OS.
2. **Import Safety**: Every CLI driver is encapsulated behind `main(argv)` and `if __name__ == "__main__": raise SystemExit(main())` so test harnesses and downstream callers can import functions without triggering blocking `input()` calls.
3. **TTY-Aware Prompting**: Interactive scripts emit human-friendly prompts only when `sys.stdin.isatty()` is `True`, keeping piped `stdin` automation output completely clean.
4. **Key Fixes Over Baseline**:
   - **`making_faces.py`**: Removed `from lib2to3.pytree import convert` (removed in Python 3.13+, which caused `ModuleNotFoundError` at runtime) and configured UTF-8 `stdout` safely for emoji rendering.
   - **`Einstein.py`**: Corrected the speed of light constant from `800000000` to CS50P's exact integer `300_000_000` m/s (with `--exact` option for SI `299_792_458` m/s) and rejected negative/boolean inputs.
   - **`playback_speed.py`**: Removed the trailing backslash line-continuation quirk on line 4 and structured transformations into pure functions.

---

## 2. Verification & CI Pipeline

```mermaid
flowchart LR
    Push["Push / PR to main"] --> Checkout["actions/checkout@v4"]
    Checkout --> Matrix["Python Matrix (3.10, 3.12, 3.13)"]
    Matrix --> Bytecode["python -m py_compile"]
    Bytecode --> Unit["python -m unittest discover -s tests -v"]
    Unit --> Smoke["Subprocess CLI Smoke Runs"]
```

---

## 3. Per-Program System Designs (`#1`–`#5`)

| # | Program | Primary Mechanism | Time Complexity | Space Complexity | Source |
|---|---------|-------------------|-----------------|------------------|--------|
| 1 | [`Hello_to_World`](#1-hello_to_world) | Stripped string interpolation + validation | `O(n)` | `O(n)` | [`Hello_to_World.py`](../Hello_to_World.py) |
| 2 | [`indoor_voice`](#2-indoor_voice) | Single-pass Unicode `.lower()` / `.upper()` | `O(n)` | `O(n)` | [`indoor_voice.py`](../indoor_voice.py) |
| 3 | [`playback_speed`](#3-playback_speed) | Substring delimiter substitution pipeline | `O(n)` | `O(n)` | [`playback_speed.py`](../playback_speed.py) |
| 4 | [`making_faces`](#4-making_faces) | Static emoticon lookup table + UTF-8 IO | `O(n * k)` | `O(n)` | [`making_faces.py`](../making_faces.py) |
| 5 | [`Einstein`](#5-einstein) | Arbitrary-precision integer `m * c^2` math | `O(1)` (`m < 10^9`) | `O(1)` | [`Einstein.py`](../Einstein.py) |

### 1. Hello_to_World

- **Source**: [`Hello_to_World.py`](../Hello_to_World.py)
- **Architecture & Responsibility**: Stateless greeting formatter accepting an optional target name via Python API or positional CLI argument.
- **API Contract**:
  - `greet(target: str = "World") -> str`
  - `main(argv: Sequence[str] | None = None) -> int`
- **Algorithm & Design Trade-offs**: Trims leading/trailing whitespace before interpolating `"Hello {cleaned}"` rather than reading `sys.argv` manually or hardcoding `"Hello World"` at import time.
- **Complexity**: `O(n)` time and output space where `n = len(target)`.
- **Invariants & Failure Guards**: Raises `TypeError` when `target` is not `str` and `ValueError` when blank (`""` or whitespace-only). CLI returns exit code `1` cleanly on validation failure.
- **Verification**: Covered in `tests/test_exercises.py::TestHelloToWorld` (unit + CLI subprocess tests).

### 2. indoor_voice

- **Source**: [`indoor_voice.py`](../indoor_voice.py)
- **Architecture & Responsibility**: Provides bidirectional case normalization functions (`to_indoor_voice`, `to_uppercase`, `transform_voice`) alongside a TTY-aware CLI.
- **API Contract**:
  - `to_indoor_voice(text: str) -> str`
  - `to_uppercase(text: str) -> str`
  - `transform_voice(text: str) -> tuple[str, str]`
  - `main(argv: Sequence[str] | None = None) -> int`
- **Algorithm & Design Trade-offs**: Centralizes `isinstance(text, str)` validation in `_require_str(text)` and preserves empty-string CLI arguments cleanly via `args.text` list presence (`" ".join(args.text)` vs interactive `input()`).
- **Complexity**: `O(n)` time and output string space (`n = len(text)`).
- **Invariants & Failure Guards**: Rejects non-`str` inputs (`None`, ints) with `TypeError`; catches `EOFError` on closed stdin returning exit code `1`.
- **Verification**: Covered in `tests/test_exercises.py::TestIndoorVoice` (API + `argv` + piped `stdin` tests).

### 3. playback_speed

- **Source**: [`playback_speed.py`](../playback_speed.py)
- **Architecture & Responsibility**: Delimiter-replacement text pipeline supporting CS50's `" "` -> `"..."` transformation as well as underscore replacements (`spaces_to_underscores`, `underscores_to_spaces`).
- **API Contract**:
  - `slow_down(text: str, separator: str = "...") -> str`
  - `spaces_to_underscores(text: str) -> str`
  - `underscores_to_spaces(text: str) -> str`
  - `format_playback(text: str) -> tuple[str, str, str]`
  - `main(argv: Sequence[str] | None = None) -> int`
- **Algorithm & Design Trade-offs**: Parameterizes `separator` cleanly on `slow_down` (defaulting to `"..."`) and composes all three original outputs through `format_playback` without repeating input validation logic.
- **Complexity**: `O(n)` time per linear scan and `O(n)` output space.
- **Invariants & Failure Guards**: `_require_str` validates both input text and custom `separator` arguments (`TypeError` otherwise); handles `EOFError` gracefully in CLI mode.
- **Verification**: Covered in `tests/test_exercises.py::TestPlaybackSpeed`.

### 4. making_faces

- **Source**: [`making_faces.py`](../making_faces.py)
- **Architecture & Responsibility**: Rule-based text-to-emoji converter mapping ASCII emoticons (`:)`, `:(`, `^_^`) to Unicode code points (`\U0001F642`, `\u2639\uFE0F`, `\U0001F60A`) via an extensible dictionary (`EMOTICON_MAP`).
- **API Contract**:
  - `EMOTICON_MAP: dict[str, str]`
  - `convert(faces: str) -> str`
  - `main(argv: Sequence[str] | None = None) -> int`
- **Algorithm & Design Trade-offs**: Removed broken `from lib2to3.pytree import convert` (which prevented execution on Python 3.13+ where stdlib `lib2to3` was removed). Uses explicit `\U`/`\u` code-point escapes for editor/encoding independence and calls `sys.stdout.reconfigure(encoding="utf-8", errors="replace")` in `main()` to prevent `UnicodeEncodeError` on legacy Windows `cp1252` streams.
- **Complexity**: `O(k * n)` where `n = len(faces)` and `k = len(EMOTICON_MAP)` (`k = 3`, effectively `O(n)`).
- **Invariants & Failure Guards**: Rejects non-`str` inputs with `TypeError`; handles `EOFError` returning exit code `1`.
- **Verification**: Covered in `tests/test_exercises.py::TestMakingFaces` (unit + UTF-8 subprocess stdout + piped stdin).

### 5. Einstein

- **Source**: [`Einstein.py`](../Einstein.py)
- **Architecture & Responsibility**: Computes relativistic mass-energy equivalence $E = mc^2$ in Joules using Python's arbitrary-precision `int` arithmetic (no 32/64-bit integer overflow).
- **API Contract**:
  - `SPEED_OF_LIGHT_MPS: int = 300_000_000`
  - `EXACT_SPEED_OF_LIGHT_MPS: int = 299_792_458`
  - `compute_energy(mass_kg: int, *, exact_c: bool = False) -> int`
  - `main(argv: Sequence[str] | None = None) -> int`
- **Algorithm & Design Trade-offs**: Fixed the legacy `c = 800000000` constant defect to match CS50P's exact $c = 300,000,000\text{ m/s}$ spec while exposing `exact_c=True` (`--exact` CLI flag) for SI precision ($299,792,458\text{ m/s}$). Integer exponentiation avoids IEEE-754 floating-point precision loss for exact integer masses.
- **Complexity**: `O(1)` arithmetic time and space (fixed multi-word `int` scaling logarithmically with input magnitude for extreme integers).
- **Invariants & Failure Guards**: Explicitly rejects `bool` (`isinstance(mass_kg, bool)` since `bool` subclasses `int` in Python) and floats/strings via `TypeError`, rejects `mass_kg < 0` via `ValueError`, and exits with code `1` on invalid CLI integer parsing or EOF.
- **Verification**: Covered in `tests/test_exercises.py::TestEinstein`.
