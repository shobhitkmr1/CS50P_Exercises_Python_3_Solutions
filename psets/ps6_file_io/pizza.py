"""CS50P Problem Set 6 — Pizza Py ASCII grid table formatter."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path
from typing import Sequence

__all__ = ["read_csv_rows", "format_grid_table", "main"]


def read_csv_rows(path: str | Path) -> list[list[str]]:
    """Validate '.csv' path and read all non-empty CSV rows."""
    target = Path(path)
    if target.suffix.lower() != ".csv":
        raise ValueError("Not a CSV file (.csv required).")
    if not target.is_file():
        raise FileNotFoundError(f"File does not exist: {target}")
    with target.open(newline="", encoding="utf-8") as handle:
        return [row for row in csv.reader(handle) if row]


def format_grid_table(rows: Sequence[Sequence[str]]) -> str:
    """Format rows with header at index 0 into an ASCII 'grid' table (pure Python)."""
    if not rows:
        return ""
    col_count = max(len(r) for r in rows)
    normalized = [list(r) + [""] * (col_count - len(r)) for r in rows]
    widths = [max(len(str(row[c])) for row in normalized) for c in range(col_count)]

    border = "+" + "+".join("-" * (w + 2) for w in widths) + "+"
    header_sep = "+" + "+".join("=" * (w + 2) for w in widths) + "+"

    def fmt_row(row: Sequence[str]) -> str:
        cells = [f" {str(row[c]):<{widths[c]}} " for c in range(col_count)]
        return "|" + "|".join(cells) + "|"

    out = [border, fmt_row(normalized[0]), header_sep]
    for data_row in normalized[1:]:
        out.append(fmt_row(data_row))
        out.append(border)
    return "\n".join(out)


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point rendering a CSV menu file as an ASCII grid."""
    parser = argparse.ArgumentParser(description="Format CSV menu data as an ASCII grid table.")
    parser.add_argument("path", nargs="?", help="Path to CSV file")
    parser.add_argument("extra", nargs="*", help=argparse.SUPPRESS)
    args = parser.parse_args(list(argv) if argv is not None else None)

    if args.path is None or args.extra:
        print("Too few command-line arguments" if args.path is None else "Too many command-line arguments")
        return 1

    try:
        rows = read_csv_rows(args.path)
        print(format_grid_table(rows))
    except (ValueError, FileNotFoundError, OSError) as exc:
        print(exc)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
