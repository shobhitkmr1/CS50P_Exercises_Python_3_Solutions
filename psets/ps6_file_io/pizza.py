import csv
import sys


def format_grid_table(rows):
    if not rows:
        return ""
    widths = [max(len(row[i]) for row in rows) for i in range(len(rows[0]))]
    line = "+" + "+".join("-" * (w + 2) for w in widths) + "+"
    header_line = "+" + "+".join("=" * (w + 2) for w in widths) + "+"

    def draw_row(row):
        return "|" + "|".join(f" {row[i]:<{widths[i]}} " for i in range(len(row))) + "|"

    out = [line, draw_row(rows[0]), header_line]
    for row in rows[1:]:
        out.append(draw_row(row))
        out.append(line)
    return "\n".join(out)


def main():
    if len(sys.argv) < 2:
        sys.exit("Too few command-line arguments")
    if len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")

    filename = sys.argv[1]
    if not filename.endswith(".csv"):
        sys.exit("Not a CSV file")

    try:
        with open(filename, newline="", encoding="utf-8") as file:
            rows = list(csv.reader(file))
    except FileNotFoundError:
        sys.exit("File does not exist")

    print(format_grid_table(rows))


if __name__ == "__main__":
    main()
