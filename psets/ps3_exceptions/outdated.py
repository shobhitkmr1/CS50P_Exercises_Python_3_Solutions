from datetime import date

MONTHS = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December",
]


def to_iso_date(text):
    text = text.strip()
    if "/" in text:
        month_s, day_s, year_s = text.split("/")
        month, day, year = int(month_s), int(day_s), int(year_s)
    elif "," in text:
        month_day, year_s = text.split(",")
        month_name, day_s = month_day.split()
        month = MONTHS.index(month_name.title()) + 1
        day = int(day_s)
        year = int(year_s)
    else:
        raise ValueError("Invalid date format")

    return date(year, month, day).isoformat()


def main():
    while True:
        try:
            print(to_iso_date(input("Date: ")))
            break
        except ValueError:
            pass


if __name__ == "__main__":
    main()
