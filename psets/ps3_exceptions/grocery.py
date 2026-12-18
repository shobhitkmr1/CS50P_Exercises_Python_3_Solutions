def count_items(items):
    counts = {}
    for item in items:
        key = item.strip().upper()
        if key:
            counts[key] = counts.get(key, 0) + 1
    return sorted(counts.items())


def main():
    items = []
    while True:
        try:
            items.append(input())
        except EOFError:
            break

    for item, count in count_items(items):
        print(f"{count} {item}")


if __name__ == "__main__":
    main()
