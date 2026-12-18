def shorten(word):
    result = ""
    for ch in word:
        if ch.lower() not in ("a", "e", "i", "o", "u"):
            result += ch
    return result


def main():
    text = input("Input: ")
    print("Output:", shorten(text))


if __name__ == "__main__":
    main()
