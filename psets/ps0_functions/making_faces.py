def convert(faces):
    faces = faces.replace(":)", "🙂")
    faces = faces.replace(":(", "☹️")
    faces = faces.replace("^_^", "😊")
    return faces


def main():
    text = input("Text: ")
    print(convert(text))


if __name__ == "__main__":
    main()
