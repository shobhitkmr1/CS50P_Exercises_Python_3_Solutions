# Contributing to CS50 Exercises

Thank you for contributing!

## Development Guidelines

1. Keep modules self-contained using Python 3.10+ standard library only (`from __future__ import annotations`, full type hints, and docstrings).
2. Guard CLI execution with `if __name__ == "__main__": raise SystemExit(main())` so modules remain safely importable.
3. Add or update unit and CLI integration tests in `tests/test_exercises.py`.
4. Update `README.md` and `docs/SYSTEM_DESIGN.md` to document architecture, invariants, and complexity.

## Local Verification

```bash
python -m py_compile Hello_to_World.py indoor_voice.py playback_speed.py making_faces.py Einstein.py tests/test_exercises.py
python -m unittest discover -s tests -v
```
