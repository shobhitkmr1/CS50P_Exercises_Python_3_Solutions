def slow_down(text):
    return text.replace(" ", "...")


def main():
    text = input("Enter text: ")
    print(slow_down(text))
    print(text.replace(" ", "_"))
    print(text.replace("_", " "))


if __name__ == "__main__":
    main()
