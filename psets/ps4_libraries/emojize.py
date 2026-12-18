"""CS50P Problem Set 4 — Emojize text alias expander."""

from __future__ import annotations

import argparse
import re
import sys
from typing import Sequence

__all__ = ["EMOJI_ALIASES", "emojize", "main"]

EMOJI_ALIASES: dict[str, str] = {
    ":1st_place_medal:": "\U0001F947",
    ":2nd_place_medal:": "\U0001F948",
    ":3rd_place_medal:": "\U0001F949",
    ":candy:": "\U0001F36C",
    ":check_mark:": "\u2714\uFE0F",
    ":clap:": "\U0001F44F",
    ":coffee:": "\u2615",
    ":cookie:": "\U0001F36A",
    ":earth_africa:": "\U0001F30D",
    ":earth_americas:": "\U0001F30E",
    ":earth_asia:": "\U0001F30F",
    ":fire:": "\U0001F525",
    ":grinning:": "\U0001F600",
    ":heart:": "\u2764\uFE0F",
    ":ice_cream:": "\U0001F368",
    ":money_bag:": "\U0001F4B0",
    ":moneybag:": "\U0001F4B0",
    ":red_heart:": "\u2764\uFE0F",
    ":robot:": "\U0001F916",
    ":rocket:": "\U0001F680",
    ":smile:": "\U0001F604",
    ":snake:": "\U0001F40D",
    ":star:": "\u2B50",
    ":thumbs_up:": "\U0001F44D",
    ":thumbsup:": "\U0001F44D",
    ":wave:": "\U0001F44B",
}

_CODE_RE = re.compile(r":[A-Za-z0-9_+-]+:")


def emojize(text: str) -> str:
    """Replace supported ':alias:' emoji shortcodes with Unicode emojis."""
    if not isinstance(text, str):
        raise TypeError("Input must be a string.")
    result = _CODE_RE.sub(lambda m: EMOJI_ALIASES.get(m.group(0), m.group(0)), text)
    try:
        import emoji as _emoji_pkg  # type: ignore[import-not-found]
    except ImportError:
        return result
    return _emoji_pkg.emojize(result, language="alias")


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point replacing emoji aliases in input text."""
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description="Expand ':emoji:' shortcodes to Unicode emojis.")
    parser.add_argument("text", nargs="*", help="Input string containing :alias: codes")
    args = parser.parse_args(list(argv) if argv is not None else None)

    try:
        raw = " ".join(args.text) if args.text else input("Input: " if sys.stdin.isatty() else "")
    except EOFError:
        return 1

    print(f"Output: {emojize(raw)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
