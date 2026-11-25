#!/usr/bin/env python3
"""Generate Gumroad cover + thumbnail for the free K-factor cheat sheet."""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets/listing-art"
BOLD = "C:/Windows/Fonts/seguisb.ttf"
REG = "C:/Windows/Fonts/segoeui.ttf"
BG, TXT, MUTED, ACCENT = (11, 17, 27), (235, 241, 249), (150, 168, 190), (233, 162, 59)


def font(p: str, s: int):
    return ImageFont.truetype(p, s)


def base(w: int, h: int) -> Image.Image:
    im = Image.new("RGB", (w, h), BG)
    d = ImageDraw.Draw(im)
    for x in range(0, w, 40):
        d.line([(x, 0), (x, h)], fill=(18, 27, 41), width=1)
    for y in range(0, h, 40):
        d.line([(0, y), (w, y)], fill=(18, 27, 41), width=1)
    return im


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)

    im = base(1280, 720)
    d = ImageDraw.Draw(im)
    d.rectangle((70, 150, 76, 470), fill=ACCENT)
    d.text((98, 155), "FREE REFERENCE  /  SHEET METAL", font=font(REG, 22), fill=ACCENT)
    for i, line in enumerate(("K-FACTOR", "& BEND", "ALLOWANCE")):
        d.text((94, 200 + i * 70), line, font=font(BOLD, 62), fill=TXT)
    d.line((98, 425, 560, 425), fill=(58, 76, 99), width=2)
    d.text((98, 448), "One printable page. Formulas, material table, coupon test.",
           font=font(REG, 23), fill=MUTED)
    d.text((98, 650), "BA = θ(R + Kt)   ·   BD = 2·OSSB − BA",
           font=font(REG, 18), fill=ACCENT)
    cover = OUT / "cheatsheet-cover-1280x720.png"
    im.save(cover, optimize=True)

    im = base(600, 600)
    d = ImageDraw.Draw(im)
    d.rectangle((44, 50, 50, 110), fill=ACCENT)
    d.text((68, 46), "CHEAT SHEET", font=font(BOLD, 32), fill=TXT)
    d.text((44, 135), "K-factor &", font=font(BOLD, 36), fill=TXT)
    d.text((44, 180), "bend allowance", font=font(BOLD, 36), fill=TXT)
    d.line((44, 250, 556, 250), fill=(58, 76, 99), width=2)
    for i, line in enumerate(("Formulas in one place", "Starting K by material", "10-minute coupon test")):
        d.text((44, 285 + i * 42), "•  " + line, font=font(REG, 21), fill=MUTED)
    d.text((44, 480), "Printable PDF  /  Free", font=font(BOLD, 20), fill=ACCENT)
    d.text((44, 552), "gumroad.com/kylian47", font=font(REG, 15), fill=(105, 124, 148))
    thumb = OUT / "cheatsheet-thumbnail-600x600.png"
    im.save(thumb, optimize=True)

    for p in (cover, thumb):
        print(f"{p} {p.stat().st_size} bytes")


if __name__ == "__main__":
    main()
