import sys
import requests

API_URL = "https://rest.coincap.io/v3/assets/bitcoin"


def get_bitcoin_price():
    response = requests.get(API_URL, timeout=5)
    response.raise_for_status()
    data = response.json()
    return float(data["data"]["priceUsd"])


def calculate_cost(bitcoins, usd_rate):
    return bitcoins * usd_rate


def main():
    if len(sys.argv) != 2:
        sys.exit("Missing command-line argument")

    try:
        bitcoins = float(sys.argv[1])
    except ValueError:
        sys.exit("Command-line argument is not a number")

    try:
        rate = get_bitcoin_price()
    except (requests.RequestException, KeyError, ValueError) as err:
        sys.exit(f"Could not fetch Bitcoin price: {err}")

    total = calculate_cost(bitcoins, rate)
    print(f"${total:,.4f}")


if __name__ == "__main__":
    main()
