import re


def parse(html):
    match = re.search(
        r'<iframe[^>]*src="https?://(?:www\.)?youtube\.com/embed/([a-zA-Z0-9_-]+)"',
        html,
    )
    if match:
        return f"https://youtu.be/{match.group(1)}"
    return None


def main():
    print(parse(input("HTML: ")))


if __name__ == "__main__":
    main()
