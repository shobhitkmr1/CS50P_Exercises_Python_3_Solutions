def farewell(names):
    if len(names) == 1:
        return f"Adieu, adieu, to {names[0]}"
    if len(names) == 2:
        return f"Adieu, adieu, to {names[0]} and {names[1]}"
    return f"Adieu, adieu, to {', '.join(names[:-1])}, and {names[-1]}"


def main():
    names = []
    while True:
        try:
            name = input("Name: ").strip()
            if name:
                names.append(name)
        except EOFError:
            print()
            break

    if names:
        print(farewell(names))


if __name__ == "__main__":
    main()
