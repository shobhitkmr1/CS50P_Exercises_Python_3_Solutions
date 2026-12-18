import os
import sys
from PIL import Image, ImageOps

SHIRT_PATH = os.path.join(os.path.dirname(__file__), "shirt.png")
EXTENSIONS = (".jpg", ".jpeg", ".png")


def overlay_shirt(input_path, output_path, shirt_path=SHIRT_PATH):
    with Image.open(shirt_path) as shirt, Image.open(input_path) as photo:
        fitted = ImageOps.fit(photo.convert("RGBA"), shirt.size)
        fitted.paste(shirt, shirt)
        if output_path.lower().endswith((".jpg", ".jpeg")):
            fitted = fitted.convert("RGB")
        fitted.save(output_path)


def main():
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    if len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")

    src, dst = sys.argv[1], sys.argv[2]
    ext1 = os.path.splitext(src)[1].lower()
    ext2 = os.path.splitext(dst)[1].lower()

    if ext1 not in EXTENSIONS or ext2 not in EXTENSIONS:
        sys.exit("Invalid output")
    if ext1 != ext2:
        sys.exit("Input and output have different extensions")

    try:
        overlay_shirt(src, dst)
    except FileNotFoundError:
        sys.exit("Input does not exist")


if __name__ == "__main__":
    main()
