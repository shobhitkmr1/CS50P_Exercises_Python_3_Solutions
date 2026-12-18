def calculate_due(coins):
    amount_due = 50
    for coin in coins:
        if coin in (25, 10, 5):
            amount_due -= coin
        if amount_due <= 0:
            break
    return amount_due


def main():
    amount_due = 50
    while amount_due > 0:
        print(f"Amount Due: {amount_due}")
        coin = int(input("Insert Coin: "))
        if coin in (25, 10, 5):
            amount_due -= coin
    print(f"Change Owed: {abs(amount_due)}")


if __name__ == "__main__":
    main()
