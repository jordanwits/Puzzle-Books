"""Single source of truth for every dimension in the project (millimetres).

Change a value here and rebuild; every part that depends on it updates.
Values marked MEASURE are placeholders until the tolerance coupons are printed
and the results recorded in docs/tolerances.md.
"""

# --- Printer -----------------------------------------------------------------
BED_X = 256.0
BED_Y = 256.0
BED_Z = 256.0
BED_MARGIN = 5.0          # keep parts this far from the bed edge (brim, skirt)

# --- Material ----------------------------------------------------------------
DENSITY = {"PLA": 1.24, "PETG": 1.27}   # g/cm^3

# --- Book exterior (decision D12) --------------------------------------------
BOOK_H = 240.0            # head to tail
BOOK_W = 160.0            # spine to fore edge (cover board width)
BOOK_T = 56.0             # thickness, closed
COVER_SQUARE = 3.0        # cover overhang past the page block (head, tail, fore edge)
WALL = 2.5                # tray wall thickness

# --- Fit clearances (per side unless noted) -- MEASURE ----------------------
CLEAR_SLIDE = 0.25        # sliding parts (drawers, tiles, slider)
CLEAR_ROTATE = 0.20       # rotating parts on an axle (diametral clearance / 2)
CLEAR_PRESS_PIN3 = 3.0    # hole diameter for a 3 mm steel dowel press fit
MAGNET_D = 6.0            # magnet nominal diameter
MAGNET_H = 3.0            # magnet nominal height
MAGNET_POCKET_D = 6.2     # pocket diameter for a magnet (glue-free press fit)
INSERT_M3_HOLE_D = 4.0    # heat-set insert hole; depends on insert brand

# --- Coupon test ranges ------------------------------------------------------
COUPON_CLEARANCES = [0.10, 0.15, 0.20, 0.25, 0.30, 0.40]   # per side, mm
PIN3_HOLES = [2.9, 3.0, 3.1, 3.2, 3.3]
MAGNET_POCKETS = [6.0, 6.1, 6.2, 6.3, 6.4]
INSERT_HOLES = [3.8, 4.0, 4.2, 4.4]
RELIEF_HEIGHTS = [0.4, 0.6, 0.8]
RELIEF_FONT_SIZES = [4.0, 5.0, 6.0, 7.0]

# --- Mechanism nominals (from the concept doc, §4-5) -------------------------
AXLE_D = 6.0              # compass and reel axles
REEL_D = 24.0             # letter reel across flats
REEL_W = 14.0             # reel width along the axle
REEL_FACES = 10           # symbols per reel (decision D8)

# --- Text --------------------------------------------------------------------
LABEL_FONT = "Arial"
LABEL_DEPTH = 0.4         # engraved labels
SERIF_FONT = "Georgia"    # display text (reels, covers) until final fonts are licensed
