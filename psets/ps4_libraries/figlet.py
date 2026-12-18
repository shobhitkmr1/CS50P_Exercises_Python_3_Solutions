"""CS50P Problem Set 4 — Frank, Ian and Glen's Letters (ASCII FIGlet renderer)."""

from __future__ import annotations

import argparse
import random
import sys
from typing import Sequence

__all__ = ["FONTS", "render", "main"]

_GLYPHS_5X5: dict[str, tuple[str, ...]] = {
    "A": (" ### ", "#   #", "#####", "#   #", "#   #"),
    "B": ("#### ", "#   #", "#### ", "#   #", "#### "),
    "C": (" ####", "#    ", "#    ", "#    ", " ####"),
    "D": ("#### ", "#   #", "#   #", "#   #", "#### "),
    "E": ("#####", "#    ", "#### ", "#    ", "#####"),
    "F": ("#####", "#    ", "#### ", "#    ", "#    "),
    "G": (" ####", "#    ", "#  ##", "#   #", " ####"),
    "H": ("#   #", "#   #", "#####", "#   #", "#   #"),
    "I": ("#####", "  #  ", "  #  ", "  #  ", "#####"),
    "J": ("#####", "   # ", "   # ", "#  # ", " ##  "),
    "K": ("#   #", "#  # ", "###  ", "#  # ", "#   #"),
    "L": ("#    ", "#    ", "#    ", "#    ", "#####"),
    "M": ("#   #", "## ##", "# # #", "#   #", "#   #"),
    "N": ("#   #", "##  #", "# # #", "#  ##", "#   #"),
    "O": (" ### ", "#   #", "#   #", "#   #", " ### "),
    "P": ("#### ", "#   #", "#### ", "#    ", "#    "),
    "Q": (" ### ", "#   #", "# # #", "#  # ", " ## #"),
    "R": ("#### ", "#   #", "#### ", "#  # ", "#   #"),
    "S": (" ####", "#    ", " ### ", "    #", "#### "),
    "T": ("#####", "  #  ", "  #  ", "  #  ", "  #  "),
    "U": ("#   #", "#   #", "#   #", "#   #", " ### "),
    "V": ("#   #", "#   #", "#   #", " # # ", "  #  "),
    "W": ("#   #", "#   #", "# # #", "## ##", "#   #"),
    "X": ("#   #", " # # ", "  #  ", " # # ", "#   #"),
    "Y": ("#   #", " # # ", "  #  ", "  #  ", "  #  "),
    "Z": ("#####", "   # ", "  #  ", " #   ", "#####"),
    "0": (" ### ", "#  ##", "# # #", "##  #", " ### "),
    "1": ("  #  ", " ##  ", "  #  ", "  #  ", "#####"),
    "2": ("#### ", "    #", " ### ", "#    ", "#####"),
    "3": ("#### ", "    #", " ### ", "    #", "#### "),
    "4": ("#   #", "#   #", "#####", "    #", "    #"),
    "5": ("#####", "#    ", "#### ", "    #", "#### "),
    "6": (" ####", "#    ", "#### ", "#   #", " ### "),
    "7": ("#####", "    #", "   # ", "  #  ", "  #  "),
    "8": (" ### ", "#   #", " ### ", "#   #", " ### "),
    "9": (" ### ", "#   #", " ####", "    #", " ### "),
    " ": ("   ", "   ", "   ", "   ", "   "),
    "!": (" # ", " # ", " # ", "   ", " # "),
    "?": (" ### ", "#   #", "  ## ", "     ", "  #  "),
    ".": ("   ", "   ", "   ", "   ", " # "),
    ",": ("   ", "   ", "   ", " # ", "#  "),
    "-": ("     ", "     ", "#####", "     ", "     "),
    "_": ("     ", "     ", "     ", "     ", "#####"),
    ":": ("   ", " # ", "   ", " # ", "   "),
}

FONTS: tuple[str, ...] = ("block", "slant", "dotmatrix")


def _transform_row(row: str, row_idx: int, font: str) -> str:
    if font == "block":
        return row
    if font == "dotmatrix":
        return row.replace("#", "@")
    if font == "slant":
        indent = " " * (4 - row_idx)
        return indent + row.replace("#", "/")
    raise ValueError(f"Unsupported font: {font!r}")


def render(text: str, font: str | None = None, *, rng: random.Random | None = None) -> str:
    """Render ASCII art banner lines using a built-in font ('block', 'slant', 'dotmatrix')."""
    if not isinstance(text, str):
        raise TypeError("Text must be a string.")
    chosen_font = font if font is not None else (rng or random).choice(FONTS)
    if chosen_font not in FONTS:
        raise ValueError(f"Unknown font {chosen_font!r}. Choose from {FONTS}.")
    rows = [""] * 5
    for ch in text.upper():
        glyph = _GLYPHS_5X5.get(ch, _GLYPHS_5X5["?"])
        for i in range(5):
            piece = _transform_row(glyph[i], i, chosen_font)
            rows[i] = piece if not rows[i] else f"{rows[i]} {piece}"
    return "\n".join(rows)


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point supporting -f/--font banner selection."""
    parser = argparse.ArgumentParser(description="Render text in ASCII FIGlet block fonts.")
    parser.add_argument("-f", "--font", choices=FONTS, help="Font style")
    parser.add_argument("text", nargs="*", help="Text to render")
    try:
        args = parser.parse_args(list(argv) if argv is not None else None)
    except SystemExit as exc:
        print("Invalid usage")
        return exc.code if isinstance(exc.code, int) and exc.code != 0 else 1

    try:
        raw = " ".join(args.text) if args.text else input("Input: " if sys.stdin.isatty() else "")
        banner = render(raw, font=args.font)
    except EOFError:
        return 1
    except (TypeError, ValueError) as exc:
        print(f"Invalid usage: {exc}")
        return 1

    print(f"Output:\n{banner}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
