from datetime import date

ONES = (
    "zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine",
    "ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen",
    "seventeen", "eighteen", "nineteen",
)
TENS = ("", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety")
SCALES = ("", "thousand", "million", "billion")


def chunk_to_words(n):
    words = []
    if n >= 100:
        words.append(f"{ONES[n // 100]} hundred")
        n %= 100
    if n >= 20:
        word = TENS[n // 10]
        if n % 10:
            word += f"-{ONES[n % 10]}"
        words.append(word)
    elif n > 0:
        words.append(ONES[n])
    return " ".join(words)


def number_to_words(n):
    if n == 0:
        return "zero"
    parts = []
    scale_index = 0
    while n > 0:
        chunk = n % 1000
        if chunk:
            text = chunk_to_words(chunk)
            if SCALES[scale_index]:
                text += f" {SCALES[scale_index]}"
            parts.append(text)
        n //= 1000
        scale_index += 1
    return ", ".join(reversed(parts))


def minutes_to_words(birth_date, today=None):
    born = date.fromisoformat(birth_date.strip())
    today = today or date.today()
    if born > today:
        raise ValueError("Birth date cannot be in the future")
    minutes = (today - born).days * 1440
    words = number_to_words(minutes)
    return f"{words.capitalize()} minutes"


def main():
    print(minutes_to_words(input("Date of Birth: ")))


if __name__ == "__main__":
    main()
