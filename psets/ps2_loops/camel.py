def camel_to_snake(name):
    result = ""
    for i, ch in enumerate(name.strip()):
        if ch.isupper() and i > 0:
            result += "_" + ch.lower()
        else:
            result += ch.lower()
    return result


def main():
    camel = input("camelCase: ")
    print("snake_case:", camel_to_snake(camel))


if __name__ == "__main__":
    main()
