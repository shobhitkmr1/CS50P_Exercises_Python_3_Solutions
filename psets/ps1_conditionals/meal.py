def convert(time):
    parts = time.strip().lower().split()
    hh, mm = parts[0].split(":")
    hours = int(hh)
    minutes = int(mm)
    if len(parts) == 2:
        period = parts[1].replace(".", "")
        if period == "am" and hours == 12:
            hours = 0
        elif period == "pm" and hours != 12:
            hours += 12
    return hours + minutes / 60


def main():
    hours = convert(input("What time is it? "))
    if 7 <= hours <= 8:
        print("breakfast time")
    elif 12 <= hours <= 13:
        print("lunch time")
    elif 18 <= hours <= 19:
        print("dinner time")


if __name__ == "__main__":
    main()
