def is_forty_two(answer):
    text = answer.strip().lower()
    return text in ("42", "forty-two", "forty two")


def main():
    answer = input("What is the Answer to the Great Question of Life, the Universe, and Everything? ")
    if is_forty_two(answer):
        print("Yes")
    else:
        print("No")


if __name__ == "__main__":
    main()
