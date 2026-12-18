def is_valid(s):
    if not (2 <= len(s) <= 6):
        return False
    if not s[:2].isalpha():
        return False
    if not s.isalnum():
        return False

    seen_number = False
    for ch in s:
        if ch.isdigit():
            if not seen_number and ch == "0":
                return False
            seen_number = True
        elif seen_number:
            return False

    return True


def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


if __name__ == "__main__":
    main()
