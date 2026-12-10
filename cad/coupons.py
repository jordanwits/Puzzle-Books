"""Phase 0 tolerance and legibility coupons.

Print these first; record the results in docs/tolerances.md and copy the winning
values into params.py. Every coupon sits on the bed in its intended print
orientation (Z up = build direction), with no supports needed.
"""
from __future__ import annotations

import math

from build123d import (
    Align, Box, BuildPart, BuildSketch, Cylinder, Hole, Locations, Mode, Plane,
    RegularPolygon, extrude,
)

import params as P
from common import PrintPart, emboss, engrave

MIN = (Align.CENTER, Align.CENTER, Align.MIN)   # centred in XY, sitting on Z=0


def fmt(v: float) -> str:
    return f"{v:.2f}".rstrip("0").rstrip(".") if v < 1 else f"{v:g}"


# --- C1: sliding fit --------------------------------------------------------------

def slide_coupon() -> list[PrintPart]:
    """Channels of width bar + 2*clearance; the bar must slide freely but without rattle.
    Models drawers, the meridian slider and the map tiles (vertical walls rubbing)."""
    bar_w, bar_h, depth = 8.0, 5.0, 3.0
    pitch = 15.0
    n = len(P.COUPON_CLEARANCES)
    base_x, base_y, base_z = n * pitch + 6, 40.0, 6.0
    chan_len = 28.0
    with BuildPart() as base:
        Box(base_x, base_y, base_z, align=MIN)
        for i, c in enumerate(P.COUPON_CLEARANCES):
            x = -base_x / 2 + 3 + pitch * (i + 0.5)
            # channel open at the front edge (Y min)
            with Locations((x, -base_y / 2 + chan_len / 2, base_z)):
                Box(bar_w + 2 * c, chan_len + 0.01, depth, align=(Align.CENTER, Align.CENTER, Align.MAX),
                    mode=Mode.SUBTRACT)
            engrave(base, fmt(c), Plane((x, base_y / 2 - 6, base_z)), size=3.2)
    with BuildPart() as bar:
        Box(bar_w, 45.0, bar_h, align=MIN)
        engrave(bar, "8.00", Plane((0, 12, bar_h)), size=3.0, rotation=90)
    return [
        PrintPart("C1_slide_base", base.part, "PLA", "any",
                  f"Channels = 8 mm bar + 2 x clearance. Labels = clearance per side (mm)."),
        PrintPart("C1_slide_bar", bar.part, "PLA", "any",
                  "Print flat. Slide into each channel: pick the tightest that slides freely."),
    ]


# --- C2: rotating fit -------------------------------------------------------------

def rotate_coupon() -> list[PrintPart]:
    """Holes of diameter axle + 2*clearance; models the reel axle. The compass turns on a
    16 mm printed post (D32) and starts from the same clearance."""
    pitch, plate_t = 14.0, 8.0
    n = len(P.COUPON_CLEARANCES)
    px, py = n * pitch + 6, 28.0
    with BuildPart() as plate:
        Box(px, py, plate_t, align=MIN)
        for i, c in enumerate(P.COUPON_CLEARANCES):
            x = -px / 2 + 3 + pitch * (i + 0.5)
            with Locations((x, 4, plate_t)):
                Hole(radius=(P.AXLE_D + 2 * c) / 2, depth=plate_t)
            engrave(plate, fmt(c), Plane((x, -9, plate_t)), size=3.0)
    with BuildPart() as pin:
        Cylinder(7, 2, align=MIN)                                   # flange for bed adhesion
        with Locations((0, 0, 2)):
            Cylinder(P.AXLE_D / 2, 28, align=MIN)
    return [
        PrintPart("C2_rotate_plate", plate.part, "PLA", "any",
                  f"Holes = {P.AXLE_D} mm axle + 2 x clearance. Labels = clearance per side."),
        PrintPart("C2_rotate_pin", pin.part, "PLA", "any",
                  f"{P.AXLE_D} mm pin, printed upright. Spin it in each hole; note wobble vs drag."),
    ]


# --- C3: hardware fits ------------------------------------------------------------

def hardware_coupon() -> list[PrintPart]:
    """Steel 3 mm and 2 mm dowel holes, 6x3, 4x2 and 3x2 magnet pockets, M3 heat-set insert
    holes, and M3 / M2 screw pilots. Each row is tagged at its left end."""
    pitch, row, tag_w = 15.0, 18.0, 12.0
    rows = [
        ("D3", P.PIN3_HOLES, pt := 9.0),           # 3 mm steel dowel, through
        ("6x3", P.MAGNET_POCKETS, P.MAGNET_H + 0.2),
        ("INS", P.INSERT_HOLES, 6.0),
        ("4x2", P.MAGNET_S_POCKETS, P.MAGNET_S_H + 0.2),    # map-lock plug magnets (D31)
        ("D2", P.PIN2_HOLES, pt),                  # slider plunger pin (D34), through
        ("3x2", P.MAGNET_T_POCKETS, P.MAGNET_T_H + 0.2),    # tile magnets (D45)
        ("M3", P.PILOT_M3_HOLES, pt),              # screw pilots, through so any length fits
        ("M2", P.PILOT_M2_HOLES, pt),
    ]
    cols = max(len(sizes) for _, sizes, _ in rows)
    px, py = tag_w + cols * pitch + 6, len(rows) * row + 4
    x0 = -px / 2 + tag_w + 3
    with BuildPart() as plate:
        Box(px, py, pt, align=MIN)
        for r, (tag, sizes, depth) in enumerate(rows):
            y = py / 2 - 2 - row * (r + 0.5)
            engrave(plate, tag, Plane((-px / 2 + 2 + tag_w / 2, y, pt)), size=3.0)
            for i, d in enumerate(sizes):
                x = x0 + pitch * (i + 0.5)
                with Locations((x, y + 2.5, pt)):
                    Hole(radius=d / 2, depth=depth)
                engrave(plate, f"{d:.1f}", Plane((x, y - 6.0, pt)), size=2.8)
    return [PrintPart("C3_hardware", plate.part, "PLA", "any",
                      "Rows tagged at the left. D3: 3 mm steel dowel (through). 6x3: magnet pockets. "
                      "INS: M3 heat-set insert holes (check your insert's datasheet). 4x2: plug magnet "
                      "pockets. D2: 2 mm steel dowel (through). 3x2: tile magnet pockets. M3 / M2: screw "
                      "pilots (through); drive a screw in and out 5 times, then pull-test.")]


# --- C4: gold relief legibility -----------------------------------------------------

def relief_coupon() -> list[PrintPart]:
    """Raised serif text: rows = font size, columns = relief height.
    Pause and swap to gold filament at Z = base thickness (2.0 mm)."""
    base_t = 2.0
    col_pitch, row_pitch = 34.0, 12.0
    nc, nr = len(P.RELIEF_HEIGHTS), len(P.RELIEF_FONT_SIZES)
    px, py = nc * col_pitch + 14, nr * row_pitch + 14
    with BuildPart() as plate:
        Box(px, py, base_t, align=MIN)
        for ci, h in enumerate(P.RELIEF_HEIGHTS):
            x = -px / 2 + 12 + col_pitch * (ci + 0.5)
            engrave(plate, fmt(h), Plane((x, py / 2 - 4.5, base_t)), size=4.5, depth=0.6, font=P.LABEL_FONT_BOLD)
            for ri, fs in enumerate(P.RELIEF_FONT_SIZES):
                y = py / 2 - 12 - row_pitch * (ri + 0.5) + 4
                emboss(plate, "REGIA", Plane((x, y, base_t)), size=fs, height=h,
                       font=P.SERIF_FONT)
        for ri, fs in enumerate(P.RELIEF_FONT_SIZES):
            y = py / 2 - 12 - row_pitch * (ri + 0.5) + 4
            engrave(plate, f"{fs:g}", Plane((-px / 2 + 5, y, base_t)), size=4.5, depth=0.6, font=P.LABEL_FONT_BOLD)
    return [PrintPart("C4_relief", plate.part, "PLA", "green + gold",
                      f"Print face up. Filament swap to gold at Z = {base_t} mm. "
                      "Columns: relief height (mm). Rows: font size (mm).", plate="relief_swap")]


# --- C5: letter reel legibility ---------------------------------------------------

REEL_LETTERS = "REGIALNTOS"


def _reel(raised: bool) -> object:
    with BuildPart() as reel:
        with BuildSketch():
            RegularPolygon(radius=P.REEL_D / 2, side_count=P.REEL_FACES, major_radius=False)
        extrude(amount=P.REEL_W)
        side_faces = [f for f in reel.faces() if abs(f.normal_at().Z) < 1e-6]
        side_faces.sort(key=lambda f: math.atan2(f.center().Y, f.center().X))
        for f, letter in zip(side_faces, REEL_LETTERS):
            n = f.normal_at()
            c = f.center()
            # Baseline runs along the axle (Z), so letters read upright when the reel's
            # axle is horizontal in the book; they stack around the circumference.
            plane = Plane(origin=c, x_dir=(0, 0, 1), z_dir=n)
            if raised:
                emboss(reel, letter, plane, size=6.0, height=0.4, font=P.SERIF_FONT)
            else:
                engrave(reel, letter, plane, size=6.0, depth=0.6, font=P.SERIF_FONT)
        with Locations((0, 0, P.REEL_W)):
            Hole(radius=P.AXLE_D / 2 + P.CLEAR_ROTATE, depth=P.REEL_W)
    return reel.part


def reel_coupon() -> list[PrintPart]:
    return [
        PrintPart("C5_reel_raised", _reel(True), "PLA", "bronze",
                  "Reel printed axis-vertical. Raised letters 0.4 mm. NOTE: letters on vertical "
                  "faces can't be coloured by a layer swap; judge legibility by relief alone."),
        PrintPart("C5_reel_engraved", _reel(False), "PLA", "bronze",
                  "Same reel, letters engraved 0.6 mm. Compare legibility with the raised one."),
    ]


# --- C6: page-edge texture --------------------------------------------------------

def page_block() -> list[PrintPart]:
    """Block with a slightly concave fore edge, like a real book. Print three copies at
    0.12, 0.16 and 0.20 mm layer height in cream PLA and compare the page look."""
    w, d, h, sag = 60.0, 40.0, 30.0, 1.0
    r = ((w / 2) ** 2 + sag ** 2) / (2 * sag)
    with BuildPart() as blk:
        Box(w, d, h, align=MIN)
        with Locations((0, -d / 2 - r + sag, 0)):
            Cylinder(r, h, align=MIN, mode=Mode.SUBTRACT)
        engrave(blk, "PAGE", Plane((0, 4, h)), size=12.0, depth=0.8)   # 5 mm / 0.4 deep was hard to read
    return [PrintPart("C6_page_block", blk.part, "PLA", "cream",
                      "Print this plate 3 times: 0.12 / 0.16 / 0.20 mm layers. Concave face = fore edge.",
                      plate="page_block")]


def build() -> list[PrintPart]:
    return (slide_coupon() + rotate_coupon() + hardware_coupon()
            + relief_coupon() + reel_coupon() + page_block())
