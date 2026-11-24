#!/usr/bin/env python3
"""Generate Gumroad cover + thumbnail art for SheetFab and SplitForge.

Uses Pillow only. Output: assets/listing-art/<product>-cover-1280x720.png
                          assets/listing-art/<product>-thumbnail-600x600.png
"""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "listing-art"
WORKSPACE = ROOT.parent

BOLD = "C:/Windows/Fonts/seguisb.ttf"
REG = "C:/Windows/Fonts/segoeui.ttf"
BG = (11, 17, 27)
PANEL = (17, 26, 40)
ACCENT = (233, 162, 59)
ACCENT2 = (89, 198, 192)
TEXT = (235, 241, 249)
MUTED = (150, 168, 190)


def font(path: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(path, size)


def background(w: int, h: int) -> Image.Image:
    im = Image.new("RGB", (w, h), BG)
    d = ImageDraw.Draw(im)
    # subtle grid
    for x in range(0, w, 40):
        d.line([(x, 0), (x, h)], fill=(18, 27, 41), width=1)
    for y in range(0, h, 40):
        d.line([(0, y), (w, y)], fill=(18, 27, 41), width=1)
    return im


def fit_screenshot(src: Path, box: tuple[int, int, int, int]) -> Image.Image:
    im = Image.open(src).convert("RGB")
    x0, y0, x1, y1 = box
    bw, bh = x1 - x0, y1 - y0
    ratio = min(bw / im.width, bh / im.height)
    return im.resize((int(im.width * ratio), int(im.height * ratio)), Image.Resampling.LANCZOS)


def paste_panel(base: Image.Image, shot: Image.Image,
                box: tuple[int, int, int, int]) -> None:
    x0, y0, x1, y1 = box
    d = ImageDraw.Draw(base)
    d.rounded_rectangle((x0 - 8, y0 - 8, x1 + 8, y1 + 8), radius=12,
                        fill=PANEL, outline=(48, 64, 86), width=2)
    px = x0 + (x1 - x0 - shot.width) // 2
    py = y0 + (y1 - y0 - shot.height) // 2
    base.paste(shot, (px, py))


def cover(product: str, eyebrow: str, title: list[str], subtitle: str,
          features: str, shot: Path, accent: tuple[int, int, int]) -> Path:
    im = background(1280, 720)
    d = ImageDraw.Draw(im)
    d.rectangle((70, 175, 76, 360), fill=accent)

    d.text((98, 178), eyebrow, font=font(REG, 22), fill=accent)
    y = 220
    for line in title:
        d.text((94, y), line, font=font(BOLD, 60), fill=TEXT)
        y += 66
    d.line((98, y + 10, 470, y + 10), fill=(58, 76, 99), width=2)
    d.text((98, y + 30), subtitle, font=font(REG, 25), fill=MUTED)
    d.text((98, y + 72), features, font=font(REG, 19), fill=accent)
    d.text((98, 650), "Works offline  /  Blender 4.2+  /  Source included",
           font=font(REG, 16), fill=(110, 128, 150))

    shot_img = fit_screenshot(shot, (610, 130, 1210, 590))
    paste_panel(im, shot_img, (610, 130, 1210, 590))
    path = OUT / f"{product}-cover-1280x720.png"
    im.save(path, optimize=True)
    return path


def thumbnail(product: str, short: str, tagline: str, shot: Path,
              accent: tuple[int, int, int]) -> Path:
    im = background(600, 600)
    d = ImageDraw.Draw(im)
    d.rectangle((44, 52, 50, 104), fill=accent)
    d.text((68, 50), short, font=font(BOLD, 34), fill=TEXT)

    shot_img = fit_screenshot(shot, (40, 130, 560, 470))
    paste_panel(im, shot_img, (40, 130, 560, 470))

    d.text((40, 510), tagline, font=font(REG, 20), fill=MUTED)
    d.text((40, 552), "gumroad.com/kylian47", font=font(REG, 15), fill=(105, 124, 148))
    path = OUT / f"{product}-thumbnail-600x600.png"
    im.save(path, optimize=True)
    return path


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)

    sf_shot = WORKSPACE / "sheetfab" / "demos" / "07-nesting.gif"
    sf_frame = OUT / "_sheetfab-nesting.png"
    gif = Image.open(sf_shot)
    gif.seek(gif.n_frames - 1)
    gif.convert("RGB").save(sf_frame)

    outputs = [
        cover("sheetfab", "BLENDER ADD-ON  /  SHEET METAL",
              ["SHEET", "FAB"], "Flat patterns with real bend math.",
              "DXF  /  K-FACTOR  /  BEND TABLE", sf_frame, ACCENT),
        thumbnail("sheetfab", "SHEETFAB", "Fold it. Unfold it. Cut it.",
                  sf_frame, ACCENT),
    ]

    sf_shot2 = WORKSPACE / "splitforge" / "demo" / "showcase" / "04_curved_seam.png"
    sf_shot3 = WORKSPACE / "splitforge" / "demo" / "showcase" / "09_verify_fit.png"
    outputs += [
        cover("splitforge", "BLENDER EXTENSION  /  3D PRINTING",
              ["SPLIT", "FORGE"], "Oversized mesh to printable parts.",
              "CUTS  /  CONNECTORS  /  HOLLOW  /  STL", sf_shot2, ACCENT2),
        thumbnail("splitforge", "SPLITFORGE", "Big model, small printer.",
                  sf_shot3, ACCENT2),
    ]

    sf_frame.unlink(missing_ok=True)
    for p in outputs:
        print(f"{p}  ({p.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
