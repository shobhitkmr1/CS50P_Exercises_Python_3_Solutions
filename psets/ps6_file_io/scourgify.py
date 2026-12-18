"""CS50P Problem Set 6 — Scourgify CSV normalizer."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path
from typing import Iterable, Sequence

__all__ = ["clean_records", "scourgify_csv", "main"]


def clean_records(rows: Iterable[dict[str, str]]) -> list[dict[str, str]]:
    """Split 'Last, First' name column into {'first', 'last', 'house'} dictionaries."""
    cleaned: list[dict[str, str]] = []
    for row in rows:
        if "name" not in row or "house" not in row:
            raise ValueError("Input CSV must contain 'name' and 'house' columns.")
        parts = row["name"].split(",", 1)
        if len(parts) != 2:
            raise ValueError(f"Expected 'Last, First' format, got: {row['name']!r}")
        last, first = parts[0].strip(), parts[1].strip()
        cleaned.append({"first": first, "last": last, "house": row["house"].strip()})
    return cleaned


def scourgify_csv(input_path: str | Path, output_path: str | Path) -> int:
    """Transform input roster CSV and write normalized 'first,last,house' CSV."""
    src = Path(input_path)
    dst = Path(output_path)
    if src.suffix.lower() != ".csv" or dst.suffix.lower() != ".csv":
        raise ValueError("Both input and output paths must end with .csv.")
    if not src.is_file():
        raise FileNotFoundError(f"Could not read {src}")

    with src.open(newline="", encoding="utf-8") as infile:
        rows = clean_records(csv.DictReader(infile))

    dst.parent.mkdir(parents=True, exist_ok=True)
    with dst.open("w", newline="", encoding="utf-8") as outfile:
        writer = csv.DictWriter(outfile, fieldnames=["first", "last", "house"])
        writer.writeheader()
        writer.writerows(rows)
    return len(rows)


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point taking before.csv and after.csv arguments."""
    parser = argparse.ArgumentParser(description="Split CSV 'Last, First' names into first/last columns.")
    parser.add_argument("input_csv", nargs="?", help="Input CSV with name,house headers")
    parser.add_argument("output_csv", nargs="?", help="Output normalized CSV")
    parser.add_argument("extra", nargs="*", help=argparse.SUPPRESS)
    args = parser.parse_args(list(argv) if argv is not None else None)

    if args.input_csv is None or args.output_csv is None or args.extra:
        print("Too few command-line arguments" if args.output_csv is None else "Too many command-line arguments")
        return 1

    try:
        scourgify_csv(args.input_csv, args.output_csv)
    except (ValueError, FileNotFoundError, OSError) as exc:
        print(exc)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
