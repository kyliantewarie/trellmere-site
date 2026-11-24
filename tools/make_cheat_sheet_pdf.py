#!/usr/bin/env python3
"""Build the printable K-factor cheat sheet PDF (stdlib only, no dependencies).

Output: lead-magnets/k-factor-cheat-sheet.pdf
Attach this file to your email autoresponder so signups get it automatically.
"""
from __future__ import annotations

import io
import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "lead-magnets" / "k-factor-cheat-sheet.pdf"

PAGE_W, PAGE_H = 595, 842  # A4 points
MARGIN = 52
LINE = 14


class Pdf:
    def __init__(self) -> None:
        self.pages: list[list[str]] = []
        self._new_page()

    def _new_page(self) -> None:
        self.pages.append([])
        self.y = PAGE_H - MARGIN

    @staticmethod
    def _esc(text: str) -> str:
        return (text.replace("\\", r"\\").replace("(", r"\(").replace(")", r"\)"))

    def text(self, x: float, y: float, size: float, bold: bool, value: str,
             gray: float = 0.0) -> None:
        font = "F2" if bold else "F1"
        safe = self._esc(value.encode("latin-1", "replace").decode("latin-1"))
        self.pages[-1].append(
            f"BT /{font} {size} Tf {gray:.2f} g {x:.1f} {y:.1f} Td ({safe}) Tj ET"
        )

    def rule(self, x: float, y: float, w: float) -> None:
        self.pages[-1].append(f"0.78 g {x:.1f} {y:.1f} {w:.1f} 0.7 re f")

    def band(self, x: float, y: float, w: float, h: float, gray: float) -> None:
        self.pages[-1].append(f"{gray:.2f} g {x:.1f} {y:.1f} {w:.1f} {h:.1f} re f")

    def space(self, points: float) -> None:
        self.y -= points

    def para(self, text: str, size: float = 9.5, width: int = 92,
             gray: float = 0.25) -> None:
        for line in textwrap.wrap(text, width) or [""]:
            self.text(MARGIN, self.y, size, False, line, gray)
            self.space(LINE)

    def finish(self) -> bytes:
        objects: list[bytes] = []

        def obj(body: bytes) -> int:
            objects.append(body)
            return len(objects)

        f1 = obj(b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica "
                 b"/Encoding /WinAnsiEncoding >>")
        f2 = obj(b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold "
                 b"/Encoding /WinAnsiEncoding >>")

        page_ids: list[int] = []
        content_ids: list[int] = []
        for lines in self.pages:
            stream = "\n".join(lines).encode("latin-1", "replace")
            content_ids.append(obj(
                b"<< /Length " + str(len(stream)).encode() + b" >>\nstream\n"
                + stream + b"\nendstream"
            ))
            page_ids.append(obj(b"<< >>"))

        pages_id = len(objects) + 1
        for i, pid in enumerate(page_ids):
            objects[pid - 1] = (
                f"<< /Type /Page /Parent {pages_id} 0 R "
                f"/MediaBox [0 0 {PAGE_W} {PAGE_H}] "
                f"/Resources << /Font << /F1 {f1} 0 R /F2 {f2} 0 R >> >> "
                f"/Contents {content_ids[i]} 0 R >>"
            ).encode()

        kids = " ".join(f"{pid} 0 R" for pid in page_ids)
        obj(f"<< /Type /Pages /Kids [{kids}] /Count {len(page_ids)} >>".encode())
        catalog = obj(f"<< /Type /Catalog /Pages {pages_id} 0 R >>".encode())

        out = io.BytesIO()
        out.write(b"%PDF-1.4\n")
        offsets = [0]
        for i, body in enumerate(objects, 1):
            offsets.append(out.tell())
            out.write(f"{i} 0 obj\n".encode())
            out.write(body)
            out.write(b"\nendobj\n")
        xref = out.tell()
        out.write(f"xref\n0 {len(objects) + 1}\n".encode())
        out.write(b"0000000000 65535 f \n")
        for offset in offsets[1:]:
            out.write(f"{offset:010d} 00000 n \n".encode())
        out.write(
            f"trailer\n<< /Size {len(objects) + 1} /Root {catalog} 0 R >>\n"
            f"startxref\n{xref}\n%%EOF\n".encode()
        )
        return out.getvalue()


def main() -> None:
    pdf = Pdf()
    w = PAGE_W - MARGIN * 2

    pdf.text(MARGIN, pdf.y, 20, True, "K-factor & bend allowance")
    pdf.space(26)
    pdf.text(MARGIN, pdf.y, 10, False, "Free cheat sheet - Toolform Digital Products", 0.4)
    pdf.space(8)
    pdf.rule(MARGIN, pdf.y, w)
    pdf.space(24)

    pdf.text(MARGIN, pdf.y, 12, True, "The formulas")
    pdf.space(20)
    for line in [
        "theta in radians . t thickness . R inside radius . K K-factor",
        "BA  = theta * (R + K*t)               bend allowance",
        "OSSB = (R + t) * tan(theta / 2)       outside setback",
        "BD  = 2*OSSB - BA                     bend deduction",
    ]:
        pdf.band(MARGIN - 4, pdf.y - 4, w + 8, 16, 0.94)
        pdf.text(MARGIN, pdf.y, 9.5, False, line, 0.1)
        pdf.space(19)

    pdf.space(10)
    pdf.para("Flat length from outside dimensions: FL = L1 + L2 - BD.  Flat length by "
             "segments: sum the straight lengths plus each BA.")

    pdf.space(14)
    pdf.text(MARGIN, pdf.y, 12, True, "Starting K-factors (air bending)")
    pdf.space(20)
    for label, value, note in [
        ("Mild steel", "0.40 - 0.44", "start at 0.42"),
        ("Stainless steel", "0.44 - 0.47", "larger springback"),
        ("Aluminium", "0.33 - 0.40", "softer, more stretch"),
    ]:
        pdf.text(MARGIN, pdf.y, 9.5, True, label)
        pdf.text(MARGIN + 150, pdf.y, 9.5, False, value)
        pdf.text(MARGIN + 260, pdf.y, 9.5, False, note, 0.4)
        pdf.rule(MARGIN, pdf.y - 5, w)
        pdf.space(20)

    pdf.space(6)
    pdf.para("R > 2t -> K trends to 0.5. R < t -> K trends lower. These are estimates, "
             "not shop calibration.")

    pdf.space(18)
    pdf.text(MARGIN, pdf.y, 12, True, "The 10-minute coupon test")
    pdf.space(20)
    steps = [
        "Cut a 20 x 100 mm strip from the same sheet.",
        "Bend 90 degrees on the same brake and tooling as the part.",
        "Measure outside legs L1 and L2 to 0.1 mm.",
        "Compute BD = 100 - (L1 + L2).",
        "Recover BA = 2*OSSB - BD.",
        "Solve K = (BA/theta - R) / t. Write it down with material and tooling.",
    ]
    for i, step in enumerate(steps, 1):
        for j, line in enumerate(textwrap.wrap(step, 84)):
            pdf.text(MARGIN + (18 if j else 0), pdf.y, 9.5, False,
                     f"{i}." if j == 0 else "", 0.1)
            pdf.text(MARGIN + 18, pdf.y, 9.5, False, line if j else line, 0.2)
            pdf.space(LINE)
        pdf.space(3)

    pdf.space(16)
    pdf.band(MARGIN - 4, pdf.y - 6, w + 8, 34, 0.93)
    pdf.text(MARGIN, pdf.y, 9.5, True, "Want the math done for you?")
    pdf.space(15)
    pdf.para("SheetFab computes bend allowance, deduction and layered DXF flat "
             "patterns inside Blender, then cross-checks every flat length two ways.",
             size=9)

    pdf.text(MARGIN, 36, 8, False,
             "Toolform Digital Products - gumroad.com/kylian47 - not shop-specific calibration.",
             0.45)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_bytes(pdf.finish())
    print(f"Wrote {OUT} ({OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
