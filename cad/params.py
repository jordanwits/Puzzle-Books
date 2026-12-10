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

# --- Thickness stack, closed (decision D40); sums to BOOK_T ------------------
COVER_T = 3.5             # front cover
LEAF_T = 10.0             # inner leaf: tiles, floor, plug space, DRAW bar, back plate
FACE_T = 2.5              # face plate (also the mechanism plate, D37)
CAVITY_T = 36.0           # mechanism cavity
FLOOR_T = 1.5             # tray floor
BACK_SKIN_T = 2.5         # clip-on back-cover skin
assert abs(COVER_T + LEAF_T + FACE_T + CAVITY_T + FLOOR_T + BACK_SKIN_T - BOOK_T) < 1e-6

# --- Fit clearances (per side unless noted) -- MEASURE ----------------------
CLEAR_SLIDE = 0.25        # coupon default only; the book model uses layout.CLEAR_SHORT / CLEAR_LONG (D46)
CLEAR_ROTATE = 0.20       # rotating parts on an axle (diametral clearance / 2)
CLEAR_PRESS_PIN3 = 3.0    # hole diameter for a 3 mm steel dowel press fit
MAGNET_D = 6.0            # magnet nominal diameter
MAGNET_H = 3.0            # magnet nominal height
MAGNET_POCKET_D = 6.2     # pocket diameter for a magnet (glue-free press fit)
MAGNET_S_D = 4.0          # small magnet (map lock, D31) nominal diameter
MAGNET_S_H = 2.0          # small magnet nominal height
MAGNET_S_POCKET_D = 4.2   # pocket diameter for a small magnet
CLEAR_PRESS_PIN2 = 2.0    # hole diameter for a 2 mm steel dowel press fit
INSERT_M3_HOLE_D = 4.0    # heat-set insert hole; depends on insert brand

# --- Coupon test ranges ------------------------------------------------------
COUPON_CLEARANCES = [0.10, 0.15, 0.20, 0.25, 0.30, 0.40]   # per side, mm
PIN3_HOLES = [2.9, 3.0, 3.1, 3.2, 3.3]
MAGNET_POCKETS = [6.0, 6.1, 6.2, 6.3, 6.4]
MAGNET_S_POCKETS = [4.0, 4.1, 4.2, 4.3, 4.4]
PIN2_HOLES = [1.9, 2.0, 2.1, 2.2, 2.3]
INSERT_HOLES = [3.8, 4.0, 4.2, 4.4]
MAGNET_T_H = 2.0                                # tile magnet height (D45; diameter 3, set in leaf.py TMAG_D)
MAGNET_T_POCKETS = [3.0, 3.1, 3.2, 3.3, 3.4]    # tile magnet pockets (book uses 3.0)
PILOT_M3_HOLES = [2.3, 2.5, 2.7, 2.9]           # M3 screw into printed pilot (book uses 2.5)
PILOT_M2_HOLES = [1.4, 1.6, 1.8, 2.0]           # M2 screw into printed pilot (book uses 1.6)
RELIEF_HEIGHTS = [0.4, 0.6, 0.8]
RELIEF_FONT_SIZES = [5.0, 6.0, 7.0, 8.0]      # Sitka Bold breaks up below 5 mm (cad/tools/font_check.py)

# --- Mechanism nominals (from the concept doc, §4-5) -------------------------
AXLE_D = 6.0              # reel axle (the compass turns on its post, D32)
REEL_D = 24.0             # letter reel across flats
REEL_W = 14.0             # reel width along the axle
REEL_FACES = 10           # symbols per reel (decision D8)

# Compass (D32, D33)
DIAL_D = 64.0             # flush dial ring
DIAL_POINTS = 16          # detent positions
DIAL_DIMPLE_D = 12.0      # fingertip dimples, four of them, between the arms of the rose
DIAL_DIMPLE_DEPTH = 2.5
POST_D = 16.0             # fixed hollow post the dial and wheels turn on
KEYWAY = (5.0, 10.0)      # keyway through the post, for a flat 4 mm key with a 5 mm bit
DRIVE_PIN_D = 3.0         # steel drive pins
DRIVE_PIN_CIRCLE_R = 18.0 # gives about 340 degrees of lost motion per wheel
WHEEL_T = 4.0             # drive cam and each floating wheel
SPLINE_TEETH = 16         # wheel rings and cam re-index in dial steps

# Map lock (D31)
TILE_T = 4.0
LEAF_FLOOR_T = 0.8
PLUG_H = 2.4              # magnet cup height
PLUG_TRAVEL = 1.7         # lift needed to clear the DRAW bar
DRAW_BAR_T = 1.4
LEAF_BACK_T = 0.8
TILE_MAGNET_SPACING = 12.0   # minimum offset between the three magnet spots, both axes
MAP_PAPER_RECESS = 0.3

# Meridian (D34)
SLIDER_SLOT = (18.0, 90.0)
SLIDER_RANGE_DEG = (-20, 30)
SLIDER_STEP_DEG = 2       # detent step; 26 positions, 3.6 mm apart
SLIDER_TARGET_DEG = 12
PLUNGER_PIN_D = 2.0
PLUNGER_TRAVEL = 3.0
ROCK_SHAFT_SECTION = 10.0 # square PETG section

# Catches (D37)
CATCH_ENGAGE = 2.0
RELEASE_TRAVEL_MIN = 4.0

# Objects
CIPHER_DISC_D = 56.0      # D35
MEDALLION_D = 30.0        # D40

# --- Text --------------------------------------------------------------------
LABEL_FONT = "Arial"
LABEL_DEPTH = 0.4         # engraved labels
SERIF_FONT = "C:/Windows/Fonts/SitkaB.ttc"   # Sitka Small Bold: display text (reels, covers). Georgia's hairlines
                          # broke up in print. A Windows font: licence for sale to be settled before final art
LABEL_FONT_BOLD = "C:/Windows/Fonts/arialbd.ttf"   # coupon labels that must stay legible
