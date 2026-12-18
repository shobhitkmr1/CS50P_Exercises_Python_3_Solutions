"""CS50P Problem Set 8 — CS50 Shirtificate PDF generator (pure Python PDF 1.4)."""

from __future__ import annotations

import argparse
from pathlib import Path
import sys
from typing import Sequence

__all__ = ["Shirtificate", "main"]


def _escape_pdf_text(text: str) -> str:
    ascii_safe = text.encode("latin-1", errors="replace").decode("latin-1")
    return ascii_safe.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")


def _build_pdf(content_stream: bytes) -> bytes:
    objects: list[bytes] = [
        b"1 0 obj\n<< /Type /Catalog /Pages 2 0 R >>\nendobj\n",
        b"2 0 obj\n<< /Type /Pages /Kids [3 0 R] /Count 1 >>\nendobj\n",
        (
            b"3 0 obj\n<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842] "
            b"/Resources << /Font << /F1 4 0 R >> >> /Contents 5 0 R >>\nendobj\n"
        ),
        b"4 0 obj\n<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold >>\nendobj\n",
        (
            f"5 0 obj\n<< /Length {len(content_stream)} >>\nstream\n".encode("ascii")
            + content_stream
            + b"\nendstream\nendobj\n"
        ),
    ]

    buf = bytearray(b"%PDF-1.4\n")
    offsets: list[int] = [0]
    for obj in objects:
        offsets.append(len(buf))
        buf.extend(obj)

    xref_pos = len(buf)
    buf.extend(f"xref\n0 {len(offsets)}\n".encode("ascii"))
    buf.extend(b"0000000000 65535 f \n")
    for offset in offsets[1:]:
        buf.extend(f"{offset:010d} 00000 n \n".encode("ascii"))
    buf.extend(
        f"trailer\n<< /Size {len(offsets)} /Root 1 0 R >>\nstartxref\n{xref_pos}\n%%EOF\n".encode("ascii")
    )
    return bytes(buf)


class Shirtificate:
    """Object-oriented generator creating an A4 portrait CS50 Shirtificate PDF."""

    PAGE_WIDTH = 595.0
    PAGE_HEIGHT = 842.0

    def __init__(self, recipient_name: str) -> None:
        if not isinstance(recipient_name, str) or not recipient_name.strip():
            raise ValueError("Recipient name cannot be blank.")
        self.recipient_name = " ".join(recipient_name.strip().split())

    def render_pdf_bytes(self) -> bytes:
        """Render a single-page A4 PDF containing vector shirt artwork and centered name."""
        banner_text = f"{self.recipient_name} took CS50"
        title_x = (self.PAGE_WIDTH - len("CS50 Shirtificate") * 20.0) / 2.0
        chest_x = max(90.0, (self.PAGE_WIDTH - len(banner_text) * 11.5) / 2.0)

        stream = "\n".join([
            "0.12 0.12 0.12 rg",
            "BT",
            "/F1 36 Tf",
            f"1 0 0 1 {title_x:.1f} 740.0 Tm",
            f"({_escape_pdf_text('CS50 Shirtificate')}) Tj",
            "ET",
            # Vector crimson t-shirt silhouette centered horizontally
            "0.64 0.08 0.16 rg",
            "175 610 m 235 610 l 265 585 l 330 585 l 360 610 l 420 610 l "
            "495 545 l 455 480 l 415 510 l 415 240 l 180 240 l 180 510 l "
            "140 480 l 100 545 l h f",
            # White chest label
            "1.0 1.0 1.0 rg",
            "BT",
            "/F1 21 Tf",
            f"1 0 0 1 {chest_x:.1f} 445.0 Tm",
            f"({_escape_pdf_text(banner_text)}) Tj",
            "ET",
        ]).encode("latin-1", errors="replace")
        return _build_pdf(stream)

    def save(self, output_path: str | Path = "shirtificate.pdf") -> Path:
        """Write rendered PDF bytes to output_path and return resolved Path."""
        dst = Path(output_path)
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_bytes(self.render_pdf_bytes())
        return dst


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point generating shirtificate.pdf from student name."""
    parser = argparse.ArgumentParser(description="Generate a CS50 Shirtificate PDF certificate.")
    parser.add_argument("name", nargs="*", help="Recipient name")
    parser.add_argument("-o", "--output", default="shirtificate.pdf", help="Output PDF path")
    args = parser.parse_args(list(argv) if argv is not None else None)

    try:
        raw = " ".join(args.name) if args.name else input("Name: " if sys.stdin.isatty() else "")
        cert = Shirtificate(raw)
        saved = cert.save(args.output)
    except (EOFError, ValueError, OSError) as exc:
        print(f"Error: {exc}")
        return 1

    print(f"Saved {saved}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
