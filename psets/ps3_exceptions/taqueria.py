MENU = {
    "Baja Taco": 4.25,
    "Burrito": 7.50,
    "Bowl": 8.50,
    "Nachos": 11.00,
    "Quesadilla": 8.50,
    "Super Burrito": 8.50,
    "Super Quesadilla": 9.50,
    "Taco": 3.00,
    "Tortilla Salad": 8.00,
}


def lookup_price(item):
    for name, price in MENU.items():
        if name.lower() == item.strip().lower():
            return price
    return None


def main():
    total = 0.0
    while True:
        try:
            item = input("Item: ")
        except EOFError:
            print()
            break
        price = lookup_price(item)
        if price is not None:
            total += price
            print(f"Total: ${total:.2f}")


if __name__ == "__main__":
    main()
