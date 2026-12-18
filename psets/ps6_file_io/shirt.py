"""CS50P Problem Set 6 — CS50 P-Shirt image overlay."""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Sequence

__all__ = ["VALID_EXTENSIONS", "DEFAULT_SHIRT_PATH", "validate_image_paths", "overlay_shirt", "main"]

VALID_EXTENSIONS: frozenset[str] = frozenset({".jpg", ".jpeg", ".png"})
DEFAULT_SHIRT_PATH: Path = Path(__file__).resolve().parent / "shirt.png"


def validate_image_paths(input_path: str | Path, output_path: str | Path) -> tuple[Path, Path]:
    """Validate matching supported image extensions (.jpg, .jpeg, .png) and file existence."""
    src = Path(input_path)
    dst = Path(output_path)
    src_ext = src.suffix.lower()
    dst_ext = dst.suffix.lower()
    if src_ext not in VALID_EXTENSIONS:
        raise ValueError("Invalid input extension (expected .jpg, .jpeg, or .png).")
    if dst_ext not in VALID_EXTENSIONS:
        raise ValueError("Invalid output extension (expected .jpg, .jpeg, or .png).")
    if src_ext != dst_ext:
        raise ValueError("Input and output have different extensions.")
    if not src.is_file():
        raise FileNotFoundError(f"Input does not exist: {src}")
    return src, dst


def overlay_shirt(
    input_path: str | Path,
    output_path: str | Path,
    shirt_path: str | Path = DEFAULT_SHIRT_PATH,
) -> Path:
    """Fit input portrait to the CS50 shirt overlay and save composited image."""
    try:
        from PIL import Image, ImageOps
    except ImportError as exc:
        raise RuntimeError("Pillow package is required for shirt.py (pip install pillow).") from exc

    src, dst = validate_image_paths(input_path, output_path)
    shirt_file = Path(shirt_path)
    if not shirt_file.is_file():
        raise FileNotFoundError(f"Shirt overlay asset missing: {shirt_file}")

    with Image.open(shirt_file) as shirt, Image.open(src) as photo:
        fitted = ImageOps.fit(photo.convert("RGBA"), shirt.size)
        shirt_rgba = shirt.convert("RGBA")
        fitted.paste(shirt_rgba, (0, 0), shirt_rgba)
        dst.parent.mkdir(parents=True, exist_ok=True)
        if dst.suffix.lower() in {".jpg", ".jpeg"}:
            fitted.convert("RGB").save(dst)
        else:
            fitted.save(dst)
    return dst


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point compositing CS50 shirt overlay onto input photo."""
    parser = argparse.ArgumentParser(description="Overlay transparent CS50 shirt onto portrait image.")
    parser.add_argument("input_image", nargs="?", help="Input photo path (.jpg/.jpeg/.png)")
    parser.add_argument("output_image", nargs="?", help="Output photo path matching input extension")
    parser.add_argument("--shirt", default=str(DEFAULT_SHIRT_PATH), help="Optional custom shirt PNG overlay")
    parser.add_argument("extra", nargs="*", help=argparse.SUPPRESS)
    args = parser.parse_args(list(argv) if argv is not None else None)

    if args.input_image is None or args.output_image is None or args.extra:
        print("Too few command-line arguments" if args.output_image is None else "Too many command-line arguments")
        return 1

    try:
        overlay_shirt(args.input_image, args.output_image, args.shirt)
    except (ValueError, FileNotFoundError, RuntimeError, OSError) as exc:
        print(exc)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
