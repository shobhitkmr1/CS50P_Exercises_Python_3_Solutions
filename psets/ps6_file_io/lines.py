import sys


def count_code_lines(lines):
    count = 0
    for line in lines:
        stripped = line.lstrip()
        if stripped and not stripped.startswith("#"):
            count += 1
    return count


def main():
    if len(sys.argv) < 2:
        sys.exit("Too few command-line arguments")
    if len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")

    filename = sys.argv[1]
    if not filename.endswith(".py"):
        sys.exit("Not a Python file")

    try:
        with open(filename, encoding="utf-8") as file:
            print(count_code_lines(file))
    except FileNotFoundError:
        sys.exit("File does not exist")


if __name__ == "__main__":
    main()
