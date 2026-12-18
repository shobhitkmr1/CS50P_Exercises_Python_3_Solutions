# Contributing to CS50 Exercises

Thank you for contributing!

## Development Guidelines

1. Keep modules self-contained using Python 3.10+ standard library wherever possible (`from __future__ import annotations`, full type hints, and docstrings).
2. Place Problem-Set implementations in the matching `psets/ps*` package and guard CLI entry points with `if __name__ == "__main__": raise SystemExit(main())`.
3. Add or update unit and CLI integration tests under `tests/`.
4. Update `README.md`, `docs/SYSTEM_DESIGN.md`, and the matching `docs/system-designs/*.md` file.

## Local Verification

```bash
pip install -r requirements.txt
python -m unittest discover -s tests -v
```
