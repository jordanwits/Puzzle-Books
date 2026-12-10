"""The integration contract for the 3D book model. EVERY module builds to these numbers.

Coordinates (mm), book closed and lying on its back:
    X: 0 at the spine's outer face  ->  160 at the fore edge of the covers
    Y: 0 at the tail (bottom edge)  ->  240 at the head (top edge)
    Z: 0 at the back cover's outer face  ->  56 at the front cover's outer face
"Front" means +Z (facing the player). "Clockwise" always means clockwise seen from the front.

Meshes are modelled in WORLD coordinates in the REST pose: book closed, every lock locked,
every state variable = 0. Motion is described by kinematic nodes (see NODES) driven by the
state variables in VARS. Do not change anything in this file; if a number here is wrong,
work around it locally if you can, and report it (see CONTRACT.md).
"""
from __future__ import annotations

import math

# ----------------------------------------------------------------------------- exterior
BOOK_X, BOOK_Y, BOOK_Z = 160.0, 240.0, 56.0
SQUARE = 3.0                    # cover overhang past the page block: head, tail, fore edge
SPINE_WALL = 3.0                # spine wall, X 0..3

# ----------------------------------------------------------------------------- Z stack (D40)
Z_SKIN = 2.5                    # back panel / clip-on skin: Z 0..2.5
Z_FLOOR = 4.0                   # tray floor: Z 2.5..4.0 ; cavity starts at 4.0
Z_FACE0 = 40.0                  # face plate underside (cavity is Z 4..40 = 36 mm)
Z_FACE1 = 42.5                  # face plate top (the instrument face). NOTHING stands above this (D30)
Z_LEAF1 = 52.5                  # leaf top (leaf is Z 42.5..52.5 = 10 mm)
Z_TOP = 56.0                    # front cover is Z 52.5..56

# ----------------------------------------------------------------------------- page block / tray
TRAY_X0, TRAY_X1 = 3.0, 157.0   # page block outer (154 wide)
TRAY_Y0, TRAY_Y1 = 3.0, 237.0   # page block outer (234 tall)
WALL = 2.5
IN_X0, IN_X1 = 5.5, 154.5       # tray interior
IN_Y0, IN_Y1 = 5.5, 234.5
# The tray is Z 2.5..40 (floor 1.5). The face plate (X 3..157, Y 3..237, Z 40..42.5) sits on its walls.

CLEAR = 0.25                    # general gap per side: vertical (Z) gaps, round holes, fixed gaps
CLEAR_SHORT = 0.10              # side-to-side sliding fit, short slider (<= ~30 mm of guide); C1 coupon, PLA
CLEAR_LONG = 0.15               # side-to-side sliding fit, long slider (drawers, meridian slider); C1 coupon + margin
CLEAR_ROT = 0.20                # rotating clearance per side (C2 coupon confirmed 0.20)

# ----------------------------------------------------------------------------- zones in plan
# Spine drawer strip (spine side)
SPINE_CH_X0, SPINE_CH_X1 = 5.5, 25.5          # drawer channel
SPINE_PART_X0, SPINE_PART_X1 = 25.5, 27.5     # partition wall, from Y = TAILZONE_WALL_Y1 to the head wall
SPINE_DRAWER = dict(x0=SPINE_CH_X0 + CLEAR_LONG, x1=SPINE_CH_X1 - CLEAR_LONG, y0=87.0, y1=237.0, z0=4.25, z1=38.25)   # 19.7 x 150 x 34
SPINE_SPRING = dict(x=15.5, z=21.0, y_fixed=75.0, y_drawer=87.0, stroke=25.0)  # axis +Y; pushes drawer rear
# Striker on the spine drawer: a Ø3 steel pin, axis along X, sticking out of the drawer's +X side
# through a slot in the partition. The rock shaft's left-arm tooth sits on its +Y (head) side.
SPINE_STRIKER = dict(y=140.0, z=30.0, x0=SPINE_DRAWER["x1"], x1=31.5, d=3.0)
SPINE_PIN_CORRIDOR = dict(x0=27.5, x1=33.0, y0=138.0, y1=237.0, z0=27.0, z1=33.0)  # KEEP CLEAR (pin travels here)

# Tail drawer (full width, at the tail)
TAIL_DRAWER = dict(x0=10.0, x1=150.0, y0=3.0, y1=71.0, z0=4.25, z1=34.25)       # 140 x 68 x 30
TAILZONE_WALL_Y0, TAILZONE_WALL_Y1 = 71.5, 73.5   # internal wall across the tray, top at Z 34.5 (not 40)
TAILZONE_WALL_Z1 = 34.5
# Striker: Ø3 steel pin, axis Z, standing on the drawer's rear wall. The compass slide's hook sits on
# its -Y (tail) side and releases by moving -X.
TAIL_STRIKER = dict(x=60.0, y=69.0, z0=34.25, z1=38.5, d=3.0)
TAIL_SPRING = dict(x=80.0, z=10.0, y_fixed=104.0, y_drawer=71.0, stroke=22.0)    # axis -Y; tube X 75..85, Z 4.5..15.5, Y 73.5..104

# Fore-edge door compartment
DOOR_PART_X0, DOOR_PART_X1 = 128.5, 130.5     # partition wall
DOOR_CAV = dict(x0=130.5, x1=154.5, y0=100.0, y1=210.0, z0=4.0, z1=40.0)        # end walls Y 98..100 and 210..212
DOOR = dict(x0=154.5, x1=157.0, y0=100.0, y1=210.0, z0=5.0, z1=37.0)            # 110 x 32 piece of the fore-edge wall
DOOR_HINGE = dict(x=155.75, y=101.5)          # Ø3 steel pin, axis Z, at the door's tail end
# Striker: Ø3 steel pin, axis Z, on a tab on the door's inner face near its free (head) end.
# The reel lock's pawl hook sits on its +X side and releases by moving +Y.
DOOR_STRIKER = dict(x=146.0, y=204.0, z0=31.0, z1=37.0, d=3.0)
DOOR_PAWL_WINDOW = dict(x0=128.0, x1=131.0, y0=196.0, y1=212.0, z0=26.0, z1=40.0)  # opening through the door partition

# Middle zone: X 27.5..128.5
# Compass (P2) and the key lock under it (P5)
CX, CY = 64.0, 125.0            # compass centre
DIAL_D = 64.0                   # flush dial; hole in the face plate is Ø64.6
DIAL_HOLE_D = 64.6
POST_D = 16.0                   # fixed hollow post; keyway through it is 5 x 10 (long side along X)
KEYWAY = (10.0, 5.0)            # (X size, Y size)
POST_FLANGE_D = 22.0            # post top flange retains the dial
CAP_D = 13.0                    # star cap, 1.5 thick, top flush at Z 42.5
CAP_PIVOT = (CX, CY + 6.5)      # cap pivots clockwise about a pin here. On the keyway's long side (+Y), where the post
                                # has 3 mm of wall; at +X it had 0.5 mm to the keyway's end (found by the compass module)
PIN_CIRCLE_R = 18.0             # Ø3 steel drive pins
WHEEL_D = 50.0
FENCE_BEARING = 180.0           # the fence/lever sits on the tail side of the pack (bearing S from the centre)
BRACKET = dict(x0=34.0, x1=94.0, y0=92.0, y1=158.0, z0=21.8, z1=24.8)           # carrier plate under the pack
BRACKET_STANDOFFS = [(40.0, 98.0), (88.0, 98.0), (40.0, 152.0), (88.0, 152.0)]  # to the face plate underside
# Key lock (P5): hangs under the bracket. Rotor axis = compass axis.
BOLT = dict(y=120.0, z=20.0, d=3.0, x_tip_locked=103.0, withdraw=5.0)           # steel bolt, axis X, withdraws -X

# Meridian (P6)
SL_X = 112.0                    # slot centreline
SL_SLOT = dict(x0=103.0, x1=121.0, y0=77.0, y1=181.0)       # opening in the face plate
SL_Y0DEG = 120.0                # carriage centre at 0 deg
SL_MM_PER_DEG = 1.8             # +deg is toward the head (+Y); range -20..+30; clicks every 2 deg (3.6 mm)
SL_TARGET_DEG = 12
def slider_y(deg: float) -> float:
    return SL_Y0DEG + SL_MM_PER_DEG * deg
KEEL = dict(x0=99.5, x1=102.5, z0=18.0, z1=40.0)            # carriage fin the bolt enters; hole at BOLT y/z when at 0 deg
LATCH_PLATE = dict(x0=104.0, x1=120.0, y0=78.0, y1=180.0, z0=26.0, z1=30.0)
PLUNGER = dict(d=2.0, blind=3.0, through=7.0)               # pin travel: 3 mm into a blind hole, 7 mm at the target
ROCK = dict(y=176.0, z=11.0, section=10.0, x0=28.5, x1=117.0)   # U-shaped rock shaft; axis along X
ROCK_RIGHT_TIP = (SL_X, slider_y(SL_TARGET_DEG))             # plunger pin presses here (post top at Z 25.5)
ROCK_LEFT_ARM_X = (28.5, 34.5)                               # left arm stays outside the spine partition
# Left arm's upstand carries the tooth on the +Y side of the spine striker pin (it IS the pawl).

# Reels (P4)
REEL_Y, REEL_Z = 210.0, 29.4    # axis along X
REEL_AF = 24.0                  # decagon across flats (apothem 12)
REEL_N = 10
REEL_W = 14.0
REEL_PITCH = 15.0
REEL_X = [48.0 + REEL_PITCH * i for i in range(5)]          # reel centres
REEL_WINDOW = dict(x0=39.0, x1=117.0, y0=199.0, y1=221.0)   # opening in the face plate
RING = "AEGILNORST"             # letters round each reel; face j carries RING[j]
TARGET = "REGIA"                # reel i unlocks at RING.index(TARGET[i]) -> faces 7, 1, 2, 3, 0

# Leaf (P1)
LEAF = dict(x0=5.0, x1=157.0, y0=3.0, y1=237.0, z0=42.5, z1=52.5)
LEAF_AXIS = dict(x=15.0, z=49.5)       # hinge axis along Y, 3 mm below the leaf's top so a Ø3 pin, its bore and a 1.2 mm
                                       # wall fit under Z 52.5 (at Z 52.5 no hinge could be built: found by the leaf module).
                                       # The leaf's spine-side edge is rounded about it (R 7 below the axis).
GUTTER = dict(x0=3.0, x1=15.0)         # fixed rail on the face plate holding the leaf's hinge pins
LEAF_STACK = dict(back=0.8, bar=1.4, lift=2.6, floor=0.8, clear=0.2, tile=4.0)   # from Z 42.5 up; sums to 9.8
TILE_PITCH = 43.0
TILE = 42.7
MAP_X0 = 17.5                   # map bed: X 17.5..146.5, Y 67.5..196.5 (3 x 3 cells of 43)
MAP_Y1 = 196.5                  # head edge of the bed. Cell (col, row): col 0 at the spine side, row 0 at the head
def cell_centre(col: int, row: int) -> tuple[float, float]:
    return (MAP_X0 + TILE_PITCH * (col + 0.5), MAP_Y1 - TILE_PITCH * (row + 0.5))
# Tile ids as in the 2D demo: id = row*3 + col ; id 0 is the gap (top-left). Tiles 6, 7, 8 are the bottom row.
# Magnet spot inside a cell, measured from the cell's spine-side / head-side corner: (toward fore edge, toward tail)
MAG_SPOT = {6: (10.0, 21.5), 7: (22.2, 34.4), 8: (34.4, 8.6)}
def magnet_xy(tile_id: int) -> tuple[float, float]:
    col, row = tile_id % 3, tile_id // 3
    dx, dy = MAG_SPOT[tile_id]
    return (MAP_X0 + TILE_PITCH * col + dx, MAP_Y1 - TILE_PITCH * row - dy)
PLUG = dict(magnet_d=4.0, magnet_h=2.0, cup_d=6.0, h=2.4, travel=1.7)
DRAW_TRAVEL = 7.0               # DRAW slides toward the tail (-Y)
CLOSURE_MAGNETS = [(150.0, 20.0), (150.0, 220.0)]   # 6 x 3 mm; one in the cover underside, one in the leaf top, each spot

# Cover
COVER_AXIS = dict(x=1.75, z=54.25)     # SUPERSEDED: the shell module found this unbuildable. The real hinge is a Ø2 rod at
COVER_HINGE = dict(x=2.4, z=53.6, barrel_r=2.4)   # (X 2.4, Z 53.6) with R 2.4 knuckle barrels, on the shell's own node "shell_cover"

# ----------------------------------------------------------------------------- colours
C = dict(
    green="#1F3B2D", gilt="#C9A44C", ivory="#EDE3CB", parchment="#C7AE86", brown="#2E2318",
    bronze="#7B5A33", bronze_lt="#A27C4A", steel="#AEB4B8", magnet="#C8CCD0", petg="#33363A",
    plaplus="#8D7B62", paper="#EFE6D0", wax="#8C2B24", page="#E9DFC6",
)

# ----------------------------------------------------------------------------- state variables
# All are 0 in the rest pose. `hi` is the value in the fully moved state.
VARS = {
    "cover":       dict(lo=0, hi=199, unit="deg", doc="front cover open angle"),
    "leaf":        dict(lo=0, hi=136, unit="deg", doc="map leaf open angle; it leans back against a full-length stop, clear of the open cover's hinge barrels (the leaf module sets the exact hi)"),
    "draw":        dict(lo=0, hi=DRAW_TRAVEL, unit="mm", doc="DRAW bar pulled toward the tail"),
    "dial":        dict(lo=-1e9, hi=1e9, unit="deg", doc="dial + drive cam, clockwise. Pointer points at this bearing (0 = N)"),
    "wheel1":      dict(lo=-1e9, hi=1e9, unit="deg", doc="front floating wheel, clockwise; same number as `b` in the 2D demo"),
    "wheel2":      dict(lo=-1e9, hi=1e9, unit="deg", doc="back floating wheel, clockwise; same number as `c` in the 2D demo"),
    "lever":       dict(lo=0, hi=1, unit="deg", doc="fence lever dropped into the gates (module sets hi)"),
    "slide":       dict(lo=0, hi=5, unit="mm", doc="compass release slide pulled toward -X; its hook frees the tail drawer"),
    "tail_drawer": dict(lo=0, hi=60, unit="mm", doc="tail drawer out along -Y"),
    "reel_bar":    dict(lo=0, hi=4, unit="mm", doc="reel locking bar driven +X by its spring"),
    "door_pawl":   dict(lo=0, hi=1, unit="deg", doc="door pawl swung to release (module sets hi)"),
    "door":        dict(lo=0, hi=100, unit="deg", doc="fore-edge door open, clockwise about its hinge pin"),
    "cap":         dict(lo=0, hi=150, unit="deg", doc="star cap swung aside, clockwise about CAP_PIVOT"),
    "key_lift":    dict(lo=0, hi=40, unit="mm", doc="key raised out of the post along +Z (0 = seated)"),
    "key_turn":    dict(lo=0, hi=90, unit="deg", doc="key and rotor turned clockwise"),
    "bolt":        dict(lo=0, hi=5, unit="mm", doc="steel bolt withdrawn toward -X"),
    "slider":      dict(lo=-36, hi=54, unit="mm", doc="meridian carriage along +Y; 1.8 mm per degree, 0 at 0 deg"),
    "plunger":     dict(lo=0, hi=7, unit="mm", doc="slider knob and pin pressed in along -Z (3 at a blind hole, 7 at the target)"),
    "rock":        dict(lo=0, hi=1, unit="deg", doc="rock shaft tipped, arm tips down (module sets hi)"),
    "spine_drawer": dict(lo=0, hi=150, unit="mm", doc="spine drawer out along +Y"),
    # presence flags (0/1) used by `visible_if`
    "key_present":  dict(lo=0, hi=1, unit="flag", doc="1 while the key is in the lock"),
    "tail_taken":   dict(lo=0, hi=1, unit="flag", doc="1 once the tail drawer's contents are taken"),
    "door_taken":   dict(lo=0, hi=1, unit="flag", doc="1 once the key and note are taken from the door"),
    "spine_taken":  dict(lo=0, hi=1, unit="flag", doc="1 once the spine drawer's contents are taken"),
}
for _i in range(5):
    VARS[f"reel{_i}"] = dict(lo=-1e9, hi=1e9, unit="deg", doc=f"reel {_i}: 36 x index of the letter on top (face 0 = 'A' on top at 0)")
for _k in range(3):
    VARS[f"plug{_k}"] = dict(lo=0, hi=PLUG["travel"], unit="mm", doc=f"plug under bottom-row cell {_k} lifted toward the tile (+Z)")
for _t in range(1, 9):
    VARS[f"tile{_t}_dx"] = dict(lo=-86, hi=86, unit="mm", doc=f"tile {_t} offset from its solved cell along +X")
    VARS[f"tile{_t}_dy"] = dict(lo=-86, hi=86, unit="mm", doc=f"tile {_t} offset from its solved cell along +Y")

# ----------------------------------------------------------------------------- kinematic nodes
# kind: fixed | revolute (deg about axis through origin) | prismatic (mm along axis) | stretch (see kit.Node)
# A node's motion is applied in the rest frame, then its parent's motion on top.
def _n(id, parent=None, kind="fixed", origin=(0, 0, 0), axis=(0, 0, 1), var=None, scale=1.0):
    return dict(id=id, parent=parent, kind=kind, origin=origin, axis=axis, var=var, scale=scale)

NODES = [
    _n("fixed"),
    _n("cover", None, "revolute", (COVER_AXIS["x"], 0, COVER_AXIS["z"]), (0, -1, 0), "cover"),
    _n("leaf", None, "revolute", (LEAF_AXIS["x"], 0, LEAF_AXIS["z"]), (0, -1, 0), "leaf"),
    _n("draw", "leaf", "prismatic", axis=(0, -1, 0), var="draw"),
    *[_n(f"plug{k}", "leaf", "prismatic", axis=(0, 0, 1), var=f"plug{k}") for k in range(3)],
    *[x for t in range(1, 9) for x in (
        _n(f"tile{t}_x", "leaf", "prismatic", axis=(1, 0, 0), var=f"tile{t}_dx"),
        _n(f"tile{t}", f"tile{t}_x", "prismatic", axis=(0, 1, 0), var=f"tile{t}_dy"))],
    _n("dial", None, "revolute", (CX, CY, 0), (0, 0, -1), "dial"),
    _n("wheel1", None, "revolute", (CX, CY, 0), (0, 0, -1), "wheel1"),
    _n("wheel2", None, "revolute", (CX, CY, 0), (0, 0, -1), "wheel2"),
    _n("slide", None, "prismatic", axis=(-1, 0, 0), var="slide"),
    # "lever" (child of slide) is defined by the compass module: it owns the pivot position.
    _n("tail_drawer", None, "prismatic", axis=(0, -1, 0), var="tail_drawer"),
    *[_n(f"reel{i}", None, "revolute", (REEL_X[i], REEL_Y, REEL_Z), (-1, 0, 0), f"reel{i}") for i in range(5)],
    _n("reel_bar", None, "prismatic", axis=(1, 0, 0), var="reel_bar"),
    # "door_pawl" is defined by the reels module: it owns the pivot position.
    _n("door", None, "revolute", (DOOR_HINGE["x"], DOOR_HINGE["y"], 0), (0, 0, -1), "door"),
    _n("cap", None, "revolute", (CAP_PIVOT[0], CAP_PIVOT[1], 0), (0, 0, -1), "cap"),
    _n("key", None, "prismatic", axis=(0, 0, 1), var="key_lift"),
    _n("key_turn", "key", "revolute", (CX, CY, 0), (0, 0, -1), "key_turn"),
    _n("rotor", None, "revolute", (CX, CY, 0), (0, 0, -1), "key_turn"),
    _n("bolt", None, "prismatic", axis=(-1, 0, 0), var="bolt"),
    _n("carriage", None, "prismatic", axis=(0, 1, 0), var="slider"),
    _n("plunger", "carriage", "prismatic", axis=(0, 0, -1), var="plunger"),
    _n("rock", None, "revolute", (0, ROCK["y"], ROCK["z"]), (1, 0, 0), "rock"),
    _n("spine_drawer", None, "prismatic", axis=(0, 1, 0), var="spine_drawer"),
]

# ----------------------------------------------------------------------------- standard poses
_T = [RING.index(ch) * 36 for ch in TARGET]
# From p2 on, the cover and the leaf are open (the player is working on the instrument face).
_OPEN = {"cover": 199, "leaf": "hi", "plug0": 1.7, "plug1": 1.7, "plug2": 1.7}
_KEY = {"cap": 150, "key_present": 1, "key_turn": 90, "bolt": 5}
POSES = {
    "rest": {},
    "p1_free": {"plug0": 1.7, "plug1": 1.7, "plug2": 1.7, "draw": DRAW_TRAVEL},
    "leaf_open": dict(_OPEN),
    "p2_open": {**_OPEN, "dial": 270, "wheel1": 350, "wheel2": 65, "lever": "hi", "slide": 5, "tail_drawer": 22},
    "p4_open": {**_OPEN, **{f"reel{i}": _T[i] for i in range(5)}, "reel_bar": 4, "door_pawl": "hi", "door": 100},
    "p5_key_in": {**_OPEN, "cap": 150, "key_present": 1},
    "p5_open": {**_OPEN, **_KEY},
    "p6_press_blind": {**_OPEN, **_KEY, "slider": 10.8, "plunger": 3},
    "p6_open": {**_OPEN, **_KEY, "slider": 21.6, "plunger": 7, "rock": "hi", "spine_drawer": 25},
}

# ----------------------------------------------------------------------------- keep-in envelopes
# Each module's parts must stay inside the union of its boxes in every pose (moving compartments excepted
# along their travel). Boxes are (x0, y0, z0, x1, y1, z1).
ENVELOPE = {
    "shell": [(0, 0, 0, 160, 240, 56)],
    "leaf": [(3, 3, 42.5, 157, 237, 52.5),
             (5.5, 9.0, 40.0, 12.1, 231.0, 42.5),        # screws up through the face plate into the gutter rail
             (73.3, 46.7, 40.0, 96.5, 62.3, 42.5)],      # screws up through the face plate into the keeper guide
    "compass": [(28, 74, 21.8, 100, 160, 42.5),          # pack, post, bracket, lever
                (40, 60, 34.6, 80, 96, 40.0)],           # slide + hook reaching the tail striker
    "keylock": [(40, 105, 4.5, 103.5, 145, 21.8),        # lock body, rotor, bolt, guide (under the bracket)
                (52, 113, 4.5, 76, 137, 42.5),           # key and cap in / on the post
                (CX - 14, CY - 14, 41.0, CX + 14, CY + 21, 42.5)],   # cap swung aside
    "reels": [(34, 190, 12, 131, 234.5, 42.5),           # reels, axle, bar, detents, bearing blocks
              (126, 196, 26, 152, 212, 40)],             # door pawl through the partition window
    "meridian": [(99, 76, 17, 122, 182, 42.5),           # carriage, knob, keel, latch plate, detent
                 (28, 140, 5, 118, 182, 17),             # rock shaft and arms
                 (28, 140, 5, 34.6, 147, 31),            # left arm upstand and tooth
                 (107, 137, 5, 117, 146, 26),            # right arm post
                 (122, 82, 26, 125, 136, 40),            # screw flanges for the latch-plate frame, between the
                 (122, 144, 26, 125, 182, 40),           #   shell's bosses at (125.8, 77.3 / 140 / 186)
                 (34.6, 169, 4, 42, 182.2, 17)],         # left saddle, standing on the tray floor (stops short of the shell's boss at (40, 186))
    "compartments": [(5.5, 73.5, 4, 25.5, 237, 38.5),    # spine drawer channel (+ pin corridor)
                     (27.5, 138, 27, 33, 237, 33),
                     (5.5, 3, 4, 154.5, 73.5, 40),       # tail zone
                     (74, 73.5, 4, 86, 105, 16),         # tail spring tube
                     (130.5, 98, 4, 157, 212, 40)],      # door cavity and door
}
