# Contributing to CS50 Exercises

Thank you for contributing!

## Development Guidelines

1. Place Problem-Set implementations in the matching `psets/ps*` package using Python 3.10+ standard library wherever possible (`from __future__ import annotations`, full type hints, and docstrings).
2. Guard CLI entry points with `if __name__ == "__main__": raise SystemExit(main())` so modules remain cleanly importable.
3. Add or update unit and CLI integration tests under `tests/`.
4. Update the `README.md` catalog when adding or modifying exercises.

## Local Verification

```bash
pip install -r requirements.txt
python -m unittest discover -s tests -v
```
