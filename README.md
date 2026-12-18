# CS50 Exercises (Python 3)

[![CI](https://github.com/shobhitkmr1/CS50_Exercises/actions/workflows/ci.yml/badge.svg)](https://github.com/shobhitkmr1/CS50_Exercises/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Tests](https://img.shields.io/badge/Tests-17%20Passed-2EA44F)
![License](https://img.shields.io/badge/License-MIT-blue)

A clean, modular collection of **CS50P Week 0 Python exercises** upgraded with pure importable functions, strict type/boundary validation, TTY-aware CLI entry points, automated unit + subprocess integration tests, and individual system design documentation.

---

## Architecture Overview

See **[docs/SYSTEM_DESIGN.md](docs/SYSTEM_DESIGN.md)** for the repository architecture, bug fixes, engineering invariants, and dedicated per-program system designs for all 5 exercises.

```mermaid
flowchart TB
    Repo["CS50_Exercises (Python 3 Stdlib)"] --> E1["1. Hello_to_World.py (greet)"]
    Repo --> E2["2. indoor_voice.py (to_indoor_voice / to_uppercase)"]
    Repo --> E3["3. playback_speed.py (slow_down / underscores)"]
    Repo --> E4["4. making_faces.py (EMOTICON_MAP + UTF-8 CLI)"]
    Repo --> E5["5. Einstein.py (E = m * c^2, c = 300,000,000 m/s)"]
    E1 & E2 & E3 & E4 & E5 --> Tests["tests/test_exercises.py (unittest + CLI subprocess)"]
    Tests --> CI["GitHub Actions CI (Python 3.10, 3.12, 3.13)"]
```

---

## Exercise Catalog (5 Programs)

| # | Module | Summary | Source | System Design |
|---|--------|---------|--------|---------------|
| 1 | `Hello_to_World` | Greeting formatter with whitespace normalization & blank guard | [`Hello_to_World.py`](Hello_to_World.py) | [Design](docs/SYSTEM_DESIGN.md#1-hello_to_world) |
| 2 | `indoor_voice` | Case converter returning lowercase indoor voice & uppercase | [`indoor_voice.py`](indoor_voice.py) | [Design](docs/SYSTEM_DESIGN.md#2-indoor_voice) |
| 3 | `playback_speed` | Space-to-ellipsis (`...`) & underscore/space delimiter utilities | [`playback_speed.py`](playback_speed.py) | [Design](docs/SYSTEM_DESIGN.md#3-playback_speed) |
| 4 | `making_faces` | Emoticon converter (`:)`, `:(`, `^_^`) with UTF-8 console support | [`making_faces.py`](making_faces.py) | [Design](docs/SYSTEM_DESIGN.md#4-making_faces) |
| 5 | `Einstein` | Mass-energy equivalence `E = m * c^2` (`300,000,000 m/s` & `--exact` SI option) | [`Einstein.py`](Einstein.py) | [Design](docs/SYSTEM_DESIGN.md#5-einstein) |

---

## Getting Started

### Prerequisites

- **Python 3.10+** (verified on **Python 3.14.7**; CI runs **Python 3.10, 3.12, and 3.13**) — standard library only, zero external packages required.

### Run Individual Programs

Each script supports both direct CLI arguments and interactive / piped `stdin`:

```bash
python Hello_to_World.py
python Hello_to_World.py "CS50"

python indoor_voice.py "HELLO, CS50"
python playback_speed.py "This is CS50"
python making_faces.py "Hello :) and :("

python Einstein.py 50
python Einstein.py --exact 1
```

### Compile & Run Automated Tests

```bash
python -m py_compile Hello_to_World.py indoor_voice.py playback_speed.py making_faces.py Einstein.py tests/test_exercises.py
python -m unittest discover -s tests -v
```

---

## Contributing & License

Contributions are welcome—see [CONTRIBUTING.md](CONTRIBUTING.md).  
Licensed under the [MIT License](LICENSE).
