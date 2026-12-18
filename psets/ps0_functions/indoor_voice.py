def to_indoor_voice(text):
    return text.lower()


def main():
    text = input("Enter some input: ")
    print("Convert into Lowercase:", text.lower())
    print("Convert into Uppercase:", text.upper())


if __name__ == "__main__":
    main()
