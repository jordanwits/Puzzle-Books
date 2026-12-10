"""Compare fonts for raised (relief) lettering on FDM prints.

For each font, renders sample text at a given font size and measures how much of the letter
area is thinner than a threshold: the part of each glyph that a disc of that diameter cannot
reach (morphological opening). Thin areas are the hairlines and serifs that break up in print.

    .venv/Scripts/python cad/tools/font_check.py            # writes cad/out/fonts/font_compare.png
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage

FONT_DIR = Path("C:/Windows/Fonts")
OUT = Path(__file__).resolve().parents[1] / "out" / "fonts"
PX_PER_MM = 40                      # render resolution
SIZES_MM = [4.0, 5.0, 6.0, 7.0]     # font sizes on the C4 coupon (em size, as build123d uses)
LINE_W = 0.42                       # one printed line (0.4 nozzle): narrower than this cannot print
GILT_MIN = 0.8                      # D19: gold lines at least 0.8 mm

FONTS = [  # (label, file) — installed fonts only; serif faces in bold
    ("Georgia (current)", "georgia.ttf"),
    ("Georgia Bold", "georgiab.ttf"),
    ("Cambria Bold", "cambriab.ttf"),
    ("Constantia Bold", "constanb.ttf"),
    ("Palatino Linotype Bold", "palab.ttf"),
    ("Sitka Bold", "SitkaB.ttc"),
    ("Times New Roman Bold", "timesbd.ttf"),
]


def disk(d_px: float) -> np.ndarray:
    r = d_px / 2
    n = int(np.ceil(r))
    y, x = np.ogrid[-n:n + 1, -n:n + 1]
    return x * x + y * y <= r * r


def render(path: Path, text: str, size_mm: float) -> np.ndarray:
    font = ImageFont.truetype(str(path), int(round(size_mm * PX_PER_MM)))
    l, t, r, b = font.getbbox(text)
    pad = 20
    img = Image.new("L", (r - l + 2 * pad, b - t + 2 * pad), 0)
    ImageDraw.Draw(img).text((pad - l, pad - t), text, font=font, fill=255)
    return np.array(img) > 127


def thin_fraction(mask: np.ndarray, d_mm: float) -> tuple[float, np.ndarray]:
    opened = ndimage.binary_opening(mask, structure=disk(d_mm * PX_PER_MM))
    thin = mask & ~opened
    return thin.sum() / max(mask.sum(), 1), thin


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    rows = []
    for label, fn in FONTS:
        path = FONT_DIR / fn
        if not path.exists():
            print(f"skip {label}: {fn} not found")
            continue
        res = {}
        for s in SIZES_MM:
            m = render(path, "REGIA", s)
            res[s] = (thin_fraction(m, LINE_W)[0], thin_fraction(m, GILT_MIN)[0])
        rows.append((label, path, res))
        print(f"{label:24s} " + "  ".join(
            f"{s:g}mm: <{LINE_W}={a*100:4.1f}% <{GILT_MIN}={b*100:4.1f}%" for s, (a, b) in res.items()))

    # comparison sheet: each font at 6 mm, thin (< line width) areas in red, < 0.8 mm in orange
    s_show = 6.0
    tiles = []
    for label, path, res in rows:
        m = render(path, "REGIA", s_show)
        _, thin08 = thin_fraction(m, GILT_MIN)
        _, thin04 = thin_fraction(m, LINE_W)
        rgb = np.full(m.shape + (3,), 255, np.uint8)
        rgb[m] = (20, 20, 20)
        rgb[thin08] = (240, 150, 40)
        rgb[thin04] = (220, 30, 30)
        tile = Image.fromarray(rgb)
        head = Image.new("RGB", (max(tile.width, 1450), 60), "white")
        a, b = res[s_show]
        ImageDraw.Draw(head).text((10, 8), f"{label}   at 6 mm: {a*100:.1f}% of letter area thinner than one "
                                            f"print line, {b*100:.1f}% thinner than 0.8 mm",
                                   fill=(0, 0, 0), font=ImageFont.truetype("arial.ttf", 22))
        canvas = Image.new("RGB", (head.width, head.height + tile.height + 20), "white")
        canvas.paste(head, (0, 0)); canvas.paste(tile, (10, head.height))
        tiles.append(canvas)
    w = max(max(t.width for t in tiles), 1450)
    sheet = Image.new("RGB", (w, sum(t.height for t in tiles) + 70), "white")
    ImageDraw.Draw(sheet).text((10, 15), "REGIA at 6 mm.  Red: thinner than one printed line (0.42 mm).  "
                                         "Orange: thinner than 0.8 mm (gold-line rule D19).",
                               fill=(0, 0, 0), font=ImageFont.truetype("arialbd.ttf", 24))
    y = 70
    for t in tiles:
        sheet.paste(t, (0, y)); y += t.height
    out = OUT / "font_compare.png"
    sheet.save(out)
    print("wrote", out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
