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


# --- C6b: grooved page edges ------------------------------------------------------
# C6 showed plain layer lines are too faint to read as pages at any layer height.
# These blocks cut fine horizontal grooves into the front and both ends (the three
# page faces of a real book block), so each line is a real shadow, not layer texture.
# Each groove is one 0.20 mm layer tall and starts on a layer boundary, so the plate
# must be printed at 0.20 mm layers (first layer 0.20).

PG_LAYER = 0.2
PG_W, PG_D, PG_H = 34.0, 16.0, 20.0
PG_MARGIN = 1.0                                 # plain band at the bottom and top


def _groove_bands(pattern) -> list[tuple[float, float]]:
    """(z0, depth) of each groove. pattern = (pitch, depth), 'random' or None (plain)."""
    if pattern is None:
        return []
    bands, z = [], PG_MARGIN
    if pattern == "random":
        import random
        rng = random.Random(1899)               # fixed seed: the same "paper" every build
        while z + PG_LAYER <= PG_H - PG_MARGIN + 1e-9:
            bands.append((round(z, 4), rng.choice([0.1, 0.15, 0.2])))
            z += rng.choices([0.4, 0.6, 0.8, 1.0, 1.2], weights=[1, 3, 3, 2, 1])[0]
        return bands
    pitch, depth = pattern
    while z + PG_LAYER <= PG_H - PG_MARGIN + 1e-9:
        bands.append((round(z, 4), depth))
        z += pitch
    return bands


def _grooved_block(pattern, label: str):
    w, d, h = PG_W, PG_D, PG_H
    with BuildPart() as blk:
        Box(w, d, h, align=MIN)
        for z0, dd in _groove_bands(pattern):
            # U-shaped cut: front (-Y) and both ends (+/-X); the back (+Y) stays plain
            with Locations((0, 0, z0)):
                Box(w + 2, d + 2, PG_LAYER, align=MIN, mode=Mode.SUBTRACT)
            with Locations((0, dd / 2, z0)):
                Box(w - 2 * dd, d - dd, PG_LAYER, align=MIN)          # put the core back (to the back face)
        engrave(blk, label, Plane((0, 0, h)), size=5.0, depth=0.6, font=P.LABEL_FONT_BOLD)
    return blk.part


PAGE_GROOVES = [  # (pitch mm, depth mm) or "random" / None
    ((0.6, 0.1), "0.6x0.1"), ((0.6, 0.2), "0.6x0.2"),
    ((0.8, 0.1), "0.8x0.1"), ((0.8, 0.2), "0.8x0.2"),
    ((1.0, 0.1), "1.0x0.1"), ((1.0, 0.2), "1.0x0.2"),
    ("random", "RANDOM"), (None, "PLAIN"),
]


def page_grooves() -> list[PrintPart]:
    return [PrintPart(f"C6b_pages_{label.replace('.', '').lower()}", _grooved_block(pat, label), "PLA", "cream",
                      "Grooved page faces: label = line spacing x depth (mm). Front and both ends are page "
                      "faces; the back is plain. Print at 0.20 mm layers.", plate="pages_reels")
            for pat, label in PAGE_GROOVES]


# --- Leaf coupons: geometry taken from the book model ------------------------------
# C7 and C8 cut their shapes straight from cad/book/leaf.py, so they test the model as
# drawn and follow it when it changes.

def _leaf():
    import sys
    from pathlib import Path
    book = str(Path(__file__).parent / "book")
    if book not in sys.path:
        sys.path.insert(0, book)
    import leaf
    return leaf


def _on_bed(shape, flip: bool = False):
    """Move a world-coordinate shape onto the bed (min Z = 0), optionally upside down."""
    from build123d import Pos, Rot
    if flip:
        shape = Rot(180, 0, 0) * shape
    bb = shape.bounding_box()
    return Pos(-bb.center().X, -bb.center().Y, -bb.min.Z) * shape


def _engrave_shape(shape, text: str, plane: Plane, size: float, depth: float):
    from build123d import add
    with BuildPart() as b:
        add(shape)
        engrave(b, text, plane, size=size, depth=depth, font=P.LABEL_FONT_BOLD)
    return b.part


# --- C7: map tile bed ---------------------------------------------------------------

TB_FLOOR = 1.6          # coupon floor under the bed (the book's floor is a separate 0.8 sheet)
TB_WALL = 4.0           # outer wall beyond the bed's -X wall face and round the rail slot
TB_RAIL_STICK = 3.0     # the rail sticks out this far at the tail end, to pull it by


def tile_bed() -> list[PrintPart]:
    """The puzzle 1 sliding map at full size, without the magnetic lock: a one-piece tray
    with the model's bed walls (tongues on the spine-side and tail walls, groove in the head
    wall), the eight tiles from leaf.make_tile, and the fore-edge rail. In the book the rail
    is screwed down (M2); here it slides into a slot open at the tail end, so the coupon
    needs no hardware. Tiles 6-8 keep their (empty) magnet pockets."""
    lf = _leaf()
    box = lf.box
    z_bot = lf.Z_FLOOR1 - TB_FLOOR
    rail_x1 = 152.75                             # leaf.make_rail's outer face
    c = lf.L.CLEAR_SHORT                        # 0.10 (C1): keeps the rail within 0.1 of where the book screws it
    slot_x1 = rail_x1 + c
    rail_y0, rail_y1 = 61.75, 202.25            # as in the book
    x0, x1 = lf.BX0 - TB_WALL, slot_x1 + TB_WALL
    y0, y1 = rail_y0, rail_y1 + c + TB_WALL
    tray = box(x0, y0, z_bot, x1, y1, lf.Z_TOP)
    tray = tray.cut(box(lf.BX0, lf.BY0, lf.Z_FLOOR1, lf.BX1, lf.BY1, lf.Z_TOP + 1))                 # bed
    tray = tray.cut(box(lf.BX1, y0 - 1, lf.Z_FLOOR1, slot_x1, rail_y1 + c, lf.Z_TOP + 1))  # rail slot
    tray = tray.fuse(lf.tongue("x", lf.BX0, +1, lf.BY0, lf.BY1))
    tray = tray.fuse(lf.tongue("y", lf.BY0, +1, lf.BX0, lf.BX1))
    tray = tray.cut(lf.groove("y", lf.BY1, +1, lf.BX0 - 0.5, lf.BX1))
    tray = _engrave_shape(tray, "C7", Plane((x0 + TB_WALL / 2 + 12, y0 + 2.8, lf.Z_TOP)), size=3.5, depth=0.4)

    rail = box(lf.BX1, rail_y0 - TB_RAIL_STICK, lf.Z_FLOOR1, rail_x1, rail_y1, lf.Z_TOP)
    rail = rail.cut(lf.groove("x", lf.BX1, +1, rail_y0 - TB_RAIL_STICK - 1, rail_y1 + 1))
    # The rail prints lying on its outer face, so its groove opens upward with no overhang.
    from build123d import Rot
    rail = _on_bed(Rot(0, 90, 0) * rail)

    parts = [
        PrintPart("C7_tile_tray", _on_bed(tray), "PLA", "parchment (any)",
                  "Tile bed tray, printed floor down. The fore-edge rail slides into the slot from the "
                  "tail end after the tiles are in.", plate="tile_bed"),
        PrintPart("C7_tile_rail", rail, "PLA", "parchment (any)",
                  "Fore-edge rail with the bed's +X groove, printed on its outer face.", plate="tile_bed"),
    ]
    for t in range(1, 9):
        tile = lf.make_tile(t)
        cx, cy = lf.L.cell_centre(t % 3, t // 3)
        tile = _engrave_shape(tile, str(t), Plane((cx, cy, lf.CAP_Z1)), size=8.0, depth=0.4)
        parts.append(PrintPart(f"C7_tile{t}", _on_bed(tile), "PLA", "ivory (any)",
                               f"Map tile {t}, printed face up. The number sits under the map paper in the book.",
                               plate="tile_bed"))
    return parts


# --- C8: leaf back-plate snap lip -------------------------------------------------
# First print (2026-12-11, lips 0.4 / 0.6 / 0.8): no plate went in. The model drew both fits
# size-for-size: Ø2 pegs in Ø2 holes, and a 0.4 mm plate flange in a 0.4 mm slot under the
# lip. With the pegs cut off the flange still wouldn't go under, though paper would: the lip
# sags into its slot as it prints. C8b keeps the model's 0.6 lip and tests the slot instead.

SNAP_BAND = (118.0, 142.0)          # a 24 mm strip across the leaf, through the four press pegs at Y 130
SNAP_RELIEFS = [0.2, 0.4, 0.6]      # extra slot height under each lip, whole 0.20 mm layers (the model has none)
SNAP_RELIEF_RUN = 1.0               # relief reaches this far inboard of the lip tip
SNAP_TIP_GAP = 0.2                  # plate's lower part to lip tip, per side (the model has 0.1)


def snap_lip() -> list[PrintPart]:
    """Full-width strips of the leaf frame and its back plate, cut from the model at Y 118-142,
    which takes in a row of four press pegs. The lip is the model's 0.6 mm; each frame strip
    recesses its underside face along both skirts by 0.2, 0.4 or 0.6 mm, from the skirt to
    1 mm inboard of the lip tip, so the slot under the lip is 0.6-1.0 mm for the 0.4 mm flange
    (whole layers: the groove floor is a top surface of the upside-down print). Both the lip and
    the plate's flange print as overhangs and sag into that slot, so the groove takes up both.
    Peg holes are Ø2.5, and the plate's lower part stands 0.2 off each lip tip (the model has
    0.1). The three plates are identical and fit any frame.
    The frame strip prints top face down, as the frame does, so the lips are a 0.6 mm overhang
    on the last two layers; the plate prints with its show face down and pegs up. The strip's
    tile bed and floor pocket are filled in: upside down, the real cross-section would leave
    the 4.1 mm bed floor bridging ~130 mm, 5 mm above the bed."""
    lf = _leaf()
    ya, yb = SNAP_BAND
    band = lf.box(0, ya, 30, 170, yb, 60)
    fill = lf.box(lf.AXX, ya, lf.Z_FLOOR0 - 0.01, 157.0, yb, lf.Z_TOP)
    base = lf.isect(lf.make_frame(), band).fuse(fill)
    peg_hole = lf.PEG_D + 2 * lf.L.CLEAR                    # Ø2.5: the project's round-hole clearance
    holes = [lf.zcyl(x, y, lf.Z_BACK1 - 0.05, lf.Z_BACK1 + lf.PEG_HOLE_H, peg_hole)
             for x, y in lf.PEGS if ya < y < yb]
    base = lf.cut_all(base, holes)
    reach = lf.LIP_W + SNAP_RELIEF_RUN
    parts = []
    for r in SNAP_RELIEFS:
        frame = lf.cut_all(base, [lf.box(lf.XS0, ya - 1, lf.Z_BACK1 - 0.01, lf.XS0 + reach, yb + 1, lf.Z_BACK1 + r),
                                  lf.box(lf.XS1 - reach, ya - 1, lf.Z_BACK1 - 0.01, lf.XS1, yb + 1, lf.Z_BACK1 + r)])
        tag = fmt(r).replace(".", "")
        frame = _engrave_shape(frame, f"SLOT +{fmt(r)}",
                               Plane((82.0, ya, (lf.Z_BACK1 + lf.Z_FLOOR0) / 2), x_dir=(1, 0, 0), z_dir=(0, -1, 0)),
                               size=2.6, depth=0.4)
        parts.append(PrintPart(f"C8b_frame_slot{tag}", _on_bed(frame, flip=True), "PLA", "parchment (any)",
                               f"Leaf frame strip, 0.6 lip, slot {fmt(0.4 + r)} mm for the 0.4 flange. "
                               "Prints top face down, like the frame.", plate="snap_lip_2"))
    plate = lf.isect(lf.make_back(), band)
    lo = lf.XS0 + lf.LIP_W + lf.PLATE_GAP                    # the lower part's edge in the model
    extra = SNAP_TIP_GAP - lf.PLATE_GAP
    plate = lf.cut_all(plate, [lf.box(lo - 1, ya - 1, lf.Z0 - 1, lo + extra, yb + 1, lf.LIP_Z1),
                               lf.box(lf.XS1 - (lo - lf.XS0) - extra, ya - 1, lf.Z0 - 1, lf.XS1 + 1, yb + 1, lf.LIP_Z1)])
    plate = _engrave_shape(plate, "C8b", Plane((60.0, 124.0, lf.Z_BACK1)), size=3.0, depth=0.3)
    parts.append(PrintPart("C8b_plate", _on_bed(plate), "PLA", "parchment (any)",
                           "Back plate strip (the model's), show face down, pegs up. Fits any C8b frame.",
                           qty=3, plate="snap_lip_2"))
    return parts


def build() -> list[PrintPart]:
    reels = reel_coupon()
    for r in reels:                     # reprinted in Sitka Bold beside the grooved blocks
        r.plate = "pages_reels"
    return (slide_coupon() + rotate_coupon() + hardware_coupon()
            + relief_coupon() + reels + page_block() + page_grooves()
            + tile_bed() + snap_lip())
