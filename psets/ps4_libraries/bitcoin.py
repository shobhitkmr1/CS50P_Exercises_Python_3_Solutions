"""CS50P Problem Set 4 — Bitcoin Price Index."""

from __future__ import annotations

import argparse
import json
from typing import Any, Callable, Sequence
import urllib.error
import urllib.request

__all__ = ["DEFAULT_API_URL", "extract_usd_rate", "fetch_usd_rate", "calculate_cost", "main"]

DEFAULT_API_URL = "https://rest.coincap.io/v3/assets/bitcoin"


def extract_usd_rate(payload: dict[str, Any]) -> float:
    """Extract positive USD Bitcoin price from CoinCap or legacy CoinDesk payloads."""
    if isinstance(payload.get("data"), dict) and "priceUsd" in payload["data"]:
        rate = float(payload["data"]["priceUsd"])
    elif isinstance(payload.get("bpi"), dict) and isinstance(payload["bpi"].get("USD"), dict):
        rate = float(payload["bpi"]["USD"]["rate_float"])
    else:
        raise ValueError("Unsupported Bitcoin price payload schema.")
    if rate <= 0:
        raise ValueError("Bitcoin USD rate must be positive.")
    return rate


def fetch_usd_rate(url: str = DEFAULT_API_URL, *, timeout: float = 5.0) -> float:
    """Fetch live BTC/USD spot price over HTTP using stdlib urllib."""
    req = urllib.request.Request(url, headers={"User-Agent": "CS50-Exercises/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    return extract_usd_rate(data)


def calculate_cost(bitcoins: float, usd_rate: float) -> str:
    """Format total USD cost of bitcoins cleanly to 4 decimal places with grouping commas."""
    if isinstance(bitcoins, bool) or bitcoins < 0:
        raise ValueError("Bitcoin amount cannot be negative.")
    if isinstance(usd_rate, bool) or usd_rate <= 0:
        raise ValueError("USD rate must be positive.")
    return f"${bitcoins * usd_rate:,.4f}"


def main(
    argv: Sequence[str] | None = None,
    *,
    rate_provider: Callable[[], float] | None = None,
) -> int:
    """CLI entry point supporting positional BTC quantity and optional offline --rate."""
    parser = argparse.ArgumentParser(description="Calculate USD cost for N Bitcoin.")
    parser.add_argument("amount", nargs="?", help="Quantity of Bitcoin (float)")
    parser.add_argument("--rate", type=float, help="Optional fixed USD/BTC rate for offline mode")
    args = parser.parse_args(list(argv) if argv is not None else None)

    if args.amount is None:
        print("Missing command-line argument")
        return 1

    try:
        bitcoins = float(args.amount)
        if bitcoins < 0:
            raise ValueError("Bitcoin amount cannot be negative.")
    except ValueError:
        print("Command-line argument is not a valid non-negative number")
        return 1

    try:
        rate = args.rate if args.rate is not None else (rate_provider() if rate_provider else fetch_usd_rate())
        print(calculate_cost(bitcoins, rate))
    except (urllib.error.URLError, TimeoutError, ValueError, json.JSONDecodeError) as exc:
        print(f"Error retrieving Bitcoin price: {exc}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
