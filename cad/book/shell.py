"""Shell: the book's body that every mechanism mounts in.

Parts: back cover + spine (one L-shaped print), clip-on back skin, tray (page block), face plate,
front cover with its knuckles, gilt border, closure magnets and their caps, the hinge rod, and the
spine onlay with its gilt bands.

    build(face_cuts=None, tray_cuts=None) -> kit.Module
    selftest() -> [(name, ok, detail)]
"""
from __future__ import annotations

import math

from build123d import BuildPart, BuildSketch, Plane, Polygon, Pos, Cone, extrude

import kit
import layout as L
from kit import Module, Node, Part, Label, box, cyl

C = L.C

# ----------------------------------------------------------------------------- hinge geometry
# See the FLAW note on the hinge: the layout axis (1.75, 54.25) is 1.75 mm from both outer faces, so no
# printable knuckle can wrap a rod there. The hinge axis is moved to the largest circle that fits
# between the book's outer faces and the leaf's swept quarter-round.
AX, AZ = 2.4, 53.6               # hinge axis (X, Z); along Y
ROD_D = 2.0                      # steel rod
R_KN = 2.4                       # knuckle barrel radius (cover and spine)
HOLE_COVER = ROD_D / 2 + L.CLEAR_ROT         # 1.2: the cover turns on the rod
HOLE_SPINE_END = ROD_D / 2                   # 1.0: rod pressed into the two end spine knuckles
HOLE_SPINE_MID = ROD_D / 2 + L.CLEAR_ROT     # 1.2
R_WEB = 3.3                      # spine knuckle web radius (ties the barrel into the wall)
R_NOTCH = R_WEB + 0.25           # the cover is cut back to this radius beside each spine knuckle
N_KN = 11                        # knuckles: even index = spine (6), odd = cover (5)
KN_GAP = 0.25                    # axial gap at each end of a cover knuckle
COVER_OPEN = 199.0
Z_FIELD = 55.4                   # cover field top; the 0.6 gilt relief brings it to 56
GILT_H = 0.6

# cover top face after the full 199 deg swing: a line at distance (56 - AZ) from the axis.
# Its normal (pointing away from the cover body) is the rest +Z normal rotated by 199 deg about -Y.
_a = math.radians(COVER_OPEN)
N_TOP = (-math.sin(_a), math.cos(_a))        # (0.326, -0.946)
D_TOP = (math.cos(_a), math.sin(_a))         # line direction
TOP_OFF = L.Z_TOP - AZ                       # 2.4

# ----------------------------------------------------------------------------- back / skin
OPEN_IN = (20.0, 25.0, 140.0, 215.0)         # service opening (through, Z LIP_Z..2.5)
LIP = 2.0                                    # rebate ledge width (Z 0..LIP_Z)
LIP_Z = 1.0
SKIN_CLR = L.CLEAR

# ----------------------------------------------------------------------------- spine onlay (D20)
ONLAY_DEPTH = 1.6                            # recess depth in the 3 mm spine wall
ONLAY_T = 1.0                                # green plate
ONLAY_Y = (8.0, 232.0)
ONLAY_Z = (4.0, 44.0)
ONLAY_PEGS = [(30.0, 24.0), (120.0, 24.0), (210.0, 24.0)]   # (Y, Z), Ø2.5 x 1.0 press pegs
BANDS_Y = [(13.0, 16.0), (58.0, 61.0), (96.0, 98.0), (142.0, 144.0), (179.0, 182.0), (224.0, 227.0)]

# ----------------------------------------------------------------------------- bosses
BOSS_D, BOSS_HOLE, BOSS_HOLE_DEPTH = 7.0, 4.0, 8.0
BOSSES = [(125.8, 77.3), (125.8, 140.0), (125.8, 186.0),
          (40.0, 186.0), (70.0, 186.0), (95.0, 186.0),
          (134.8, 77.3), (151.0, 77.3), (151.0, 94.2),
          (135.0, 230.5), (151.0, 230.5)]

# ----------------------------------------------------------------------------- cover magnets
MAG_D, MAG_H = 6.0, 2.0                      # see FLAW: 6 x 3 cannot be capped into a 3.5 mm cover
MAG_FLOOR = 0.8
POCKET_D = MAG_D + 0.2
CAP_D = 9.0


# ----------------------------------------------------------------------------- helpers
def prism_xz(pts, y0, y1):
    """Polygon in the X-Z plane (points as (x, z)), extruded from y0 to y1."""
    with BuildPart() as bp:
        with BuildSketch(Plane(origin=(0, y1, 0), x_dir=(1, 0, 0), z_dir=(0, -1, 0))):
            Polygon(*pts, align=None)
        extrude(amount=y1 - y0)
    return bp.part


def prism_yz(pts, x0, x1):
    """Polygon in the Y-Z plane (points as (y, z)), extruded from x0 to x1."""
    with BuildPart() as bp:
        with BuildSketch(Plane(origin=(x0, 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0))):
            Polygon(*pts, align=None)
        extrude(amount=x1 - x0)
    return bp.part


def ycyl(r, y0, y1, x=AX, z=AZ):
    return cyl((x, y0, z), (x, y1, z), 2 * r)


def isect(a, b):
    """Intersection as one shape (build123d may hand back a ShapeList)."""
    r = a.intersect(b)
    if isinstance(r, (list, tuple)):
        r = fuse_all(list(r))
    return r


def fuse_all(shapes):
    out = shapes[0]
    for s in shapes[1:]:
        out = out.fuse(s)
    return out


def knuckle_ranges():
    b = [L.BOOK_Y * i / N_KN for i in range(N_KN + 1)]
    spine = [(b[i], b[i + 1]) for i in range(0, N_KN, 2)]
    cover = [(b[i] + KN_GAP, b[i + 1] - KN_GAP) for i in range(1, N_KN, 2)]
    return spine, cover


def frame(x0, y0, x1, y1, w, z0, z1):
    return box(x0, y0, z0, x1, y1, z1).cut(box(x0 + w, y0 + w, z0 - 1, x1 - w, y1 - w, z1 + 1))


# ----------------------------------------------------------------------------- parts
def _cover_sweep_cutter(y0=-1.0, y1=L.BOOK_Y + 1.0, clear=0.25):
    """Everything the cover's plate passes through on its way to 199 deg, near the spine: the half-plane on
    the cover's side of its top face at 199 deg, plus the knuckle barrel's circle. Used on the spine wall."""
    qx = AX + (TOP_OFF + clear) * N_TOP[0]
    qz = AZ + (TOP_OFF + clear) * N_TOP[1]
    p1 = (qx - 40 * D_TOP[0], qz - 40 * D_TOP[1])
    p2 = (qx + 40 * D_TOP[0], qz + 40 * D_TOP[1])
    p3 = (p2[0] - 40 * N_TOP[0], p2[1] - 40 * N_TOP[1])
    p4 = (p1[0] - 40 * N_TOP[0], p1[1] - 40 * N_TOP[1])
    half = prism_xz([p1, p2, p3, p4], y0, y1)
    return half.fuse(ycyl(R_KN + clear, y0, y1))


def make_back():
    back = box(0, 0, 0, L.BOOK_X, L.BOOK_Y, L.Z_SKIN)
    x0, y0, x1, y1 = OPEN_IN
    back = back.cut(box(x0, y0, -1, x1, y1, L.Z_SKIN + 1))                      # service opening
    back = back.cut(box(x0 - LIP, y0 - LIP, -1, x1 + LIP, y1 + LIP, LIP_Z))     # rebate for the skin's flange
    # snap grooves in the opening's long sides (the skin's beads click in here)
    for gy in (60.0, 180.0):
        back = back.cut(box(x0 - 0.5, gy - 10.5, 1.3, x0 + 0.01, gy + 10.5, 2.3))
        back = back.cut(box(x1 - 0.01, gy - 10.5, 1.3, x1 + 0.5, gy + 10.5, 2.3))
    back = back.cut(box(72.0, y0 - LIP - 2.0, -1, 88.0, y0 - LIP + 0.01, LIP_Z))  # pry notch for a coin

    spine = box(0, 0, 0, L.SPINE_WALL, L.BOOK_Y, L.Z_LEAF1 - 0.25)
    spine = spine.cut(_cover_sweep_cutter())
    spine_kn, _ = knuckle_ranges()
    kns = []
    for i, (ya, yb) in enumerate(spine_kn):
        web = isect(box(0, ya, 46.0, L.SPINE_WALL, yb, AZ), ycyl(R_WEB, ya, yb))
        k = ycyl(R_KN, ya, yb).fuse(web)
        hole_r = HOLE_SPINE_END if i in (0, len(spine_kn) - 1) else HOLE_SPINE_MID
        k = k.cut(ycyl(hole_r, ya - 1, yb + 1))
        kns.append(k)
    part = fuse_all([back, spine, *kns])
    # spine onlay recess and peg holes
    part = part.cut(box(-1, ONLAY_Y[0], ONLAY_Z[0], ONLAY_DEPTH, ONLAY_Y[1], ONLAY_Z[1]))
    for (py, pz) in ONLAY_PEGS:
        part = part.cut(cyl((ONLAY_DEPTH - 0.01, py, pz), (ONLAY_DEPTH + 1.0, py, pz), 2.5))
    return part


def make_skin():
    x0, y0, x1, y1 = OPEN_IN
    c = SKIN_CLR
    flange = box(x0 - LIP + c, y0 - LIP + c, 0, x1 + LIP - c, y1 + LIP - c, LIP_Z)
    plug = box(x0 + c, y0 + c, LIP_Z, x1 - c, y1 - c, L.Z_SKIN)
    skin = flange.fuse(plug)
    for gy in (60.0, 180.0):   # snap beads, 0.4 proud of the plug side, 0.8 tall
        skin = skin.fuse(box(x0 + c - 0.4, gy - 10, 1.4, x0 + c + 0.01, gy + 10, 2.2))
        skin = skin.fuse(box(x1 - c - 0.01, gy - 10, 1.4, x1 - c + 0.4, gy + 10, 2.2))
    return skin


def make_tray(tray_cuts=()):
    t = box(L.TRAY_X0, L.TRAY_Y0, L.Z_SKIN, L.TRAY_X1, L.TRAY_Y1, L.Z_FACE0)
    t = t.cut(box(L.IN_X0, L.IN_Y0, L.Z_FLOOR, L.IN_X1, L.IN_Y1, L.Z_FACE0 + 1))
    walls = [
        box(L.SPINE_PART_X0, L.TAILZONE_WALL_Y1, L.Z_FLOOR, L.SPINE_PART_X1, L.IN_Y1, L.Z_FACE0),
        box(L.IN_X0, L.TAILZONE_WALL_Y0, L.Z_FLOOR, L.IN_X1, L.TAILZONE_WALL_Y1, L.TAILZONE_WALL_Z1),
        box(L.DOOR_PART_X0, L.DOOR_CAV["y0"] - 2, L.Z_FLOOR, L.DOOR_PART_X1, L.DOOR_CAV["y1"] + 2, L.Z_FACE0),
        box(L.DOOR_PART_X1, L.DOOR_CAV["y0"] - 2, L.Z_FLOOR, L.IN_X1, L.DOOR_CAV["y0"], L.Z_FACE0),
        box(L.DOOR_PART_X1, L.DOOR_CAV["y1"], L.Z_FLOOR, L.IN_X1, L.DOOR_CAV["y1"] + 2, L.Z_FACE0),
    ]
    bosses = [cyl((x, y, L.Z_FLOOR - 0.01), (x, y, L.Z_FACE0), BOSS_D) for x, y in BOSSES]
    t = fuse_all([t, *walls, *bosses])
    for x, y in BOSSES:
        t = t.cut(cyl((x, y, L.Z_FACE0 - BOSS_HOLE_DEPTH), (x, y, L.Z_FACE0 + 1), BOSS_HOLE))
    # openings
    td = L.TAIL_DRAWER
    t = t.cut(box(td["x0"] - L.CLEAR_LONG, L.TRAY_Y0 - 1, L.Z_FLOOR, td["x1"] + L.CLEAR_LONG, L.IN_Y0 + 0.01, L.TAILZONE_WALL_Z1))
    t = t.cut(box(L.SPINE_CH_X0, L.IN_Y1 - 0.01, L.Z_FLOOR, L.SPINE_CH_X1, L.TRAY_Y1 + 1, 38.5))
    d = L.DOOR
    t = t.cut(box(d["x0"], d["y0"] - L.CLEAR, d["z0"] - L.CLEAR, L.TRAY_X1 + 1, d["y1"] + L.CLEAR, d["z1"] + L.CLEAR))
    st = L.SPINE_STRIKER
    t = t.cut(box(L.SPINE_PART_X0 - 0.01, 138.0, 28.2, L.SPINE_PART_X1 + 0.01, L.IN_Y1 + 0.01, 31.8))
    t = t.cut(box(L.SPINE_CH_X1 - 0.01, L.IN_Y1 - 0.01, 28.2, 32.0, L.TRAY_Y1 + 1, 31.8))
    sp = L.TAIL_SPRING
    t = t.cut(cyl((sp["x"], L.TAILZONE_WALL_Y0 - 1, sp["z"]), (sp["x"], L.TAILZONE_WALL_Y1 + 1, sp["z"]), 9.0))
    w = L.DOOR_PAWL_WINDOW
    t = t.cut(box(w["x0"], w["y0"], w["z0"], w["x1"], w["y1"], w["z1"] + 0.01))
    for c in tray_cuts or ():
        t = t.cut(c)
    return t


def make_face(face_cuts=()):
    f = box(L.TRAY_X0, L.TRAY_Y0, L.Z_FACE0, L.TRAY_X1, L.TRAY_Y1, L.Z_FACE1)
    f = f.cut(cyl((L.CX, L.CY, L.Z_FACE0 - 1), (L.CX, L.CY, L.Z_FACE1 + 1), L.DIAL_HOLE_D))
    w = L.REEL_WINDOW
    ch = 1.5   # thumb scoop: 45 deg chamfer on the window's long edges
    scoop = [(w["y0"] - ch, L.Z_FACE1 + 0.01), (w["y1"] + ch, L.Z_FACE1 + 0.01), (w["y1"], L.Z_FACE1 - ch),
             (w["y1"], L.Z_FACE0 - 1), (w["y0"], L.Z_FACE0 - 1), (w["y0"], L.Z_FACE1 - ch)]
    f = f.cut(prism_yz(scoop, w["x0"], w["x1"]))
    s = L.SL_SLOT
    f = f.cut(box(s["x0"], s["y0"], L.Z_FACE0 - 1, s["x1"], s["y1"], L.Z_FACE1 + 1))
    for x, y in BOSSES:   # M3 countersunk: Ø3.4 through, 90 deg countersink Ø6.4 at the face
        f = f.cut(cyl((x, y, L.Z_FACE0 - 1), (x, y, L.Z_FACE1 + 1), 3.4))
        f = f.cut(Pos(x, y, L.Z_FACE1 - 1.5 + 0.8) * Cone(1.7, 3.2 + 0.01, 1.6 + 0.01))
    for c in face_cuts or ():
        f = f.cut(c)
    return f


def make_cover():
    spine_kn, cover_kn = knuckle_ranges()
    plate = box(AX, 0, L.Z_LEAF1, L.BOOK_X, L.BOOK_Y, Z_FIELD)
    for ya, yb in spine_kn:   # notch beside each spine knuckle
        plate = plate.cut(ycyl(R_NOTCH, ya - KN_GAP, yb + KN_GAP))
    barrels = [ycyl(R_KN, ya, yb) for ya, yb in cover_kn]
    c = fuse_all([plate, *barrels])
    c = c.cut(ycyl(HOLE_COVER, -1, L.BOOK_Y + 1))
    for mx, my in L.CLOSURE_MAGNETS:   # pockets entered from the top, closed by the gilt cap
        c = c.cut(cyl((mx, my, L.Z_LEAF1 + MAG_FLOOR), (mx, my, Z_FIELD + 1), POCKET_D))
    return c


def make_cover_gilt():
    g = frame(9.0, 5.0, 155.0, 235.0, 1.2, Z_FIELD, Z_FIELD + GILT_H)
    g = g.fuse(frame(12.0, 8.0, 152.0, 232.0, 0.8, Z_FIELD, Z_FIELD + GILT_H))
    for mx, my in L.CLOSURE_MAGNETS:   # the rules stop short of the corner bosses (the magnet caps)
        g = g.cut(cyl((mx, my, Z_FIELD - 1), (mx, my, Z_FIELD + 2), CAP_D + 0.5))
    return g


def make_onlay():
    c = L.CLEAR
    p = box(ONLAY_DEPTH - ONLAY_T, ONLAY_Y[0] + c, ONLAY_Z[0] + c, ONLAY_DEPTH, ONLAY_Y[1] - c, ONLAY_Z[1] - c)
    for (py, pz) in ONLAY_PEGS:
        p = p.fuse(cyl((ONLAY_DEPTH - 0.01, py, pz), (ONLAY_DEPTH + 1.0, py, pz), 2.5))
    return p


def make_onlay_gilt():
    c = L.CLEAR
    x0, x1 = 0.0, ONLAY_DEPTH - ONLAY_T
    bands = [box(x0, ya, ONLAY_Z[0] + c, x1, yb, ONLAY_Z[1] - c) for ya, yb in BANDS_Y]
    # a single rule round the onlay's edge, 1 mm wide
    rim = box(x0, ONLAY_Y[0] + c, ONLAY_Z[0] + c, x1, ONLAY_Y[1] - c, ONLAY_Z[1] - c).cut(
        box(x0 - 1, ONLAY_Y[0] + c + 1, ONLAY_Z[0] + c + 1, x1 + 1, ONLAY_Y[1] - c - 1, ONLAY_Z[1] - c - 1))
    return fuse_all([rim, *bands])


# ----------------------------------------------------------------------------- module
COVER_NODE = Node("shell_cover", None, "revolute", (AX, 0.0, AZ), (0, -1, 0), "cover")

NOTES = [
    "FLAW: layout puts a Ø3 cover rod at COVER_AXIS (1.75, 54.25), 1.75 mm from both the spine's outer face and the "
    "cover's top, so the wall outside the rod is 0.25 mm; worse, the space a hinge can use near the spine is bounded by "
    "the outer faces and by the leaf's swept 10 mm quarter-round (R10 about LEAF_AXIS), and the largest circle that fits "
    "there has R 2.4, too small for any Ø3 rod with 1.2 mm walls. FIX: the hinge is a Ø2 steel rod at (X 2.4, Z 53.6), "
    "the centre of that largest circle, with R 2.4 knuckle barrels (cover holes Ø2.4 running, 1.2 mm walls; spine holes "
    "Ø2.0 press-fit in the two end knuckles, Ø2.4 elsewhere), 6 spine and 5 cover knuckles, barrels 0.25 mm clear of the "
    "leaf's quarter-round sweep.",
    "DEVIATION: because of the hinge fix the cover parts ride on node 'shell_cover' (revolute about (2.4, Y, 53.6), axis -Y, "
    "driven by the same 'cover' variable 0..199) instead of layout's 'cover' node. The rest pose is unchanged; at 199 deg "
    "the cover's fore edge sits 0.6 mm above the table instead of 1.6 mm.",
    "DEVIATION: the spine wall's top is not a flat Z 52.25: at 199 deg the cover's outer face swings below its own axis "
    "past the spine's outer corner (this happens about layout's axis too), so the wall top is cut 0.25 mm clear of the "
    "cover's 199 deg top face and of the knuckle circle; it falls from Z 51.0 at the inner face to Z 50.0 at the outer "
    "face, which reads as the joint groove of a real binding.",
    "REQUEST: leaf: keep the gutter rail and every leaf part 0.2 mm outside a R 2.4 circle about X 2.4, Z 53.6 (the hinge "
    "barrels reach X 4.53 at Z 52.5 and dip to Z 51.2, inside the leaf envelope's X 3..5 corner). If the leaf's open "
    "position is meant to lie on the open cover, use the 'shell_cover' axis for it.",
    "FLAW: D20 makes the spine onlay 3 mm thick, but the spine wall (SPINE_WALL) is only 3 mm, so a recess for it would "
    "leave no wall. FIX: the onlay is a 1.0 mm green plate with 0.6 mm raised gilt bands and rim (printed face up, one "
    "filament swap) in a 1.6 mm recess (Y 8..232, Z 4..44), so the bands sit flush with the spine face and 1.4 mm of "
    "wall remains; it clips in with three Ø2.5 x 1.0 press pegs.",
    "FLAW: CLOSURE_MAGNETS asks for 6x3 mm magnets capped into the cover underside, but the cover is 3.5 mm including "
    "its 0.6 mm relief (2.9 mm of field), and a 3 mm magnet plus a 0.8 mm cap plus a 0.8 mm skin needs 4.6 mm. FIX: "
    "6x2 mm N52 magnets in Ø6.2 pockets entered from the top, sitting on a 0.8 mm floor at the underside, closed by a "
    "glued Ø9 gilt cap that reads as a corner boss of the border; the magnet's pull toward the leaf loads the printed "
    "floor, never the glued cap (D38 still holds: capped in, not printed in). Pull is about two thirds of a 6x3.",
    "DEVIATION: the cover field is Z 52.5..55.4 and the gilt border (double rule) and caps are the 0.6 mm relief on top, "
    "so the book stays 56 mm; the knuckle barrels rise to Z 56 as a raised joint along the spine edge.",
    "DEVIATION: screw bosses (M3 heat-set, Ø7 with Ø4 x 8 hole, countersunk Ø3.4 holes in the face plate) only fit at "
    "11 places that clear every module's envelope: along the door partition (X 125.8), in the band Y 182..190 between "
    "the rock shaft and the reels, and in the fore-edge corners outside the door cavity. The tail zone and the spine "
    "drawer strip are wholly claimed by envelopes, so the face plate's tail and spine-side edges rest on the walls "
    "unscrewed; if they lift, a tongue on the face plate under the tail wall is the next step.",
    "DEVIATION: the tray prints floor-down without supports except at its long horizontal openings: the tail-drawer "
    "opening (140 mm), the door opening (110 mm) and the striker slot (97 mm) are bridges and need support or a "
    "sacrificial bridge layer. The cover prints face up with support under its knuckle barrels.",
    "REQUEST: every module whose lock has a service override (design rule 3) should give its pin hole through the tray "
    "floor as a tray_cut inside the back service opening (X 20..140, Y 25..215); the skin covers it.",
]


def build(face_cuts=None, tray_cuts=None) -> Module:
    parts = [
        Part("shell_back", make_back(), color=C["green"], name="Back cover and spine", material="PLA matte, green",
             tol=0.15, ang=0.5),
        Part("shell_skin", make_skin(), color=C["green"], name="Back skin (clip-on service panel)",
             material="PLA matte, green", tol=0.15, ang=0.5),
        Part("shell_tray", make_tray(tray_cuts), color=C["page"], name="Tray (page block)",
             material="PLA matte, page cream", tol=0.15, ang=0.5),
        Part("shell_face", make_face(face_cuts), color=C["parchment"], name="Face plate",
             material="PLA matte, parchment", tol=0.15, ang=0.5),
        Part("shell_cover", make_cover(), node="shell_cover", color=C["green"], name="Front cover",
             material="PLA matte, green", tol=0.15, ang=0.5),
        Part("shell_cover_gilt", make_cover_gilt(), node="shell_cover", color=C["gilt"], metal=True,
             name="Front cover gilt border", material="PLA silk gold (filament swap)", touches=("shell_cover",)),
        Part("shell_rod", ycyl(ROD_D / 2, 0.5, L.BOOK_Y - 0.5), color=C["steel"], metal=True, role="hardware",
             name="Cover hinge rod Ø2", material="steel", touches=("shell_back",)),
        Part("shell_onlay", make_onlay(), color=C["green"], name="Spine onlay", material="PLA matte, green",
             touches=("shell_back",)),
        Part("shell_onlay_gilt", make_onlay_gilt(), color=C["gilt"], metal=True, name="Spine onlay gilt bands",
             material="PLA silk gold (filament swap)", touches=("shell_onlay",)),
    ]
    for k, (mx, my) in enumerate(L.CLOSURE_MAGNETS):
        z0 = L.Z_LEAF1 + MAG_FLOOR
        parts.append(Part(f"shell_cover_magnet{k}", cyl((mx, my, z0), (mx, my, z0 + MAG_H), MAG_D), node="shell_cover",
                          color=C["magnet"], metal=True, role="hardware", name=f"Cover closure magnet {k + 1} (6x2)",
                          material="N52 magnet", touches=("shell_cover",)))
        parts.append(Part(f"shell_cover_cap{k}", cyl((mx, my, Z_FIELD), (mx, my, Z_FIELD + GILT_H), CAP_D),
                          node="shell_cover", color=C["gilt"], metal=True, name=f"Magnet cap {k + 1}",
                          material="PLA silk gold, glued", touches=("shell_cover", "shell_cover_gilt")))
    labels = [Label("shell_spine_title", "THE MISSING PROFESSOR", (0.0, 120.0, 24.0), (-1, 0, 0), (0, 0, 1), 4.5,
                    color=C["gilt"], font="caps")]
    poses = {f"cover_{a}": {"cover": a} for a in (30, 90, 150, 180, 199)}
    return Module("shell", parts=parts, nodes=[COVER_NODE], labels=labels, poses=poses, notes=list(NOTES))


# ----------------------------------------------------------------------------- selftest
def _vol(a, b):
    try:
        r = a.intersect(b)
    except Exception:
        return float("nan")
    if r is None:
        return 0.0
    return sum(c.volume for c in r) if isinstance(r, (list, tuple)) else r.volume


def selftest():
    res = []
    m = build()
    P = {p.id: p for p in m.parts}
    nodes = kit.all_nodes([m])
    tray, face, back, cover, rod = (P[k].shape for k in ("shell_tray", "shell_face", "shell_back", "shell_cover", "shell_rod"))

    # 1. cover swing, positive: clear of every shell part at each angle
    for a in (0, 30, 60, 90, 120, 150, 180, 190, 199):
        hits = kit.interference(m.parts, nodes, {"cover": a})
        res.append((f"cover swing {a} deg clear", not hits, str(hits[:3]) if hits else "no interference"))
    # negative: layout's flat spine top at Z 52.25 would be hit by the cover at 199 deg
    flat = box(0, 0, 40, 3, 240, 52.25)
    cov199 = kit.posed(P["shell_cover"], nodes, {"cover": 199})
    v = _vol(flat, cov199)
    res.append(("negative: flat spine top (Z 52.25) collides at 199 deg", v > 1.0, f"overlap {v:.1f} mm3"))

    # 2. knuckles hold the rod: nudging the rod 0.5 mm in any direction runs into both sets of knuckles
    cover_kn_only = cover.cut(box(AX + R_KN + 0.01, -1, 40, 200, 250, 60))
    spine_kn_only = isect(back, box(-1, -1, 51.0, 10, 250, 60))
    ok_all, worst = True, []
    for ang in range(0, 360, 45):
        dx, dz = 0.5 * math.cos(math.radians(ang)), 0.5 * math.sin(math.radians(ang))
        moved = Pos(dx, 0, dz) * rod
        vc, vs = _vol(moved, cover_kn_only), _vol(moved, spine_kn_only)
        worst.append((ang, round(vc, 2), round(vs, 2)))
        ok_all &= vc > 0.05 and vs > 0.05
    res.append(("cover and spine knuckles both wrap the rod (rod nudged 0.5 mm, 8 directions)", ok_all, str(worst)))
    res.append(("rod runs free in the cover knuckles at rest", _vol(rod, cover) < 1e-3, f"{_vol(rod, cover):.4f} mm3"))
    # the hinge stays outside the leaf's swept quarter-round (R10 about LEAF_AXIS) + 0.2
    leaf_sweep = cyl((L.LEAF_AXIS["x"], 0, L.LEAF_AXIS["z"]), (L.LEAF_AXIS["x"], 240, L.LEAF_AXIS["z"]), 2 * (10.0 + L.CLEAR_ROT))
    vb = _vol(back, leaf_sweep)
    # the leaf only swings once the cover is open: whole cover at 199 deg, and the barrels alone at rest
    vc199 = _vol(kit.posed(P["shell_cover"], nodes, {"cover": 199}), leaf_sweep)
    vbar = _vol(isect(cover, box(-1, -1, 40, AX + R_KN - 0.01, 241, 60)), leaf_sweep)
    res.append(("hinge clears the leaf's quarter-round sweep", vb < 1e-3 and vc199 < 1e-3 and vbar < 1e-3,
                f"spine {vb:.3f}, cover barrels {vbar:.3f}, cover at 199 deg {vc199:.3f} mm3"))
    # cover knuckles really are interleaved: cover barrels and spine knuckles never share a Y range
    spine_kn, cover_kn = knuckle_ranges()
    inter = all(cb[1] <= sa[0] - KN_GAP + 1e-9 or cb[0] >= sa[1] + KN_GAP - 1e-9 for cb in cover_kn for sa in spine_kn)
    res.append(("knuckles interleave with 0.25 mm axial gaps", inter, f"{len(spine_kn)} spine, {len(cover_kn)} cover"))

    # 3. openings: a probe the size of what passes through is clear; the same probe grown 0.5 mm is not
    td, sd, d, w = L.TAIL_DRAWER, L.SPINE_DRAWER, L.DOOR, L.DOOR_PAWL_WINDOW
    st, sp = L.SPINE_STRIKER, L.TAIL_SPRING
    probes = [
        ("tail drawer, full travel", tray, (td["x0"], td["y0"] - 60, td["z0"], td["x1"], td["y1"], td["z1"]), "xz"),
        ("spine drawer, full travel", tray, (sd["x0"], sd["y0"], sd["z0"], sd["x1"], sd["y1"] + 150, sd["z1"]), "xz"),
        ("spine striker pin, full travel", tray, (st["x0"], st["y"] - 1.5, st["z"] - 1.5, st["x1"], st["y"] + 150 + 1.5, st["z"] + 1.5), "z"),
        ("door in the fore-edge wall", tray, (d["x0"], d["y0"], d["z0"], d["x1"], d["y1"], d["z1"]), "yz"),
        ("door pawl window", tray, (w["x0"], w["y0"], w["z0"], w["x1"], w["y1"], w["z1"]), "z"),
        ("reel window", face, (L.REEL_WINDOW["x0"], L.REEL_WINDOW["y0"], 40, L.REEL_WINDOW["x1"], L.REEL_WINDOW["y1"], 42.5), "xy"),
        ("slider slot", face, (L.SL_SLOT["x0"], L.SL_SLOT["y0"], 40, L.SL_SLOT["x1"], L.SL_SLOT["y1"], 42.5), "xy"),
    ]
    for name, solid, (x0, y0, z0, x1, y1, z1), grow in probes:
        v0 = _vol(solid, box(x0, y0, z0, x1, y1, z1))
        g = 0.5
        gx = g if "x" in grow else 0
        gy = g if "y" in grow else 0
        gz = g if "z" in grow else 0
        v1 = _vol(solid, box(x0 - gx, y0 - gy, z0 - gz, x1 + gx, y1 + gy, z1 + gz))
        res.append((f"opening: {name}", v0 < 1e-3 and v1 > 0.05, f"probe {v0:.3f} mm3, grown 0.5 mm {v1:.2f} mm3"))
    yw0, yw1 = L.TAILZONE_WALL_Y0 - 0.5, L.TAILZONE_WALL_Y1 + 0.5
    v0 = _vol(tray, cyl((sp["x"], yw0, sp["z"]), (sp["x"], yw1, sp["z"]), 8.98))
    v1 = _vol(tray, cyl((sp["x"], yw0, sp["z"]), (sp["x"], yw1, sp["z"]), 9.5))
    res.append(("opening: tail spring plunger hole Ø9", v0 < 1e-3 and v1 > 0.05, f"{v0:.3f} / {v1:.2f} mm3"))
    v0 = _vol(face, cyl((L.CX, L.CY, 39), (L.CX, L.CY, 43), L.DIAL_HOLE_D - 0.02))
    v1 = _vol(face, cyl((L.CX, L.CY, 39), (L.CX, L.CY, 43), L.DIAL_HOLE_D + 0.5))
    res.append(("opening: dial hole Ø64.6", v0 < 1e-3 and v1 > 0.05, f"{v0:.3f} / {v1:.2f} mm3"))
    # thumb scoop: the window is wider at the face than at the underside
    v_top = _vol(face, box(L.REEL_WINDOW["x0"] + 1, L.REEL_WINDOW["y0"] - 1.0, 42.3, L.REEL_WINDOW["x1"] - 1, L.REEL_WINDOW["y1"] + 1.0, 42.5))
    res.append(("reel window has a chamfered thumb scoop", v_top < 1e-3, f"{v_top:.3f} mm3 in the scoop"))
    # internal walls where layout says (a probe inside each wall hits the tray fully)
    walls = {"spine partition": (25.6, 80, 5, 27.4, 130, 39), "tail-zone wall": (10, 71.6, 5, 70, 73.4, 34.4),
             "door partition": (128.6, 100, 5, 130.4, 190, 25), "door end wall (tail)": (132, 98.1, 5, 154, 99.9, 39),
             "door end wall (head)": (132, 210.1, 5, 154, 211.9, 25)}
    for name, b in walls.items():
        bx = box(*b)
        v = _vol(tray, bx)
        res.append((f"wall: {name}", abs(v - bx.volume) < 0.01 * bx.volume, f"{v:.0f} of {bx.volume:.0f} mm3 solid"))
    v_above = _vol(tray, box(10, 71.6, 34.6, 150, 73.4, 39.9))
    res.append(("tail-zone wall stops at Z 34.5", v_above < 1e-3, f"{v_above:.3f} mm3 above"))

    # 4. bosses: clear of every other module's envelope; holes line up with the face plate's countersinks
    bad = []
    for (x, y) in BOSSES:
        for mod, boxes in L.ENVELOPE.items():
            if mod == "shell":
                continue
            for (a0, b0, c0, a1, b1, c1) in boxes:
                if x + 3.5 + 0.25 > a0 and x - 3.5 - 0.25 < a1 and y + 3.5 + 0.25 > b0 and y - 3.5 - 0.25 < b1 and 40 > c0 and 4 < c1:
                    bad.append((x, y, mod))
    res.append(("bosses clear every envelope (0.25 mm)", not bad, str(bad) if bad else f"{len(BOSSES)} bosses"))
    screw_ok = all(_vol(tray, cyl((x, y, 32.5), (x, y, 42.5), 3.0)) < 1e-3 and _vol(face, cyl((x, y, 39), (x, y, 43), 3.0)) < 1e-3
                   for x, y in BOSSES)
    res.append(("screw path clear through face plate into each insert hole", screw_ok, ""))

    # 5. spine onlay: remaining wall and flush bands
    vb = _vol(back, box(0, 100, 20, 3, 101, 21))
    res.append(("spine wall behind the onlay is 1.4 mm", abs(vb - 1.4) < 0.01, f"{vb:.3f} mm3 in a 3x1x1 probe"))

    # 6. extra cuts from other modules are applied
    probe = box(26, 100, 30, 27, 102, 41)   # through the spine partition and the face plate
    m2 = build(face_cuts=[probe], tray_cuts=[probe])
    P2 = {p.id: p for p in m2.parts}
    dv_f = P["shell_face"].shape.volume - P2["shell_face"].shape.volume
    dv_t = P["shell_tray"].shape.volume - P2["shell_tray"].shape.volume
    res.append(("face_cuts / tray_cuts are applied", dv_f > 1 and dv_t > 1, f"face -{dv_f:.1f}, tray -{dv_t:.1f} mm3"))
    # 7. book outline: closed cover's outer face at Z 56 and the fore edge at 199 deg on the table
    bb0 = kit.posed(P["shell_cover_gilt"], nodes, {}).bounding_box()
    bb = kit.posed(P["shell_cover"], nodes, {"cover": 199}).bounding_box()
    res.append(("closed book is 56 mm thick", abs(bb0.max.Z - 56) < 1e-6, f"gilt top {bb0.max.Z:.2f}"))
    res.append(("open cover at 199 deg rests on the table (lowest point Z 0..1)", -0.3 < bb.min.Z < 1.0, f"lowest point Z {bb.min.Z:.2f}"))
    return res


if __name__ == "__main__":
    for n, ok, d in selftest():
        print("PASS" if ok else "FAIL", n, "-", d)
