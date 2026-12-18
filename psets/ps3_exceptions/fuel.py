def convert(fraction):
    x, y = fraction.strip().split("/")
    num = int(x)
    den = int(y)
    if den == 0:
        raise ZeroDivisionError
    if num < 0 or den < 0 or num > den:
        raise ValueError
    return round((num / den) * 100)


def gauge(percentage):
    if percentage <= 1:
        return "E"
    if percentage >= 99:
        return "F"
    return f"{percentage}%"


def main():
    while True:
        try:
            pct = convert(input("Fraction: "))
            print(gauge(pct))
            break
        except (ValueError, ZeroDivisionError):
            pass


if __name__ == "__main__":
    main()
