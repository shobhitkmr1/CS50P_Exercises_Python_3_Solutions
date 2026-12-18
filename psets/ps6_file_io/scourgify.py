import csv
import sys


def clean_rows(rows):
    cleaned = []
    for row in rows:
        last, first = row["name"].split(",")
        cleaned.append({
            "first": first.strip(),
            "last": last.strip(),
            "house": row["house"].strip(),
        })
    return cleaned


def main():
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    if len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")

    before, after = sys.argv[1], sys.argv[2]
    try:
        with open(before, newline="", encoding="utf-8") as infile:
            rows = clean_rows(csv.DictReader(infile))
    except FileNotFoundError:
        sys.exit(f"Could not read {before}")

    with open(after, "w", newline="", encoding="utf-8") as outfile:
        writer = csv.DictWriter(outfile, fieldnames=["first", "last", "house"])
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
