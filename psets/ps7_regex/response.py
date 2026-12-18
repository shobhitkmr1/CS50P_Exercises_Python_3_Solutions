import re

EMAIL_PATTERN = re.compile(r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$")


def is_valid_email(email):
    text = email.strip()
    if ".." in text:
        return False
    return bool(EMAIL_PATTERN.match(text))


def main():
    if is_valid_email(input("What's your email address? ")):
        print("Valid")
    else:
        print("Invalid")


if __name__ == "__main__":
    main()
