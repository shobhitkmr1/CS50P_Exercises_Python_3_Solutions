def create_shirtificate(name, output_file="shirtificate.pdf"):
    text = f"{name.strip()} took CS50"
    safe = text.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")

    # Simple A4 PDF page drawing title, CS50 crimson shirt, and centered name
    stream = "\n".join([
        "0.1 0.1 0.1 rg BT /F1 36 Tf 1 0 0 1 130 740 Tm (CS50 Shirtificate) Tj ET",
        "0.64 0.08 0.16 rg 175 610 m 235 610 l 265 585 l 330 585 l 360 610 l 420 610 l "
        "495 545 l 455 480 l 415 510 l 415 240 l 180 240 l 180 510 l 140 480 l 100 545 l h f",
        f"1 1 1 rg BT /F1 21 Tf 1 0 0 1 160 445 Tm ({safe}) Tj ET",
    ]).encode("latin-1", errors="replace")

    objs = [
        b"1 0 obj\n<< /Type /Catalog /Pages 2 0 R >>\nendobj\n",
        b"2 0 obj\n<< /Type /Pages /Kids [3 0 R] /Count 1 >>\nendobj\n",
        b"3 0 obj\n<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842] /Resources << /Font << /F1 4 0 R >> >> /Contents 5 0 R >>\nendobj\n",
        b"4 0 obj\n<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold >>\nendobj\n",
        f"5 0 obj\n<< /Length {len(stream)} >>\nstream\n".encode() + stream + b"\nendstream\nendobj\n",
    ]
    pdf = bytearray(b"%PDF-1.4\n")
    offsets = [0]
    for obj in objs:
        offsets.append(len(pdf))
        pdf.extend(obj)
    xref = len(pdf)
    pdf.extend(f"xref\n0 {len(offsets)}\n0000000000 65535 f \n".encode())
    for pos in offsets[1:]:
        pdf.extend(f"{pos:010d} 00000 n \n".encode())
    pdf.extend(f"trailer\n<< /Size {len(offsets)} /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF\n".encode())

    with open(output_file, "wb") as file:
        file.write(pdf)


def main():
    name = input("Name: ")
    create_shirtificate(name)


if __name__ == "__main__":
    main()
