import re


def to_24h(hour, minute, period):
    hour = int(hour)
    minute = int(minute) if minute else 0
    if not (1 <= hour <= 12) or not (0 <= minute < 60):
        raise ValueError("Invalid time")
    if period == "AM":
        hour = 0 if hour == 12 else hour
    elif hour != 12:
        hour += 12
    return f"{hour:02d}:{minute:02d}"


def convert(s):
    match = re.fullmatch(
        r"(\d{1,2})(?::(\d{2}))? (AM|PM) to (\d{1,2})(?::(\d{2}))? (AM|PM)",
        s.strip(),
    )
    if not match:
        raise ValueError("Invalid format")
    start = to_24h(match.group(1), match.group(2), match.group(3))
    end = to_24h(match.group(4), match.group(5), match.group(6))
    return f"{start} to {end}"


def main():
    print(convert(input("Hours: ")))


if __name__ == "__main__":
    main()
