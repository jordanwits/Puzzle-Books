"""Compartments: the three hidden compartments of *The Missing Professor*, their pop springs,
striker pins and runners, and the objects the player finds inside them.

    tail drawer   node tail_drawer   (P2 reveal)  sealed letter, rolled star chart, cipher disc
    fore-edge door node comp_door    (P4 reveal)  brass key, folded note
    spine drawer  node spine_drawer  (P6 reveal)  Society medallion, rolled final letter

Everything is modelled in world coordinates, rest pose (all compartments shut). See the notes in
build() for where this module departs from layout.py and why.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from build123d import Axis, Compound, Plane, Polygon, Pos, Sphere, extrude  # noqa: E402

import kit  # noqa: E402
import layout as L  # noqa: E402
from kit import Label, Module, Node, Part, box, cyl  # noqa: E402

C = L.C
CL = L.CLEAR            # 0.25 general gap (vertical gaps, fixed gaps)
CLL = L.CLEAR_LONG      # 0.15 side clearance for the long sliders (both drawers)
CR = L.CLEAR_ROT        # 0.20 rotating clearance per side

# ============================================================================ tail drawer
TD = L.TAIL_DRAWER                       # x 10..150, y 3..71, z 4.25..34.25
TD_FRONT_Y1 = 5.5                        # front panel Y 3..5.5 = thickness of the tail wall
TD_FRONT_Z1 = L.Z_FACE0 - CL             # front panel runs up to the face plate seam (see notes)
TD_SIDE_T = 2.4                          # side walls carry the runner groove and the detent track
TD_REAR_T = 1.6
TD_FLOOR_T = 1.2
TD_FLOOR = TD["z0"] + TD_FLOOR_T         # 5.45, top of the drawer floor
TD_CX = (TD["x0"] + TD["x1"]) / 2        # 80, the drawer's centre line
TS = L.TAIL_STRIKER                      # x 60, y 69, z 34.25..38.5
TS_PRESS = 6.0                           # length of the striker pressed into the drawer
TS_BOSS = (56.0, 66.2, 64.0, TD["y1"] + 0.3)   # x0, y0, x1, y1 of the pillar holding the striker
# runners: fixed rail with a tongue in a groove in each drawer side
RAIL_Z = (14.0, 30.0)
TONGUE_Z = (17.75, 20.25)
GROOVE_Z = (17.5, 20.5)
TONGUE_Y0 = 6.0                          # front end of the tongue = closed stop of the drawer
# soft stop: steel ball in the rail, riding in a track in the drawer side that ends in a ramp
BALL_D = 3.0
BALL_Y, BALL_Z = 8.0, 26.0
BALL_PROUD = 0.8                         # ball stands 0.8 proud of the rail face
TRACK_DEPTH = 0.75
TRACK_Z = (24.5, 27.5)
SOFT_STOP = 60.0                         # drawer travel at which the ball meets the ramp
# pop spring (layout.TAIL_SPRING): rectangular tube on the floor, telescoping plunger, spring inside it
TP = L.TAIL_SPRING                       # x 80, z 10, y_fixed 104, y_drawer 71, stroke 22
TUBE = dict(x0=75.0, x1=85.0, y0=L.TAILZONE_WALL_Y1, y1=TP["y_fixed"], z0=L.Z_FLOOR, z1=15.5)
BORE = dict(x0=76.2, x1=83.8, z0=5.7, z1=14.3, y0=75.0, y1=102.5)      # 1.2 walls, 1.5 rear cap
LIP_Z = (6.55, 13.45)                    # front lip: two 0.85 ledges top and bottom
PL_BODY = dict(x0=76.45, x1=83.55, z0=6.8, z1=13.2)
PL_FLANGE_Z = (5.95, 14.05)
PL_FLANGE_L = 2.5
PL_REST_Y0 = TP["y_drawer"]              # plunger nose on the drawer's rear face
PL_REST_FL0 = BORE["y0"] + TP["stroke"]  # 97.0: flange front at rest; it meets the lip after 22 mm
PL_REST_Y1 = PL_REST_FL0 + PL_FLANGE_L   # 99.5
PL_POCKET_D = 4.0                        # spring pocket inside the plunger
PL_NOSE_T = 2.0

# ============================================================================ spine drawer
SD = L.SPINE_DRAWER                      # x 5.65..25.35, y 87..237, z 4.25..38.25
SD_T = 1.2
SD_FRONT_Y0 = L.IN_Y1                    # 234.5: front panel is the head wall's thickness
SD_FRONT_X1 = 31.75                      # panel widened to cover the striker's exit (see notes)
SD_FLOOR = SD["z0"] + SD_T               # 5.45
SS = L.SPINE_STRIKER                     # y 140, z 30, x 25.35..31.5
SS_PRESS = 3.75
SP = L.SPINE_SPRING                      # x 15.5, z 21, y_fixed 75, y_drawer 87, stroke 25
CUP_BORE, CUP_OD, CUP_Y1 = 7.2, 9.6, 101.0     # spring cup moulded into the drawer's rear wall
GUIDE_Y1 = 99.0
SEAT = (9.5, L.TAILZONE_WALL_Y1, L.Z_FLOOR, 21.5, SP["y_fixed"], 27.0)
# medallion and its cradle
MED_D, MED_T = 30.0, 4.0
MED_Y = 216.0
CRADLE_R = MED_D / 2 + CL                # arc the medallion rests in
CRADLE_ZC = SD_FLOOR + 0.8 + CRADLE_R    # arc centre: 0.8 of cradle under the medallion
MED_ZC = CRADLE_ZC - CL                  # medallion rests on the bottom of the arc
CRADLE_Z1 = 14.0

# ============================================================================ fore-edge door
DR = L.DOOR                              # x 154.5..157, y 100..210, z 5..37 (the wall opening)
HINGE = (155.0, L.DOOR_HINGE["y"])       # moved 0.75 inboard of layout (see notes)
HINGE_PIN_D = 2.0
BARREL_R = HINGE_PIN_D / 2 + CR + 1.2    # 2.4
DOOR_Z = (DR["z0"], DR["z1"])          # layout.DOOR is the door; the shell cuts the opening 0.25 larger all round
DOOR_Y1 = DR["y1"]
DS = L.DOOR_STRIKER                      # x 146, y 204, z 31..37
DS_PRESS = 4.0
TAB = (143.5, 200.0, 26.0, DR["x0"], 208.0, DS["z0"])
DOOR_SWING = 100.0
# pop plunger, axis X, pushing the door's inner face near its free end
DP_Y, DP_Z = 203.5, 8.5
DP_HOUSING = (141.0, DP_Y - 4.2, L.Z_FLOOR, DR["x0"] - CL, DP_Y + 4.2, 13.0)
DP_BORE_D, DP_BORE_X0, DP_LIP_X0 = 6.0, 142.2, 153.05
DP_LIP_D = 4.0
DP_FL_D, DP_FL_L, DP_ROD_D = 5.5, 1.5, 3.5
DP_STROKE = 3.0
DP_FL_X0 = DP_LIP_X0 - DP_STROKE - DP_FL_L     # 148.55 at rest

VIS_TAIL = {"var": "tail_taken", "eq": 0}
VIS_DOOR = {"var": "door_taken", "eq": 0}
VIS_SPINE = {"var": "spine_taken", "eq": 0}


# ============================================================================ helpers
def _one(x):
    """A boolean result as one shape (build123d may hand back a ShapeList)."""
    if isinstance(x, (list, tuple)):
        return x[0] if len(x) == 1 else Compound(list(x))
    return x


def _prism(pts, z0, z1):
    """Vertical prism from a polygon in XY (world coordinates)."""
    area2 = sum(pts[i - 1][0] * pts[i][1] - pts[i][0] * pts[i - 1][1] for i in range(len(pts)))
    if area2 < 0:                                   # clockwise outline would extrude downward
        pts = list(reversed(pts))
    return Pos(0, 0, z0) * extrude(Polygon(*pts, align=None), amount=z1 - z0)


def _star(cx, cy, radii, z0, z1, rot=0.0):
    n = len(radii)
    pts = [(cx + r * math.sin(math.radians(rot + 360 * i / n)), cy + r * math.cos(math.radians(rot + 360 * i / n)))
           for i, r in enumerate(radii)]
    return _prism(pts, z0, z1)


def _ring(axis_pts, od, id_):
    o = cyl(axis_pts[0], axis_pts[1], od)
    return o.cut(cyl(axis_pts[0], axis_pts[1], id_)) if id_ > 0 else o


# ============================================================================ tail drawer
def _tail_side_cuts():
    """Runner groove, detent track, ramp and rear lead-in on the -X side wall (mirrored for +X)."""
    x0 = TD["x0"]
    g = box(x0 - 0.1, TONGUE_Y0, GROOVE_Z[0], x0 + 1.0, TD["y1"] + 0.1, GROOVE_Z[1])
    foot = math.sqrt((BALL_D / 2) ** 2 - (x0 - (_ball_cx()))**2)      # ball footprint radius at the wall face
    t0 = BALL_Y - foot - 0.4
    r0 = BALL_Y + SOFT_STOP + foot
    r1 = r0 + 1.5
    track = box(x0 - 0.1, t0, TRACK_Z[0], x0 + TRACK_DEPTH, r0, TRACK_Z[1])
    ramp = _prism([(x0 - 0.1, r0), (x0 + TRACK_DEPTH, r0), (x0 - 0.1, r1 + 0.1 * 1.5 / TRACK_DEPTH)], *TRACK_Z)
    lead = _prism([(x0 - 0.1, TD["y1"] - 0.8), (x0 - 0.1, TD["y1"] + 0.1), (x0 + 0.9, TD["y1"] + 0.1)],
                  TD["z0"] - 0.1, TD["z1"] + 0.1)
    return g.fuse(track).fuse(ramp).fuse(lead)


def _ball_cx():
    return TD["x0"] - CL + BALL_PROUD - BALL_D / 2       # 9.05 for the -X rail


def tail_drawer_shape():
    x0, x1, y1 = TD["x0"], TD["x1"], TD["y1"]
    s = box(x0, TD_FRONT_Y1, TD["z0"], x1, y1, TD["z1"])
    s = s.fuse(box(x0, TD["y0"], TD["z0"], x1, TD_FRONT_Y1, TD_FRONT_Z1))           # front panel
    s = s.cut(box(x0 + TD_SIDE_T, TD_FRONT_Y1, TD_FLOOR, x1 - TD_SIDE_T, y1 - TD_REAR_T, TD["z1"] + 1))
    bx0, by0, bx1, by1 = TS_BOSS
    s = s.fuse(box(bx0, by0, TD_FLOOR - 0.01, bx1, by1, TD["z1"]))                   # striker pillar
    s = s.cut(cyl((TS["x"], TS["y"], TS["z0"] - TS_PRESS), (TS["x"], TS["y"], TS["z0"] + 0.1), TS["d"]))
    side = _tail_side_cuts()
    s = s.cut(side).cut(side.mirror(Plane.YZ.offset(TD_CX)))
    return s


def tail_rail_shape(right=False):
    xr = TD["x0"] - CLL                                      # rail face 9.85 (guiding face)
    r = box(L.IN_X0, L.IN_Y0, RAIL_Z[0], xr, L.TAILZONE_WALL_Y0, RAIL_Z[1])
    r = r.fuse(box(xr - 0.01, TONGUE_Y0, TONGUE_Z[0], TD["x0"] + 1.0 - CL, L.TAILZONE_WALL_Y0, TONGUE_Z[1]))
    cx = _ball_cx()
    pocket = cyl((L.IN_X0 - 0.1, BALL_Y, BALL_Z), (cx, BALL_Y, BALL_Z), BALL_D + 0.2)
    pocket = pocket.fuse(Pos(cx, BALL_Y, BALL_Z) * Sphere((BALL_D + 0.2) / 2))
    r = r.cut(pocket)
    return r.mirror(Plane.YZ.offset(TD_CX)) if right else r


def tail_ball(right=False):
    b = Pos(_ball_cx(), BALL_Y, BALL_Z) * Sphere(BALL_D / 2)
    return b.mirror(Plane.YZ.offset(TD_CX)) if right else b


def tail_ball_spring(right=False):
    cx = _ball_cx()
    s = kit.spring((L.IN_X0, BALL_Y, BALL_Z), (cx - BALL_D / 2 + 0.05, BALL_Y, BALL_Z), 2.8, wire=0.25, coils=3)
    return s.mirror(Plane.YZ.offset(TD_CX)) if right else s


def tail_striker():
    return cyl((TS["x"], TS["y"], TS["z0"] - TS_PRESS), (TS["x"], TS["y"], TS["z1"]), TS["d"])


def tail_tube_shape():
    t = box(TUBE["x0"], TUBE["y0"], TUBE["z0"], TUBE["x1"], TUBE["y1"], TUBE["z1"])
    t = t.cut(box(BORE["x0"], BORE["y0"], BORE["z0"], BORE["x1"], BORE["y1"], BORE["z1"]))
    t = t.cut(box(BORE["x0"], TUBE["y0"] - 0.1, LIP_Z[0], BORE["x1"], BORE["y0"] + 0.01, LIP_Z[1]))
    return t


def tail_plunger_shape(ext=0.0):
    b, y0 = PL_BODY, PL_REST_Y0 - ext
    p = box(b["x0"], y0, b["z0"], b["x1"], PL_REST_FL0 - ext + 0.01, b["z1"])
    p = p.fuse(box(b["x0"], PL_REST_FL0 - ext, PL_FLANGE_Z[0], b["x1"], PL_REST_Y1 - ext, PL_FLANGE_Z[1]))
    p = p.cut(cyl((TP["x"], y0 + PL_NOSE_T, TP["z"]), (TP["x"], PL_REST_Y1 - ext + 0.1, TP["z"]), PL_POCKET_D))
    return p


def tail_spring_shape():
    return kit.spring((TP["x"], BORE["y1"], TP["z"]), (TP["x"], PL_REST_Y0 + PL_NOSE_T, TP["z"]), 3.6, wire=0.5, coils=10)


# ============================================================================ spine drawer
def spine_drawer_shape():
    s = box(SD["x0"], SD["y0"], SD["z0"], SD["x1"], SD_FRONT_Y0, SD["z1"])
    s = s.fuse(box(SD["x0"], SD_FRONT_Y0, SD["z0"], SD_FRONT_X1, SD["y1"], SD["z1"]))      # front panel
    s = s.cut(box(SD["x0"] + SD_T, SD["y0"] + SD_T, SD_FLOOR, SD["x1"] - SD_T, SD_FRONT_Y0, SD["z1"] + 1))
    # spring cup on the rear wall, with a rib down to the floor
    a, b = (SP["x"], SD["y0"] + 0.5, SP["z"]), (SP["x"], CUP_Y1 + SD_T, SP["z"])
    s = s.fuse(cyl(a, b, CUP_OD)).fuse(box(SP["x"] - 0.6, SD["y0"] + 0.5, SD_FLOOR - 0.01, SP["x"] + 0.6, CUP_Y1 + SD_T, SP["z"]))
    s = s.cut(cyl((SP["x"], SD["y0"] - 0.1, SP["z"]), (SP["x"], CUP_Y1, SP["z"]), CUP_BORE))
    # striker boss on the inside of the +X wall
    xw = SD["x1"] - SD_T
    s = s.fuse(cyl((SS["x0"] - SS_PRESS - 0.5, SS["y"], SS["z"]), (xw + 0.01, SS["y"], SS["z"]), 7.0))
    s = s.cut(cyl((SS["x0"] - SS_PRESS, SS["y"], SS["z"]), (SS["x0"] + 0.1, SS["y"], SS["z"]), SS["d"]))
    # medallion cradle: block with a slot whose floor is an arc, so the medallion stands and cannot roll
    half = math.sqrt(CRADLE_R ** 2 - (CRADLE_ZC - CRADLE_Z1) ** 2) + 1.2
    cr = box(SD["x0"] + SD_T - 0.01, MED_Y - half, SD_FLOOR - 0.01, SD["x1"] - SD_T + 0.01, MED_Y + half, CRADLE_Z1)
    slot = box(SP["x"] - MED_T / 2 - CL, MED_Y - half - 1, SD_FLOOR + 0.8, SP["x"] + MED_T / 2 + CL, MED_Y + half + 1, CRADLE_Z1 + 1)
    slot = _one(slot.intersect(cyl((SP["x"] - 5, MED_Y, CRADLE_ZC), (SP["x"] + 5, MED_Y, CRADLE_ZC), 2 * CRADLE_R)))
    s = s.fuse(cr.cut(slot))
    return s


def spine_striker():
    return cyl((SS["x0"] - SS_PRESS, SS["y"], SS["z"]), (SS["x1"], SS["y"], SS["z"]), SS["d"])


def spine_seat_shape():
    s = box(*SEAT)
    s = s.fuse(cyl((SP["x"], SP["y_fixed"] - 0.01, SP["z"]), (SP["x"], SP["y_fixed"] + 3.0, SP["z"]), 4.6))
    return s.cut(cyl((SP["x"], SEAT[1] - 0.1, SP["z"]), (SP["x"], SP["y_fixed"] + 3.1, SP["z"]), 3.0))


def spine_guide():
    return cyl((SP["x"], SEAT[1], SP["z"]), (SP["x"], GUIDE_Y1, SP["z"]), 3.0)


def spine_spring_shape():
    return kit.spring((SP["x"], SP["y_fixed"], SP["z"]), (SP["x"], CUP_Y1, SP["z"]), 6.4, wire=0.6, coils=10)


# ============================================================================ door
def door_shape():
    hx, hy = HINGE
    z0, z1 = DOOR_Z
    d = box(DR["x0"], hy, z0, DR["x1"], DOOR_Y1, z1)
    barrel = _one(cyl((hx, hy, z0), (hx, hy, z1), 2 * BARREL_R).intersect(box(hx - 5, hy - 5, z0, DR["x1"], hy + 5, z1)))
    d = d.fuse(barrel)
    d = d.fuse(box(*TAB))
    d = d.cut(cyl((hx, hy, z0 - 1), (hx, hy, z1 + 1), HINGE_PIN_D + 2 * CR))
    d = d.cut(cyl((DS["x"], DS["y"], DS["z0"] - DS_PRESS), (DS["x"], DS["y"], DS["z0"] + 0.1), DS["d"]))
    return d


def door_striker():
    return cyl((DS["x"], DS["y"], DS["z0"] - DS_PRESS), (DS["x"], DS["y"], DS["z1"]), DS["d"])


def hinge_pin():
    return cyl((HINGE[0], HINGE[1], L.Z_FLOOR), (HINGE[0], HINGE[1], L.Z_FACE0), HINGE_PIN_D)


def hinge_pads():
    hx, hy = HINGE
    hole = cyl((hx, hy, 0), (hx, hy, 45), HINGE_PIN_D)
    top = box(hx - 3.0, DR["y0"], DR["z1"] + CL, DR["x0"], hy + 2.0, L.Z_FACE0).cut(hole)
    bot = box(hx - 3.0, DR["y0"], L.Z_FLOOR, DR["x0"], hy + 2.0, DR["z0"] - CL).cut(hole)
    return top, bot


def door_relief(step=2.5):
    """The volume the door's hinge end sweeps through 0..100 degrees, grown by the sliding clearance,
    clipped to where the fixed wall and end wall are. Subtracted from the tray."""
    hx, hy = HINGE
    z0, z1 = DR["z0"] - CL, DR["z1"] + CL
    chunk = box(DR["x0"] - CL, hy, z0, DR["x1"] + CL, hy + 8.0, z1)
    chunk = chunk.fuse(cyl((hx, hy, z0), (hx, hy, z1), 2 * (BARREL_R + CL)))
    ax = Axis((hx, hy, 0), (0, 0, -1))
    sw = chunk
    n = int(round(DOOR_SWING / step))
    for i in range(1, n + 1):
        sw = sw.fuse(chunk.rotate(ax, i * step))
    return _one(sw.intersect(box(hx - 6, DR["y0"] - 6, z0, DR["x1"] + 0.1, DR["y0"] + 0.01, z1)))


def door_housing_shape():
    h = box(*DP_HOUSING)
    h = h.cut(cyl((DP_BORE_X0, DP_Y, DP_Z), (DP_LIP_X0, DP_Y, DP_Z), DP_BORE_D))
    return h.cut(cyl((DP_LIP_X0 - 0.1, DP_Y, DP_Z), (DP_HOUSING[3] + 0.1, DP_Y, DP_Z), DP_LIP_D))


def door_plunger_shape(ext=0.0):
    f0 = DP_FL_X0 + ext
    p = cyl((f0, DP_Y, DP_Z), (f0 + DP_FL_L, DP_Y, DP_Z), DP_FL_D)
    return p.fuse(cyl((f0 + DP_FL_L - 0.01, DP_Y, DP_Z), (DR["x0"] + ext, DP_Y, DP_Z), DP_ROD_D))


def door_spring_shape():
    return kit.spring((DP_BORE_X0, DP_Y, DP_Z), (DP_FL_X0, DP_Y, DP_Z), 5.4, wire=0.4, coils=5)


# ============================================================================ objects
DISC_C = (42.0, 35.0)


def disc_parts():
    cx, cy = DISC_C
    z0 = TD_FLOOR
    zb = z0 + 2.4                     # base disc top
    zi = zb + 2.0                     # inner disc top
    base = cyl((cx, cy, z0), (cx, cy, zb), 56.0)
    base = base.cut(_ring(((cx, cy, zb - 0.3), (cx, cy, zb + 0.1)), 55.0, 41.0))      # paper-ring recess
    post = cyl((cx, cy, zb - 0.01), (cx, cy, zi + 1.0), 6.0).fuse(cyl((cx, cy, zi + 0.2), (cx, cy, zi + 1.0), 8.0))
    post = post.cut(box(cx - 0.5, cy - 5, zb + 0.5, cx + 0.5, cy + 5, zi + 1.1))            # snap split
    base = base.fuse(post)
    inner = cyl((cx, cy, zb), (cx, cy, zi), 40.0).cut(cyl((cx, cy, zb - 1), (cx, cy, zi + 1), 6.0 + 2 * CR))
    inner = inner.cut(_ring(((cx, cy, zi - 0.3), (cx, cy, zi + 0.1)), 39.0, 24.0))
    inner = inner.fuse(box(cx - 0.8, cy + 19.0, zi - 0.01, cx + 0.8, cy + 20.0, zi + 0.4))  # index nib
    p_out = _ring(((cx, cy, zb - 0.3), (cx, cy, zb - 0.05)), 55.0, 41.0)
    p_in = _ring(((cx, cy, zi - 0.3), (cx, cy, zi - 0.05)), 39.0, 24.0)
    return base, inner, p_out, p_in


def letter_parts():
    x0, y0, x1, y1, t = 74.0, 8.0, 146.0, 47.0, 1.4
    sheet = box(x0, y0, TD_FLOOR, x1, y1, TD_FLOOR + t)
    sheet = sheet.cut(box(x0 - 1, (y0 + y1) / 2 - 0.2, TD_FLOOR + t - 0.15, x1 + 1, (y0 + y1) / 2 + 0.2, TD_FLOOR + t + 1))  # fold
    sx, sy = 110.0, 31.5
    seal = cyl((sx, sy, TD_FLOOR + t), (sx, sy, TD_FLOOR + t + 1.8), 16.0)
    seal = seal.cut(_star(sx, sy, [5.0, 2.0] * 4, TD_FLOOR + t + 1.5, TD_FLOOR + t + 2.0))
    return sheet, seal


def chart_parts():
    y, z, d = 58.0, TD_FLOOR + 9.3, 18.0
    roll = _ring(((74.0, y, z), (146.0, y, z)), d, 10.0)
    tie = _ring(((108.0, y, z), (112.0, y, z)), d + 0.6, d)
    return roll, tie


def key_shape():
    bx, by = 142.0, 119.0
    z0, z1 = L.Z_FLOOR, L.Z_FLOOR + 4.0
    bow = _star(bx, by, [11.0, 4.2, 7.5, 4.2] * 4, z0, z1).cut(cyl((bx, by, z0 - 1), (bx, by, z1 + 1), 4.0))
    shank = box(bx - 2.0, by + 9.0, z0, bx + 2.0, by + 49.0, z1)
    bit = box(bx + 1.99, by + 39.0, z0, bx + 7.0, by + 45.0, z1)
    bit = bit.cut(box(bx + 4.0, by + 41.5, z0 - 0.1, bx + 7.1, by + 42.5, z1 + 0.1))     # ward cut
    return bow.fuse(shank).fuse(bit)


def note_shape():
    n = box(134.0, 172.0, L.Z_FLOOR, 150.0, 196.0, L.Z_FLOOR + 1.0)
    return n.cut(box(133, 183.8, L.Z_FLOOR + 0.85, 151, 184.2, L.Z_FLOOR + 2))


def medallion_shape():
    x0, x1 = SP["x"] - MED_T / 2, SP["x"] + MED_T / 2
    m = cyl((x0, MED_Y, MED_ZC), (x1, MED_Y, MED_ZC), MED_D)
    for xa, xb in ((x0 - 0.1, x0 + 0.4), (x1 - 0.4, x1 + 0.1)):
        m = m.cut(_ring(((xa, MED_Y, MED_ZC), (xb, MED_Y, MED_ZC)), 25.0, 9.0))
    return m


def final_letter_parts():
    y0, y1, d = 106.0, 196.0, 12.0
    z = SD_FLOOR + d / 2 + 0.3
    roll = _ring(((SP["x"], y0, z), (SP["x"], y1, z)), d, 7.0)
    tie = _ring(((SP["x"], 149.0, z), (SP["x"], 153.0, z)), d + 0.6, d)
    return roll, tie


# ============================================================================ tray cuts (requests to the shell)
def tray_cuts():
    hx, hy = HINGE
    return [
        box(TD["x0"] - CLL, L.TRAY_Y0 - 0.1, L.Z_FLOOR, TD["x1"] + CLL, L.IN_Y0 + 0.1, L.Z_FACE0),            # tail opening
        box(BORE["x0"], L.TAILZONE_WALL_Y0 - 0.1, LIP_Z[0], BORE["x1"], L.TAILZONE_WALL_Y1 + 0.1, LIP_Z[1]),  # plunger hole
        box(L.IN_X0, L.IN_Y1 - 0.1, L.Z_FLOOR, SD_FRONT_X1 + CLL, L.TRAY_Y1 + 0.1, SD["z1"] + CL),          # head opening
        box(L.SPINE_PART_X0 - 0.1, SS["y"] - 2.0, SS["z"] - 2.0, L.SPINE_PART_X1 + 0.1, L.IN_Y1 + 0.1, SS["z"] + 2.0),  # slot
        door_relief(),
        cyl((hx, hy, L.Z_FLOOR), (hx, hy, L.Z_FACE0), HINGE_PIN_D),                                       # pin holes
    ]


# ============================================================================ nodes
DOOR_NODE = Node("comp_door", None, "revolute", (HINGE[0], HINGE[1], 0.0), (0, 0, -1), "door")
_tl = PL_REST_Y1 - PL_REST_Y0
_ts = BORE["y1"] - (PL_REST_Y0 + PL_NOSE_T)
_sl = CUP_Y1 - SP["y_fixed"]
_dl = DR["x0"] - DP_FL_X0
_dsl = DP_FL_X0 - DP_BORE_X0
DP_FULL_DEG = 2.0       # the door has moved more than 3 mm at the plunger by 2 degrees
NODES = [
    DOOR_NODE,
    Node("comp_tail_plunger", None, "stretch", (TP["x"], PL_REST_Y1, TP["z"]), (0, 1, 0), "tail_drawer",
         1.0 / _tl, 0.0, TP["stroke"]),
    Node("comp_tail_spring", None, "stretch", (TP["x"], BORE["y1"], TP["z"]), (0, 1, 0), "tail_drawer",
         1.0 / _ts, 0.0, TP["stroke"]),
    Node("comp_spine_spring", None, "stretch", (SP["x"], SP["y_fixed"], SP["z"]), (0, 1, 0), "spine_drawer",
         1.0 / _sl, 0.0, SP["stroke"]),
    Node("comp_door_plunger", None, "stretch", (DP_FL_X0, DP_Y, DP_Z), (1, 0, 0), "door",
         DP_STROKE / _dl / DP_FULL_DEG, 0.0, DP_FULL_DEG),
    Node("comp_door_spring", None, "stretch", (DP_BORE_X0, DP_Y, DP_Z), (1, 0, 0), "door",
         DP_STROKE / _dsl / DP_FULL_DEG, 0.0, DP_FULL_DEG),
]


# ============================================================================ build
NOTES = [
    "FLAW: layout puts the door hinge (DOOR_HINGE x 155.75) on the centre of a 2.5 mm wall, so a Ø3 pin would stand 0.25 mm proud of the fore edge and the door could not wrap any material round it. "
    "FIX: the hinge axis is at x 155.0 with a Ø2 steel pin (Ø2.4 bore, 0.8 mm skin to the page edge, Ø4.8 barrel bulging into the cavity); the door rides on its own node comp_door about that axis, and node `door` is unused.",
    "REQUEST: layout should move DOOR_HINGE to x 155.0 and call it a Ø2 pin, so node `door` matches comp_door; nothing else changes (the door striker stays at x 146, y 204).",
    "FLAW: an outward door hinged inside the wall thickness sweeps its hinge end back through the fixed wall past 90 degrees, so a plain rounded end cannot open 100 degrees. "
    "FIX: the swept volume of the door's hinge end (plus 0.25 clearance) is cut from the fore wall's end and the cavity end wall (tray_cuts), which leaves a gap at the fore edge next to the hinge (see selftest for its size).",
    "DEVIATION: the hinge pin is pressed into the wall strips above (Z 37.25..40) and below (Z 4..4.75) the door opening plus two small glued pads (pin Z 4..40, captive between floor and face plate), not into the floor, to stay inside the envelope.",
    "DEVIATION: the tail drawer's front panel runs up to Z 39.75 (the tub stops at 34.25 as layout says) and the tail wall is open to the face plate, because the tail striker stands to Z 38.5 and would otherwise hit the wall above a 34.5 opening; the seam then sits on the tray/face-plate joint.",
    "DEVIATION: the spine drawer's front panel is widened to x 31.75 so the striker leaves through the panel's own opening instead of a visible notch in the head page edge.",
    "DEVIATION: the tail striker's pillar stands 0.3 mm proud of the drawer's rear face (y 71.3), because the pin at y 69 leaves only 0.5 mm of skin behind it at y 71.",
    "DEVIATION: plungers ride on clamped stretch nodes (the only clamped motion kit offers); the hidden part inside each tube stretches, the visible nose moves exactly with the compartment for the spring's stroke and then stops. Collision checks see them at rest; selftest checks them extended.",
    "REQUEST: shell, apply Module.tray_cuts: tail opening X 9.85..150.15 Z 4..40, plunger hole in the tail-zone wall, head opening X 5.5..32 Z 4..38.5, striker slot in the spine partition Y 138..234.5 Z 28..32, hinge relief, hinge-pin holes.",
    "The soft stop of the tail drawer is a Ø3 steel ball in each rail riding in a track in the drawer side; the track ends in a 27-degree ramp just past 60 mm, so the drawer stops at 60 and pulls free with a firmer tug.",
    "The spine drawer has no runners of its own: the channel walls (tray side wall and partition) guide it with 0.25 clearance each side.",
]


def build() -> Module:
    P = []
    # -------- tail drawer
    P.append(Part("comp_tail_drawer", tail_drawer_shape(), node="tail_drawer", color=C["page"], name="Tail drawer",
                  material="PLA matte, page cream", tol=0.15, ang=0.5))
    P.append(Part("comp_tail_striker", tail_striker(), node="tail_drawer", color=C["steel"], name="Tail drawer striker pin",
                  material="steel Ø3", role="hardware", metal=True, touches=("comp_tail_drawer",)))
    for side, right in (("l", False), ("r", True)):
        P.append(Part(f"comp_tail_rail_{side}", tail_rail_shape(right), color=C["petg"], name=f"Tail drawer runner ({'fore-edge' if right else 'spine'} side)",
                      material="PETG"))
        P.append(Part(f"comp_tail_ball_{side}", tail_ball(right), color=C["steel"], name="Soft-stop ball", material="steel ball Ø3",
                      role="hardware", metal=True))
        P.append(Part(f"comp_tail_ball_spring_{side}", tail_ball_spring(right), color=C["steel"], name="Soft-stop spring",
                      material="steel spring", role="spring", metal=True, check=False, tol=0.2, ang=0.8))
    P.append(Part("comp_tail_tube", tail_tube_shape(), color=C["petg"], name="Tail drawer spring tube", material="PETG"))
    P.append(Part("comp_tail_plunger", tail_plunger_shape(), node="comp_tail_plunger", color=C["petg"],
                  name="Tail drawer plunger", material="PETG"))
    P.append(Part("comp_tail_spring", tail_spring_shape(), node="comp_tail_spring", color=C["steel"], name="Tail drawer pop spring",
                  material="steel spring", role="spring", metal=True, check=False, tol=0.2, ang=0.8))
    # -------- spine drawer
    P.append(Part("comp_spine_drawer", spine_drawer_shape(), node="spine_drawer", color=C["page"], name="Spine drawer",
                  material="PLA matte, page cream", tol=0.15, ang=0.5))
    P.append(Part("comp_spine_striker", spine_striker(), node="spine_drawer", color=C["steel"], name="Spine drawer striker pin",
                  material="steel Ø3", role="hardware", metal=True, touches=("comp_spine_drawer",)))
    P.append(Part("comp_spine_seat", spine_seat_shape(), color=C["petg"], name="Spine spring seat", material="PETG"))
    P.append(Part("comp_spine_guide", spine_guide(), color=C["steel"], name="Spine spring guide pin", material="steel Ø3",
                  role="hardware", metal=True, touches=("comp_spine_seat",)))
    P.append(Part("comp_spine_spring", spine_spring_shape(), node="comp_spine_spring", color=C["steel"], name="Spine drawer pop spring",
                  material="steel spring", role="spring", metal=True, check=False, tol=0.2, ang=0.8))
    # -------- door
    P.append(Part("comp_door", door_shape(), node="comp_door", color=C["page"], name="Fore-edge door", material="PLA matte, page cream",
                  tol=0.15, ang=0.5))
    P.append(Part("comp_door_striker", door_striker(), node="comp_door", color=C["steel"], name="Door striker pin",
                  material="steel Ø3", role="hardware", metal=True, touches=("comp_door",)))
    top, bot = hinge_pads()
    P.append(Part("comp_hinge_pin", hinge_pin(), color=C["steel"], name="Door hinge pin", material="steel Ø2", role="hardware",
                  metal=True, touches=("comp_hinge_pad_top", "comp_hinge_pad_bot")))
    P.append(Part("comp_hinge_pad_top", top, color=C["petg"], name="Hinge pad (top)", material="PETG"))
    P.append(Part("comp_hinge_pad_bot", bot, color=C["petg"], name="Hinge pad (bottom)", material="PETG"))
    P.append(Part("comp_door_housing", door_housing_shape(), color=C["petg"], name="Door pop plunger housing", material="PETG"))
    P.append(Part("comp_door_plunger", door_plunger_shape(), node="comp_door_plunger", color=C["petg"], name="Door pop plunger",
                  material="PETG"))
    P.append(Part("comp_door_spring", door_spring_shape(), node="comp_door_spring", color=C["steel"], name="Door pop spring",
                  material="steel spring", role="spring", metal=True, check=False, tol=0.2, ang=0.8))
    # -------- objects: tail drawer
    base, inner, p_out, p_in = disc_parts()
    P.append(Part("comp_obj_disc_outer", base, node="tail_drawer", color=C["bronze"], name="Cipher disc, outer ring",
                  material="PLA silk bronze", role="object", metal=True, visible_if=VIS_TAIL))
    P.append(Part("comp_obj_disc_inner", inner, node="tail_drawer", color=C["bronze_lt"], name="Cipher disc, inner disc",
                  material="PLA silk bronze", role="object", metal=True, visible_if=VIS_TAIL, touches=("comp_obj_disc_outer",)))
    P.append(Part("comp_obj_disc_paper_outer", p_out, node="tail_drawer", color=C["paper"], name="Cipher disc, outer alphabet ring",
                  material="paper", role="paper", visible_if=VIS_TAIL, touches=("comp_obj_disc_outer",)))
    P.append(Part("comp_obj_disc_paper_inner", p_in, node="tail_drawer", color=C["paper"], name="Cipher disc, inner alphabet ring",
                  material="paper", role="paper", visible_if=VIS_TAIL, touches=("comp_obj_disc_inner",)))
    sheet, seal = letter_parts()
    P.append(Part("comp_obj_letter", sheet, node="tail_drawer", color=C["paper"], name="Sealed letter", material="paper, folded",
                  role="paper", visible_if=VIS_TAIL))
    P.append(Part("comp_obj_letter_seal", seal, node="tail_drawer", color=C["wax"], name="Wax seal", material="self-adhesive wax seal",
                  role="object", visible_if=VIS_TAIL, touches=("comp_obj_letter",)))
    roll, tie = chart_parts()
    P.append(Part("comp_obj_chart", roll, node="tail_drawer", color=C["paper"], name="Star chart (rolled)", material="paper",
                  role="paper", visible_if=VIS_TAIL, touches=("comp_obj_chart_tie",)))
    P.append(Part("comp_obj_chart_tie", tie, node="tail_drawer", color=C["wax"], name="Star chart ribbon", material="ribbon",
                  role="object", visible_if=VIS_TAIL))
    # -------- objects: door
    P.append(Part("comp_obj_key", key_shape(), color=C["bronze_lt"], name="Brass key (stored)", material="PETG, brass colour",
                  role="object", metal=True, visible_if=VIS_DOOR))
    P.append(Part("comp_obj_note", note_shape(), color=C["paper"], name="Folded note", material="paper", role="paper", visible_if=VIS_DOOR))
    # -------- objects: spine drawer
    P.append(Part("comp_obj_medallion", medallion_shape(), node="spine_drawer", color=C["bronze"], name="Society medallion",
                  material="PLA silk bronze", role="object", metal=True, visible_if=VIS_SPINE))
    roll, tie = final_letter_parts()
    P.append(Part("comp_obj_final_letter", roll, node="spine_drawer", color=C["paper"], name="Final letter (rolled)", material="paper",
                  role="paper", visible_if=VIS_SPINE, touches=("comp_obj_final_letter_tie",)))
    P.append(Part("comp_obj_final_letter_tie", tie, node="spine_drawer", color=C["wax"], name="Final letter ribbon", material="ribbon",
                  role="object", visible_if=VIS_SPINE))

    labels = [
        Label("comp_note_text", "Where the needle points, the lock is kept.", (142.0, 178.0, L.Z_FLOOR + 1.01), (0, 0, 1), (-1, 0, 0),
              1.3, font="hand"),
    ]
    poses = {
        "tail_pop": {"tail_drawer": TP["stroke"]},
        "tail_out": {"tail_drawer": SOFT_STOP},
        "tail_out_taken": {"tail_drawer": SOFT_STOP, "tail_taken": 1},
        "spine_pop": {"spine_drawer": SP["stroke"]},
        "spine_half": {"spine_drawer": 90},
        "spine_out": {"spine_drawer": 150},
        "door_crack": {"door": 2},
        "door_half": {"door": 50},
        "door_open": {"door": DOOR_SWING},
        "door_open_taken": {"door": DOOR_SWING, "door_taken": 1},
        "all_open": {"tail_drawer": SOFT_STOP, "spine_drawer": 150, "door": DOOR_SWING},
    }
    return Module("compartments", parts=P, nodes=list(NODES), tray_cuts=tray_cuts(), labels=labels, poses=poses,
                  notes=list(NOTES))


# ============================================================================ selftest
def _standin(cuts=None, skip_cut=()):
    """The tray and face plate with this module's tray cuts applied: the real shell module when it exists,
    otherwise a stand-in built from layout."""
    try:
        import shell
        cl = [k for i, k in enumerate(cuts if cuts is not None else tray_cuts()) if i not in skip_cut]
        sm = shell.build(tray_cuts=cl)
        return [Part("standin_tray", next(p.shape for p in sm.parts if p.id == "shell_tray")),
                Part("standin_face", next(p.shape for p in sm.parts if p.id == "shell_face"))]
    except ImportError:
        pass
    t = box(L.TRAY_X0, L.TRAY_Y0, L.Z_SKIN, L.TRAY_X1, L.TRAY_Y1, L.Z_FACE0)
    t = t.cut(box(L.IN_X0, L.IN_Y0, L.Z_FLOOR, L.IN_X1, L.IN_Y1, L.Z_FACE0 + 1))
    t = t.fuse(box(L.IN_X0, L.TAILZONE_WALL_Y0, L.Z_FLOOR - 0.01, L.IN_X1, L.TAILZONE_WALL_Y1, L.TAILZONE_WALL_Z1))
    t = t.fuse(box(L.SPINE_PART_X0, L.TAILZONE_WALL_Y1 - 0.01, L.Z_FLOOR - 0.01, L.SPINE_PART_X1, L.IN_Y1 + 0.01, L.Z_FACE0))
    c = L.DOOR_CAV
    t = t.fuse(box(L.DOOR_PART_X0, c["y0"] - 2, L.Z_FLOOR - 0.01, L.DOOR_PART_X1, c["y1"] + 2, L.Z_FACE0))
    t = t.fuse(box(c["x0"] - 0.01, c["y0"] - 2, L.Z_FLOOR - 0.01, c["x1"] + 0.01, c["y0"], L.Z_FACE0))
    t = t.fuse(box(c["x0"] - 0.01, c["y1"], L.Z_FLOOR - 0.01, c["x1"] + 0.01, c["y1"] + 2, L.Z_FACE0))
    t = t.cut(box(DR["x0"] - 0.1, DR["y0"], DR["z0"], DR["x1"] + 0.1, DR["y1"], DR["z1"]))          # door opening
    w = L.DOOR_PAWL_WINDOW
    t = t.cut(box(w["x0"], w["y0"], w["z0"], w["x1"], w["y1"], w["z1"]))
    for i, k in enumerate(cuts if cuts is not None else tray_cuts()):
        if i not in skip_cut:
            t = t.cut(k)
    face = box(L.TRAY_X0, L.TRAY_Y0, L.Z_FACE0, L.TRAY_X1, L.TRAY_Y1, L.Z_FACE1)
    return [Part("standin_tray", t, color=C["page"], name="tray stand-in"),
            Part("standin_face", face, color=C["parchment"], name="face plate stand-in")]


def _vol(a, b):
    try:
        r = a.intersect(b)
    except Exception:
        return float("nan")
    if r is None:
        return 0.0
    return sum(x.volume for x in r) if isinstance(r, (list, tuple)) else r.volume


def selftest() -> list:
    res = []
    m = build()
    nodes = kit.all_nodes([m])
    by = {p.id: p for p in m.parts}
    cuts = m.tray_cuts
    tray = _standin(cuts)
    fixed = [p for p in m.parts if p.node == "fixed"]

    def hits(parts, state, ignore=()):
        h = kit.interference(parts, nodes, state)
        return [x for x in h if x["a"] not in ignore and x["b"] not in ignore]

    def ok(name, cond, detail):
        res.append((name, bool(cond), detail))

    # ------------------------------------------------ 1. striker and spring axes
    bb = by["comp_tail_striker"].shape.bounding_box()
    c = ((bb.min.X + bb.max.X) / 2, (bb.min.Y + bb.max.Y) / 2)
    dtop = by["comp_tail_drawer"].shape.bounding_box()
    good = (abs(c[0] - TS["x"]) < 1e-6 and abs(c[1] - TS["y"]) < 1e-6 and abs(bb.max.Z - TS["z1"]) < 1e-6
            and abs(bb.max.X - bb.min.X - TS["d"]) < 1e-6 and abs(TD["z1"] - TS["z0"]) < 1e-6 and bb.min.Z < TS["z0"])
    ok("tail striker axis", good, f"axis at x {c[0]:.3f} y {c[1]:.3f}, top z {bb.max.Z:.2f}, d {bb.max.X - bb.min.X:.2f}; "
       f"exposed from the drawer top z {TD['z1']} (pressed {TS['z0'] - bb.min.Z:.1f} mm into the pillar)")
    bb = by["comp_spine_striker"].shape.bounding_box()
    c = ((bb.min.Y + bb.max.Y) / 2, (bb.min.Z + bb.max.Z) / 2)
    good = (abs(c[0] - SS["y"]) < 1e-6 and abs(c[1] - SS["z"]) < 1e-6 and abs(bb.max.X - SS["x1"]) < 1e-6
            and abs(SD["x1"] - SS["x0"]) < 1e-6 and abs(bb.max.Z - bb.min.Z - SS["d"]) < 1e-6)
    ok("spine striker axis", good, f"axis at y {c[0]:.3f} z {c[1]:.3f}, tip x {bb.max.X:.2f}, exposed from the drawer side x {SD['x1']}")
    bb = by["comp_door_striker"].shape.bounding_box()
    c = ((bb.min.X + bb.max.X) / 2, (bb.min.Y + bb.max.Y) / 2)
    tabtop = TAB[5]
    good = (abs(c[0] - DS["x"]) < 1e-6 and abs(c[1] - DS["y"]) < 1e-6 and abs(bb.max.Z - DS["z1"]) < 1e-6
            and abs(tabtop - DS["z0"]) < 1e-6)
    ok("door striker axis", good, f"axis at x {c[0]:.3f} y {c[1]:.3f}, exposed z {tabtop}..{bb.max.Z:.2f}")
    bb = by["comp_tail_plunger"].shape.bounding_box()
    px = (bb.min.X + bb.max.X) / 2
    ok("tail drawer pushed on its centre line", abs(px - TD_CX) < 1e-6 and abs(px - TP["x"]) < 1e-6
       and abs(bb.min.Y - TD["y1"]) < 1e-6,
       f"plunger centre x {px:.3f}, drawer centre x {TD_CX}, nose at y {bb.min.Y:.2f} on the drawer's rear face y {TD['y1']}")

    # ------------------------------------------------ 2. tail drawer travel
    tail_moving = [p for p in m.parts if p.node == "tail_drawer"]
    balls = ("comp_tail_ball_l", "comp_tail_ball_r")
    bad = []
    for t in (0, 5, 11, 22, 33, 44, 55, SOFT_STOP, 64, 66, 68):
        ign = balls if SOFT_STOP < t < 65 else ()
        # the plunger follows the drawer for its stroke, then stops on its lip
        e = min(t, TP["stroke"])
        pl = Part("plunger_x", tail_plunger_shape(e))
        h = hits(tray + [p for p in fixed if p.id != "comp_tail_tube"] + [by["comp_tail_tube"], pl] + tail_moving,
                 {"tail_drawer": t}, ign)
        h = [x for x in h if not (x["a"] in ("standin_tray", "standin_face") and x["b"] in ("standin_tray", "standin_face"))]
        if h:
            bad.append((t, h))
    ok("tail drawer slides 0..68 clear", not bad, "sampled 0,5,11,22,33,44,55,60,64,66,68 mm (with the plunger extended "
       "min(t,22) mm)" + (f"; hits {bad}" if bad else ": no interference with the tray, face plate, rails, tube, plunger or spine parts"))
    s62 = kit.posed(by["comp_tail_drawer"], nodes, {"tail_drawer": 62})
    v = _vol(by["comp_tail_ball_l"].shape, s62)
    v60 = _vol(by["comp_tail_ball_l"].shape, kit.posed(by["comp_tail_drawer"], nodes, {"tail_drawer": SOFT_STOP}))
    ok("tail soft stop (negative)", v > 0.01 and v60 < 1e-3,
       f"ball vs drawer: {v60:.3f} mm3 at 60 mm, {v:.3f} mm3 at 62 mm (the ball must be pushed back up the ramp: that is the stop)")
    # closed stop: groove front on the tongue front
    rl = by["comp_tail_rail_l"].shape
    vin = _vol(rl, kit.posed(by["comp_tail_drawer"], nodes, {"tail_drawer": -0.5}))
    ok("tail drawer closed stop in the rails (negative)", vin > 0.1,
       f"pushed 0.5 mm past closed, the drawer's groove end overlaps the rail tongue by {vin:.2f} mm3")

    # ------------------------------------------------ 3. spine drawer travel
    spine_moving = [p for p in m.parts if p.node == "spine_drawer"]
    bad = []
    for t in (0, 10, 25, 50, 75, 97, 100, 125, 150):
        h = hits(tray + fixed + spine_moving, {"spine_drawer": t})
        h = [x for x in h if not (x["a"].startswith("standin") and x["b"].startswith("standin"))]
        if h:
            bad.append((t, h))
    ok("spine drawer slides 0..150 clear", not bad, "sampled 0,10,25,50,75,97,100,125,150 mm" +
       (f"; hits {bad}" if bad else ": no interference with tray, partition, face plate, seat or guide pin"))
    # striker travels in its slot and out through the panel's opening
    st = by["comp_spine_striker"]
    clear = []
    for t in range(0, 151, 10):
        s = kit.posed(st, nodes, {"spine_drawer": t})
        clear.append(min(s.distance_to(tray[0].shape), s.distance_to(tray[1].shape)))
    ok("spine striker runs in the partition slot and out of the head", min(clear) > 0.2,
       f"least clearance from striker to tray/face plate over 0..150 mm: {min(clear):.2f} mm")
    solid_part = box(L.SPINE_PART_X0, L.TAILZONE_WALL_Y1, L.Z_FLOOR, L.SPINE_PART_X1, L.IN_Y1, L.Z_FACE0)
    v = _vol(kit.posed(st, nodes, {"spine_drawer": 25}), solid_part)
    ok("striker slot is needed (negative)", v > 0.5, f"against an unslotted partition the striker overlaps it by {v:.1f} mm3 at 25 mm")
    # medallion
    med = kit.posed(by["comp_obj_medallion"], nodes, {})
    mb = med.bounding_box()
    lintel = SD["z1"] + CL
    side = min(mb.min.X - (SP["x"] - MED_T / 2 - CL), (SP["x"] + MED_T / 2 + CL) - mb.max.X)
    walls = min(mb.min.X - (SD["x0"] + SD_T), (SD["x1"] - SD_T) - mb.max.X)
    dmin = min(kit.posed(by["comp_obj_medallion"], nodes, {"spine_drawer": t}).distance_to(tray[0].shape) for t in (0, 75, 97, 120))
    ok("medallion clearance", mb.max.Z < lintel - 1.5 and dmin > 1.5,
       f"medallion Ø{MED_D} top at z {mb.max.Z:.2f}: {SD['z1'] - mb.max.Z:.2f} below the drawer rim, {lintel - mb.max.Z:.2f} under the "
       f"head-wall lintel (z {lintel}), {L.Z_FACE0 - mb.max.Z:.2f} under the face plate; least distance to the tray while passing out "
       f"{dmin:.2f}; {side:.2f} each side in the cradle slot, {walls:.2f} to the drawer walls; inside height floor-to-lintel "
       f"{lintel - SD_FLOOR:.2f} mm")
    biggest = lintel - (SD_FLOOR + 0.8)
    big = cyl((SP["x"] - 2, L.IN_Y1 + 1.0, SD_FLOOR + 0.8 + 16.5), (SP["x"] + 2, L.IN_Y1 + 1.0, SD_FLOOR + 0.8 + 16.5), 33.0)
    v = _vol(big, tray[0].shape)
    ok("Ø33 medallion would catch (negative)", v > 0.5, f"a Ø33 disc in the same cradle, carried through the head wall, overlaps the "
       f"lintel by {v:.1f} mm3; the largest disc that passes is Ø{biggest:.2f}")

    # ------------------------------------------------ 4. door swing
    door_moving = [p for p in m.parts if p.node == "comp_door"]
    bad = []
    for a in range(0, 101, 10):
        h = hits(tray + fixed + door_moving, {"door": a})
        h = [x for x in h if not (x["a"].startswith("standin") and x["b"].startswith("standin"))]
        if h:
            bad.append((a, h))
    ok("door swings 0..100 clear", not bad, "every 10 deg" + (f"; hits {bad}" if bad else
       ": no interference with the wall opening, end walls, hinge pin, pads, housing, key or note"))
    hp = by["comp_hinge_pin"].shape
    dpin = min(kit.posed(by["comp_door"], nodes, {"door": a}).distance_to(hp) for a in (0, 50, 100))
    ok("door turns on its pin", abs(dpin - CR) < 0.02, f"bore-to-pin gap {dpin:.3f} mm at 0/50/100 deg (rotating clearance {CR})")
    norelief = _standin(cuts, skip_cut=(4,))
    v = _vol(kit.posed(by["comp_door"], nodes, {"door": 100}), norelief[0].shape)
    ok("hinge relief is needed (negative)", v > 0.5, f"without the relief the door overlaps the fixed wall by {v:.1f} mm3 at 100 deg")
    # visible gap at the fore edge next to the hinge
    rel = cuts[4]
    rb = _one(rel.intersect(box(DR["x1"] - 0.05, 90, 20, DR["x1"] + 0.1, 101, 21))).bounding_box()
    db = _one(by["comp_door"].shape.intersect(box(DR["x1"] - 0.05, 90, 20, DR["x1"] + 0.1, 110, 21))).bounding_box()
    ok("fore-edge seam at the hinge", True, f"fixed wall cut back to y {rb.min.Y:.2f} on the page edge, door edge at y {db.min.Y:.2f}: "
       f"{db.min.Y - rb.min.Y:.2f} mm seam (the shell's opening gives 0.25 at the free end)")

    # ------------------------------------------------ 5. objects
    objs = [p for p in m.parts if p.role in ("object", "paper")]
    for st_name, st in (("closed", {}), ("tail 22", {"tail_drawer": 22}), ("tail 60", {"tail_drawer": 60}),
                        ("spine 25", {"spine_drawer": 25}), ("spine 150", {"spine_drawer": 150}),
                        ("door 100", {"door": 100})):
        h = hits(tray + m.parts, st)
        h = [x for x in h if (x["a"] in {o.id for o in objs} or x["b"] in {o.id for o in objs})]
        ok(f"objects fit ({st_name})", not h, "no object overlaps a tub, tray, face plate or another object" if not h else str(h))
    # objects sit inside their compartment's interior
    inside = []
    for p in objs:
        b = p.shape.bounding_box()
        if p.node == "tail_drawer":
            box_ = (TD["x0"] + TD_SIDE_T, TD_FRONT_Y1, TD_FLOOR, TD["x1"] - TD_SIDE_T, TD["y1"] - TD_REAR_T, TD["z1"])
        elif p.node == "spine_drawer":
            box_ = (SD["x0"] + SD_T, SD["y0"] + SD_T, SD_FLOOR, SD["x1"] - SD_T, SD_FRONT_Y0, SD["z1"])
        else:
            c = L.DOOR_CAV
            box_ = (c["x0"], c["y0"], c["z0"], c["x1"], c["y1"], c["z1"])
        if not (b.min.X >= box_[0] - 1e-6 and b.min.Y >= box_[1] - 1e-6 and b.min.Z >= box_[2] - 1e-6
                and b.max.X <= box_[3] + 1e-6 and b.max.Y <= box_[4] + 1e-6 and b.max.Z <= box_[5] + 1e-6):
            inside.append(p.id)
    ok("objects inside their compartments", not inside, "every object's box lies inside its compartment interior" if not inside else str(inside))
    kb = by["comp_obj_key"].shape.bounding_box()
    ok("key size", abs(kb.max.Y - kb.min.Y - 60) < 0.5 and abs(kb.max.Z - kb.min.Z - 4) < 1e-6 and abs(kb.max.X - kb.min.X - 22) < 0.5,
       f"key {kb.max.Y - kb.min.Y:.1f} long, {kb.max.Z - kb.min.Z:.1f} thick, bow {kb.max.X - kb.min.X:.1f} across")

    # ------------------------------------------------ 6. springs have room
    ext = tail_plunger_shape(TP["stroke"])
    v_tube = _vol(ext, by["comp_tail_tube"].shape)
    d_lip = ext.distance_to(by["comp_tail_tube"].shape)
    over = tail_plunger_shape(TP["stroke"] + 0.5)
    v_over = _vol(over, by["comp_tail_tube"].shape)
    sp_rest, sp_ext = _ts, _ts + TP["stroke"]
    ok("tail spring stroke", v_tube < 1e-3 and d_lip < 1e-3 and v_over > 0.1,
       f"plunger out 22 mm: {v_tube:.3f} mm3 overlap, flange on the lip (gap {d_lip:.3f}); 0.5 mm more overlaps the lip by "
       f"{v_over:.2f} mm3; spring {sp_rest:.1f} long closed, {sp_ext:.1f} extended (Ø3.6, 0.5 wire, solid ~6)")
    cup = kit.posed(by["comp_spine_drawer"], nodes, {"spine_drawer": SP["stroke"]})
    g = by["comp_spine_guide"].shape
    ok("spine spring stroke", _vol(cup, g) < 1e-3 and _vol(by["comp_spine_drawer"].shape, g) < 1e-3,
       f"guide pin clear of the cup closed and at 25 mm; spring {_sl:.1f} long closed, {_sl + SP['stroke']:.1f} at 25 mm "
       f"(guided by the pin to y {GUIDE_Y1} and the cup from y {SD['y0'] + SP['stroke']:.0f}), Ø6.4 in a Ø{CUP_BORE} cup")
    dpe = door_plunger_shape(DP_STROKE)
    hsg = by["comp_door_housing"].shape
    ok("door plunger stroke", _vol(dpe, hsg) < 1e-3 and dpe.distance_to(hsg) < 1e-3 and _vol(door_plunger_shape(DP_STROKE + 0.3), hsg) > 0.05,
       f"plunger out {DP_STROKE} mm stops on its lip; spring {_dsl:.2f} closed, {_dsl + DP_STROKE:.2f} out")
    return res


if __name__ == "__main__":
    for n, good, d in selftest():
        print("PASS" if good else "FAIL", n, "-", d)
