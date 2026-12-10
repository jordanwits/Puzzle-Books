"""Puzzle 1, the map leaf: hinged leaf with a 3x3 sliding-tile map and its magnetic DRAW lock (D31).

Layer stack from the face plate (Z 42.5) up, as built here:
    back plate   42.5 .. 43.3   (0.8)
    bar channel  43.3 .. 44.7   (1.4: DRAW bar 1.2 thick + 0.2 running clearance)
    plug space   44.7 .. 47.4   (2.7: a 2.4 plug rising 1.7 must clear the 1.2 bar, 2.4 + 1.7 = 4.1 = 1.4 + 2.7)
    floor        47.4 .. 48.2   (0.8)
    clearance    48.2 .. 48.4   (0.2)
    tile         48.4 .. 52.4   (4.0), map paper in a 0.3 recess, flush at 52.4; leaf top 52.5
The tiles interlock on 45-degree V tongues: every tile has a tongue on its +X and +Y sides (relieved 1.1 mm at the
corners) and a groove on its -X and -Y sides, so a tile slides in either axis with its tongue entering the next groove
head-on. The bed's -X and tail walls carry tongues, the head wall and the removable fore-edge rail carry grooves.
"""
from __future__ import annotations

import math

from build123d import Align, Axis, Cone, Face, Pos, Sphere, Wire, extrude

import kit
import layout as L
from kit import Label, Module, Node, Part, box, cyl

C = L.C
AXX, AXZ = L.LEAF_AXIS["x"], L.LEAF_AXIS["z"]
LEAF_AX = Axis((AXX, 0, AXZ), (0, -1, 0))

# ----------------------------------------------------------------------------- Z stack
Z0 = L.Z_FACE1            # 42.5
Z_BACK1 = 43.3            # back plate top / bar bottom
BAR_T = 1.2
Z_BAR1 = Z_BACK1 + BAR_T  # 44.5
Z_CH1 = 44.7              # channel ceiling
Z_FLOOR0 = 47.4
Z_FLOOR1 = 48.2
Z_TILE0, Z_TILE1 = 48.4, 52.4
Z_TOP = L.Z_LEAF1         # 52.5
ZC = (Z_TILE0 + Z_TILE1) / 2

# ----------------------------------------------------------------------------- tile bed
PITCH, TILE = L.TILE_PITCH, L.TILE
HALF = TILE / 2
GAP = (PITCH - TILE) / 2           # 0.15: tile face to cell boundary
BX0 = L.MAP_X0 - GAP               # 17.35  -X wall face
BX1 = L.MAP_X0 + 3 * PITCH + GAP   # 146.65 rail face
BY1 = L.MAP_Y1 + GAP               # 196.65 head wall face
BY0 = L.MAP_Y1 - 3 * PITCH - GAP   # 67.35  tail wall face
TONGUE = [(-0.2, ZC - 1.45), (0.85, ZC - 0.4), (0.85, ZC + 0.4), (-0.2, ZC + 1.45)]     # (u out of the face, z)
GROOVE = [(-0.6, ZC - 1.76), (0.70, ZC - 0.46), (0.70, ZC + 0.46), (-0.6, ZC + 1.76)]   # (u' into the face, z)
RELIEF = 1.1                       # tongues stop this short of each tile corner
RECESS = 0.3

# ----------------------------------------------------------------------------- plugs, bar, latch
PLUG_D, PLUG_H, PMAG_D, PMAG_H = L.PLUG["cup_d"], L.PLUG["h"], L.PLUG["magnet_d"], L.PLUG["magnet_h"]
LIFT = L.PLUG["travel"]
BORE_D = PLUG_D + 2 * L.CLEAR      # 6.5, in the frame and in the bar
PLUGS = [L.magnet_xy(6 + k) for k in range(3)]
TMAG_D, TMAG_H = 3.0, 2.0          # tile magnets Ø3 x 2 (D45; were 3 x 1.5); plug magnets stay 4 x 2
TMAG_Z1 = 51.3                     # as high as the 0.8 cap under the 0.3 paper recess allows
TMAG_Z0 = TMAG_Z1 - TMAG_H         # 49.3: 0.9 mm of tile under the pocket
CAP_Z1 = Z_TILE1 - RECESS          # 52.1

TRAVEL = L.DRAW_TRAVEL
CROSS = (22.0, 70.0, 143.5, 108.0)          # crossbar x0, y0, x1, y1
RAILS = [(64.0, 70.0), (100.0, 106.0)]
TAB = (66.0, 37.0, 104.0, 47.0)              # x0, y0, x1, y1 ; rises to 52.4
LUG = (106.0, 60.0, 112.0, 62.0)            # spring lug on the right rail
SPR = dict(x=109.0, z=46.5, y0=47.0, y1=60.0, od=3.4, wire=0.5)

PIN_Y, PIN_Z = 51.5, 48.0                   # keeper striker (Ø3, axis X), on the sprung slide
PIN_X0, PIN_X1 = 80.6, 89.4
HOOK_X0, HOOK_X1 = 82.7, 87.3
SL_CHEEKS = [(80.6, 82.4), (87.6, 89.4)]     # slide cheeks (carry the striker)
SL_FLANGES = [(79.6, 80.6), (89.4, 90.4)]    # slide flanges under the guide lips
SL_Y = (48.8, 55.8)                          # slide cheeks
SL_BRIDGE_Y = (53.8, 55.8)                   # slide bridge, beyond the lip tip
SL_TOP = PIN_Z + 1.5 + 1.2                   # 50.7
SL_HI = 3.8                                  # slide travel (+Y)
GD_X = (73.8, 95.8)                          # guide outer walls
GD_Y = (47.3, 62.3)
GD_TOP = 45.2
GD_WALL_TOP = 47.5                           # side walls rise higher to take the screws
GD_REAR_Y = (61.0, 62.3)
KSPR = dict(x=85.0, z=43.7, y0=SL_Y[1], y1=GD_REAR_Y[0], od=2.2, wire=0.25)
POCKET = (72.0, 47.0, 97.0, 62.55, 50.9)     # keeper pocket in the leaf: x0, y0, x1, y1, z1

# ----------------------------------------------------------------------------- fasteners
# M3 countersunk (DIN 7991 M3, head Ø6.0): face plate holes Ø3.4 with a Ø6.4 x 90 deg countersink at Z 40.
M3 = dict(d=3.0, dk=6.0, hole=3.4, csk=6.4, pilot=2.5)
# M2 countersunk (DIN 7991 M2, head Ø3.6): back plate holes Ø2.4 with a Ø3.8 countersink at Z 42.5.
M2 = dict(d=2.0, dk=3.6, hole=2.4, csk=3.8, pilot=1.6)
RAIL_SCREW_X = 8.8                            # head Ø6.0 spans X 5.8..11.8: inside the spine channel X 5.5..25.5
GUTTER_SCREWS = [(RAIL_SCREW_X, y) for y in (12.3, 45.0, 85.0, 125.0, 165.0, 205.0, 227.7)]   # M3 x 6, Z 40..46
GUIDE_SCREWS = [(76.6, 50.0), (76.6, 59.0), (93.2, 50.0), (93.2, 59.0)]                       # M3 x 6, Z 40..46
FACE_LEN = 6.0
RAIL_SCREWS = [(150.5, y) for y in (70.0, 110.0, 150.0, 190.0)]                              # M2 x 8, Z 42.5..50.5
# Back plate: snap-fitted (D44). Only the four rim screws at the latch end stay: a pull on the latched leaf comes down
# the hook into the DRAW bar, and the bar bears on the back plate, so there the plate is loaded away from the frame.
LATCH_SCREWS = [(40.0, 20.0), (125.0, 20.0), (30.0, 45.0), (130.0, 45.0)]                    # M2 x 6, Z 42.5..48.5
# Everywhere else the plate is held by snap lips along both long edges and located by press pegs where screws were.
PEGS = [(19.5, 85.0), (19.5, 130.0), (82.0, 130.0), (125.0, 130.0), (19.5, 180.0), (82.0, 185.0), (125.0, 185.0),
        (40.0, 215.0), (82.0, 225.0), (125.0, 215.0), (153.0, 40.0), (153.0, 130.0), (153.0, 225.0)]
PEG_D, PEG_H, PEG_HOLE_H = 2.0, 1.0, 1.3       # press pegs on the plate, size-for-size into Ø2 x 1.3 holes in the frame
SKIRT = 2.0                                    # frame band round the plate's long edges, Z 42.5..43.3
XS0, XS1 = AXX + SKIRT, 157.0 - SKIRT          # 17.0, 155.0: skirt inner faces
LIP_W, LIP_Z1 = 0.6, Z0 + 0.4                  # snap lip on each skirt, 0.6 into the opening, Z 42.5..42.9
PLATE_GAP = 0.1                                # plate edge to skirt and to lip
RAMP = math.radians(40.0)
LIP_UNDERCUT = math.radians(5.0)

# ----------------------------------------------------------------------------- hinge
PIN_D = 3.0
BORE_R = PIN_D / 2 + L.CLEAR_ROT            # 1.7
RING_R = BORE_R + 1.2                       # 2.9: hinge block ring, top at Z 52.4
R_EDGE = 4.5                                # leaf's spine-side edge, rounded about the axis
HI = 136.0                                  # leaf open angle: its top face rests on the gutter rail
BARREL = (L.COVER_HINGE["x"], L.COVER_HINGE["z"], L.COVER_HINGE["barrel_r"])
# (leaf knuckle band, block band, notch band, pin span) at the tail and the head
HINGES = [dict(kn=(3.0, 9.0), blk=(9.3, 15.3), notch=(9.0, 15.6), pin=(3.3, 15.0), bore=(2.0, 9.0), bblk=(9.0, 15.0)),
          dict(kn=(231.0, 237.0), blk=(224.7, 230.7), notch=(224.4, 231.0), pin=(225.0, 236.7), bore=(231.0, 238.0),
               bblk=(225.0, 231.0))]
NOTCH_X = 17.5

# ----------------------------------------------------------------------------- helpers
def prism_xz(pts, y0, y1):
    f = Face(Wire.make_polygon([(x, y0, z) for x, z in pts], close=True))
    return extrude(f, amount=y1 - y0, dir=(0, 1, 0))


def prism_yz(pts, x0, x1):
    f = Face(Wire.make_polygon([(x0, y, z) for y, z in pts], close=True))
    return extrude(f, amount=x1 - x0, dir=(1, 0, 0))


def ycyl(x, z, r, y0, y1):
    return cyl((x, y0, z), (x, y1, z), 2 * r)


def zcyl(x, y, z0, z1, d):
    return cyl((x, y, z0), (x, y, z1), d)


def fuse_all(shapes):
    out = shapes[0]
    for s in shapes[1:]:
        out = out.fuse(s)
    return out


def isect(a, b):
    r = a.intersect(b)
    if isinstance(r, (list, tuple)):
        return fuse_all(list(r)) if len(r) else None
    return r


def cut_all(base, shapes):
    for s in shapes:
        base = base.cut(s)
    return base


def vol(a, b):
    try:
        r = a.intersect(b)
    except Exception:
        return float("nan")
    if r is None:
        return 0.0
    return sum(c.volume for c in r) if isinstance(r, (list, tuple)) else r.volume


def csk_screw(x, y, z_head, sz, length, up=True):
    """Countersunk screw, head flush at z_head, shank pointing +Z (up) or -Z."""
    h = (sz["dk"] - sz["d"]) / 2
    sg = 1 if up else -1
    head = Cone(sz["dk"] / 2, sz["d"] / 2, h, align=(Align.CENTER, Align.CENTER, Align.MIN))
    if not up:
        head = head.rotate(Axis.X, 180)
    head = Pos(x, y, z_head) * head
    z1 = z_head + sg * length
    return head.fuse(zcyl(x, y, min(z_head, z1), max(z_head, z1), sz["d"]))


def csk_hole(x, y, z_face, sz, z_far, up=True):
    """Clearance hole with a 90 deg countersink opening at z_face (hole runs toward z_far)."""
    h = (sz["csk"] - sz["hole"]) / 2
    cone = Cone(sz["csk"] / 2, sz["hole"] / 2, h, align=(Align.CENTER, Align.CENTER, Align.MIN))
    if not up:
        cone = cone.rotate(Axis.X, 180)
    sg = 1 if up else -1
    cut = (Pos(x, y, z_face) * cone).fuse(zcyl(x, y, min(z_face, z_far), max(z_face, z_far), sz["hole"]))
    return cut.fuse(zcyl(x, y, z_face - sg * 0.1, z_face, sz["csk"]))


def face_cuts():
    return [csk_hole(x, y, L.Z_FACE0, M3, Z0 + 0.1) for x, y in GUTTER_SCREWS + GUIDE_SCREWS]


def polar(r, deg):
    a = math.radians(deg)
    return (AXX + r * math.cos(a), AXZ + r * math.sin(a))


# edge features: tongue/groove prisms. axis "x": edge runs along Y at face X = f ; axis "y": edge runs along X at Y = f
def tongue(axis, f, s, a0, a1):
    pts = [(f + s * u, z) for u, z in TONGUE]
    return prism_xz(pts, a0, a1) if axis == "x" else prism_yz(pts, a0, a1)


def groove(axis, f, s, a0, a1):
    """s = direction INTO the part that carries the groove."""
    pts = [(f + s * u, z) for u, z in GROOVE]
    return prism_xz(pts, a0, a1) if axis == "x" else prism_yz(pts, a0, a1)


# ----------------------------------------------------------------------------- tiles
def tile_rect(t):
    cx, cy = L.cell_centre(t % 3, t // 3)
    return cx - HALF, cy - HALF, cx + HALF, cy + HALF


def make_tile(t):
    x0, y0, x1, y1 = tile_rect(t)
    s = box(x0, y0, Z_TILE0, x1, y1, Z_TILE1)
    s = s.fuse(tongue("x", x1, +1, y0 + RELIEF, y1 - RELIEF))
    s = s.fuse(tongue("y", y1, +1, x0 + RELIEF, x1 - RELIEF))
    s = s.cut(groove("x", x0, +1, y0 - 1, y1 + 1))
    s = s.cut(groove("y", y0, +1, x0 - 1, x1 + 1))
    s = s.cut(box(x0 + 1.2, y0 + 1.2, CAP_Z1, x1 - 1.2, y1 - 1.2, Z_TILE1 + 1))
    if t >= 6:
        mx, my = L.magnet_xy(t)
        s = s.cut(zcyl(mx, my, TMAG_Z0, CAP_Z1 + 0.5, TMAG_D))
    return s


# ----------------------------------------------------------------------------- frame and layers
def n_hi():
    a = math.radians(HI)
    return (-math.sin(a), math.cos(a)), (math.cos(a), math.sin(a))   # top-face normal and direction at HI


def clip_halfplane(poly, nrm, c):
    """Keep the part of polygon `poly` (x, z) where (p - axis) . nrm >= c."""
    f = lambda p: (p[0] - AXX) * nrm[0] + (p[1] - AXZ) * nrm[1] - c
    out = []
    for i in range(len(poly)):
        a, b = poly[i], poly[(i + 1) % len(poly)]
        fa, fb = f(a), f(b)
        if fa >= 0:
            out.append(a)
        if (fa >= 0) != (fb >= 0):
            t = fa / (fa - fb)
            out.append((a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])))
    return out


def notch_cut(band):
    a, b = band
    return ycyl(AXX, AXZ, RING_R + 0.3, a, b).fuse(box(3.0, a, Z0 - 1, NOTCH_X, b, Z_TOP + 1))


def make_frame():
    body = box(AXX, 3.0, Z_BACK1, 157.0, 237.0, Z_TOP)
    qr = isect(ycyl(AXX, AXZ, R_EDGE, 3.0, 237.0), box(AXX - R_EDGE - 1, 3.0, Z0, AXX, 237.0, Z_TOP))
    body = body.fuse(qr)
    cuts = [
        box(16.0, 66.0, Z_FLOOR0, 152.75, 198.0, Z_FLOOR1 + 0.001),            # floor pocket (runs under the rail)
        box(BX0, BY0, Z_FLOOR1, BX1, BY1, Z_TOP + 1),                           # tile bed
        box(BX1, 61.75, Z_FLOOR0, 152.75, 202.25, Z_TOP + 1),                   # removable rail seat
    ]
    body = cut_all(body, cuts)
    # bed walls: tongues on the -X and tail walls, groove in the head wall
    body = body.fuse(tongue("x", BX0, +1, BY0, BY1))
    body = body.fuse(tongue("y", BY0, +1, BX0, BX1))
    body = body.cut(groove("y", BY1, +1, BX0 - 0.5, BX1))
    c, cs = L.CLEAR, L.CLEAR_SHORT   # rails: short sliding fit; crossbar ends, tab and lug keep 0.25 so only the rails guide
    x0, y0, x1, y1 = CROSS
    t0, ty0, t1, ty1 = TAB
    lx0, ly0, lx1, ly1 = LUG
    cuts = [
        box(x0 - c, y0 - TRAVEL - c, Z_BACK1 - 0.01, x1 + c, y1 + c, Z_CH1),             # crossbar channel
        *[box(a - cs, ty0 - TRAVEL - c, Z_BACK1 - 0.01, b + cs, y0 + 1, Z_CH1) for a, b in RAILS],  # the rails guide the DRAW bar
        box(t0 - c, ty0 - TRAVEL - c, Z_BACK1 - 0.01, t1 + c, ty1, Z_TOP + 1),           # tab slot (home stop at ty1)
        box(lx0 - c, ly0 - TRAVEL - c, Z_BACK1 - 0.01, lx1 + c, ly1 + c, 48.85),         # spring lug
        ycyl(SPR["x"], SPR["z"], 3.9 / 2, SPR["y0"] - 0.25, ly1),                        # spring bore
        box(POCKET[0], POCKET[1], Z_BACK1 - 0.01, POCKET[2], POCKET[3], POCKET[4]),       # keeper pocket
        box(HOOK_X0 - 0.3, ty1 - 2 - TRAVEL - c, Z_BACK1 - 0.01, HOOK_X1 + 0.3, PIN_Y + 2.3, 48.65),  # hook travel
    ]
    for px, py in PLUGS:
        cuts.append(zcyl(px, py, Z_CH1 - 0.1, Z_FLOOR0 + 0.01, BORE_D))                  # plug bore
        cuts.append(box(px + 2.4, py - 0.9, Z_CH1, px + 13.2, py + 0.9, Z_FLOOR0 + 0.01))  # return finger slot
    for mx, my in L.CLOSURE_MAGNETS:
        cuts.append(zcyl(mx, my, 48.7, Z_TOP + 1, 6.0))
    body = cut_all(body, cuts)
    body = body.fuse(snap_skirts())
    for h in HINGES:
        body = body.cut(notch_cut(h["notch"])).cut(ycyl(AXX, AXZ, BORE_R, *h["bore"]))
    cuts = [zcyl(x, y, Z_BACK1 - 0.05, Z_BACK1 + PEG_HOLE_H, PEG_D) for x, y in PEGS]
    cuts += [zcyl(x, y, Z_BACK1 - 0.05, Z0 + 6.0 + 0.3, M2["pilot"]) for x, y in LATCH_SCREWS]
    cuts += [zcyl(x, y, Z_BACK1 - 0.05, Z_FLOOR0 + 0.05, M2["hole"]) for x, y in RAIL_SCREWS]
    return cut_all(body, cuts)


def snap_skirts():
    """Frame bands under the back plate's two long edges, each with a snap lip along its foot. The plate's edges are
    rebated so its upper half runs over the lip: hook one long edge under its lip, bow the plate ~5 mm and press the
    other edge home. The frame prints top face down, so each lip is a 0.6 mm overhang on the last layers."""
    out = []
    for xa, xb, xl in ((AXX, XS0, (XS0, XS0 + LIP_W)), (XS1, 157.0, (XS1 - LIP_W, XS1))):
        out.append(box(xa, 3.0, Z0, xb, 237.0, Z_BACK1 + 0.01))
        out.append(box(xl[0], 3.0, Z0, xl[1], 237.0, LIP_Z1))
    return fuse_all(out)


def make_back():
    """Back plate, snap-fitted between the frame's skirts: a 0.4 mm flange each side over the lips, pegs on top."""
    g = PLATE_GAP
    b = box(XS0 + g, 3.0, LIP_Z1, XS1 - g, 237.0, Z_BACK1)
    b = b.fuse(box(XS0 + LIP_W + g, 3.0, Z0, XS1 - LIP_W - g, 237.0, LIP_Z1 + 0.01))
    b = b.fuse(fuse_all([zcyl(x, y, Z_BACK1 - 0.01, Z_BACK1 + PEG_H, PEG_D) for x, y in PEGS]))
    b = b.cut(box(POCKET[0], TAB[1] - 2 - TRAVEL - 0.5, Z0 - 1, POCKET[2], POCKET[3], Z_BACK1 + 1))
    for h in HINGES:
        b = b.cut(notch_cut(h["notch"]))
    for x, y in LATCH_SCREWS + RAIL_SCREWS:
        b = b.cut(csk_hole(x, y, Z0, M2, Z_BACK1 + 0.1))
    return b


def make_floor():
    """Captive: it slides in along -X under the bed walls' 1.35 mm overhang on three sides, and the removable rail
    sits on its +X edge."""
    f = box(16.25, 66.25, Z_FLOOR0, 152.5, 197.75, Z_FLOOR1)
    return cut_all(f, [zcyl(x, y, Z_FLOOR0 - 0.1, Z_FLOOR1 + 0.1, M2["hole"]) for x, y in RAIL_SCREWS])


def make_rail():
    r = box(BX1, 61.75, Z_FLOOR1, 152.75, 202.25, Z_TOP)
    r = r.cut(groove("x", BX1, +1, 61.0, 203.0))
    return cut_all(r, [zcyl(x, y, Z_FLOOR1 - 0.1, Z0 + 8.0 + 0.3, M2["pilot"]) for x, y in RAIL_SCREWS])


# ----------------------------------------------------------------------------- plugs and fingers
def make_cup(px, py):
    c = zcyl(px, py, Z_BACK1, Z_BACK1 + PLUG_H, PLUG_D)
    c = c.cut(zcyl(px, py, Z_BACK1 + PLUG_H - PMAG_H, Z_BACK1 + PLUG_H + 1, PMAG_D))
    return c.cut(box(px + PMAG_D / 2 - 0.01, py - 0.9, Z_BACK1 + PLUG_H - 0.8, px + 4, py + 0.9, Z_BACK1 + PLUG_H + 1))


def make_finger(px, py):
    top = Z_BACK1 + PLUG_H                    # 45.7
    beam = box(px + 2.1, py - 0.7, top - 0.8, px + 13.0, py + 0.7, top)
    return beam.fuse(box(px + 11.0, py - 0.7, Z_CH1, px + 13.0, py + 0.7, top))


# ----------------------------------------------------------------------------- DRAW bar, hook, keeper
def make_bar():
    x0, y0, x1, y1 = CROSS
    t0, ty0, t1, ty1 = TAB
    s = fuse_all([box(x0, y0, Z_BACK1, x1, y1, Z_BAR1),
                  *[box(a, ty0, Z_BACK1, b, y0 + 0.5, Z_BAR1) for a, b in RAILS],
                  box(t0, ty0, Z_BACK1, t1, ty1, Z_TILE1),
                  box(*LUG[:2], Z_BACK1, *LUG[2:], 48.6)])
    for px, py in PLUGS:
        s = s.cut(zcyl(px, py, Z_BACK1 - 1, Z_BAR1 + 1, BORE_D))
    s = s.cut(hook_seat())
    # finger grooves across the tab top
    for i in range(5):
        gy = ty0 + 2.0 + 1.5 * i
        s = s.cut(box(t0 + 3, gy - 0.4, Z_TILE1 - 0.4, t1 - 3, gy + 0.4, Z_TILE1 + 1))
    return s


def hook_seat():
    return box(HOOK_X0, TAB[3] - 3.0, Z_BACK1, HOOK_X1, TAB[3], 48.4)


def make_hook():
    """PETG hook block glued into the tab's seat; printed on its side so the ramp needs no support."""
    y_t = PIN_Y + 2.0                                   # lip tip, 2 mm past the striker's centreline
    y_r = PIN_Y - 1.8                                   # hook body face toward the striker
    top_tip = 46.47                                     # lip top at the tip: >= 0.19 under the striker everywhere
    bot_tip = top_tip - 0.8
    z_min = 42.65
    y_ramp0 = y_t - (bot_tip - z_min) / math.tan(RAMP)
    top_root = top_tip - (y_t - y_r) * math.tan(LIP_UNDERCUT)
    pts = [(TAB[3] - 3.0, z_min), (y_ramp0, z_min), (y_t, bot_tip), (y_t, top_tip), (y_r, top_root),
           (y_r, 48.4), (TAB[3] - 3.0, 48.4)]
    return prism_yz(pts, HOOK_X0, HOOK_X1)


def make_slide():
    """Sprung keeper slide: two cheeks carrying the striker, flanges under the guide lips, a bridge behind the lip."""
    parts = [box(a, SL_Y[0], Z0, b, SL_Y[1], SL_TOP) for a, b in SL_CHEEKS]
    parts += [box(a, SL_Y[0], Z0, b, SL_Y[1], 43.7) for a, b in SL_FLANGES]
    parts.append(box(SL_CHEEKS[0][0], SL_BRIDGE_Y[0], Z0, SL_CHEEKS[1][1], SL_BRIDGE_Y[1], 44.5))
    k = fuse_all(parts)
    return k.cut(cyl((PIN_X0, PIN_Y, PIN_Z), (PIN_X1, PIN_Y, PIN_Z), PIN_D))


def make_guide():
    """Fixed guide on the face plate: side walls with lips over the slide flanges, front stops, rear spring wall."""
    (w0, w1), (y0, y1) = GD_X, GD_Y
    parts = [box(w0, y0, Z0, 79.35, y1, GD_WALL_TOP), box(90.65, y0, Z0, w1, y1, GD_WALL_TOP),
             box(79.35, SL_Y[0] + 0.25, 43.95, 80.35, GD_REAR_Y[0], GD_TOP),          # lips over the flanges
             box(89.65, SL_Y[0] + 0.25, 43.95, 90.65, GD_REAR_Y[0], GD_TOP),
             box(79.35, y0, Z0, 80.5, SL_Y[0], GD_TOP), box(89.5, y0, Z0, 90.65, SL_Y[0], GD_TOP),   # front stops
             box(w0, GD_REAR_Y[0], Z0, w1, GD_REAR_Y[1], GD_TOP)]                       # rear wall
    g = fuse_all(parts)
    return cut_all(g, [zcyl(x, y, Z0 - 0.1, Z0 + FACE_LEN - 2.5 + 0.3, M3["pilot"]) for x, y in GUIDE_SCREWS])


# ----------------------------------------------------------------------------- hinge rail
def make_gutter():
    """Fixed rail on the face plate along the leaf's spine edge. Its upper face lies in the plane of the leaf's top
    face at the open angle HI, so the opened leaf rests on it along the whole length (the open stop). It stays
    0.3 outside the leaf's rounded edge (R 4.5 about the axis) and 0.2 clear of the cover's hinge barrels, and it
    carries the two hinge blocks (a ring round each pin on a stem), where the pins are pressed in."""
    nrm, _ = n_hi()
    sq = [(3.0, Z0), (AXX - 0.3, Z0), (AXX - 0.3, Z_TOP), (3.0, Z_TOP)]
    pts = clip_halfplane(sq, nrm, 3.0)
    rail = prism_xz(pts, 3.0, 237.0)
    rail = rail.cut(ycyl(AXX, AXZ, R_EDGE + 0.3, 0, 240))
    bx, bz, br = BARREL
    rail = rail.cut(ycyl(bx, bz, br + 0.2, 0, 240))
    for h in HINGES:
        a, b = h["blk"]
        blk = ycyl(AXX, AXZ, RING_R, a, b).fuse(box(AXX - 2.2, a, Z0, AXX + 2.2, b, AXZ))
        rail = rail.fuse(blk).cut(ycyl(AXX, AXZ, PIN_D / 2, *h["bblk"]))
    return cut_all(rail, [zcyl(x, y, Z0 - 0.1, Z0 + FACE_LEN - 2.5 + 0.3, M3["pilot"]) for x, y in GUTTER_SCREWS])


# ----------------------------------------------------------------------------- build
def build() -> kit.Module:
    P = []
    lf = dict(node="leaf")
    P.append(Part("leaf_back", make_back(), color=C["parchment"], name="Leaf back plate", material="PLA matte, parchment",
                  tol=0.15, ang=0.5, **lf))
    P.append(Part("leaf_frame", make_frame(), color=C["parchment"], name="Leaf frame (bed, bores, channel)",
                  material="PLA matte, parchment", tol=0.1, ang=0.4, **lf))
    P.append(Part("leaf_floor", make_floor(), color=C["parchment"], name="Leaf floor (tile slide sheet)",
                  material="PLA matte, parchment", tol=0.15, ang=0.5, **lf))
    P.append(Part("leaf_rail", make_rail(), color=C["parchment"], name="Removable side rail (fore edge)",
                  material="PLA matte, parchment", **lf))
    for t in range(1, 9):
        node = f"tile{t}"
        P.append(Part(f"leaf_tile{t}", make_tile(t), node=node, color=C["ivory"], name=f"Map tile {t}",
                      material="PLA matte, Page Ivory"))
        x0, y0, x1, y1 = tile_rect(t)
        P.append(Part(f"leaf_paper{t}", box(x0 + 1.2, y0 + 1.2, CAP_Z1, x1 - 1.2, y1 - 1.2, Z_TILE1), node=node,
                      color=C["paper"], name=f"Map paper {t}", material="adhesive paper", role="paper", check=False))
        if t >= 6:
            mx, my = L.magnet_xy(t)
            P.append(Part(f"leaf_tile{t}_magnet", zcyl(mx, my, TMAG_Z0, TMAG_Z1, TMAG_D), node=node, color=C["magnet"],
                          name=f"Tile {t} magnet 3x2", material="neodymium magnet", role="hardware", metal=True,
                          touches=(f"leaf_tile{t}",)))
            P.append(Part(f"leaf_tile{t}_cap", zcyl(mx, my, TMAG_Z1, CAP_Z1, TMAG_D), node=node, color=C["ivory"],
                          name=f"Tile {t} magnet cap", material="PLA, glued", touches=(f"leaf_tile{t}", f"leaf_tile{t}_magnet")))
    for k, (px, py) in enumerate(PLUGS):
        node = f"plug{k}"
        P.append(Part(f"leaf_plug{k}_cup", make_cup(px, py), node=node, color=C["petg"], name=f"Plug {k + 1} cup",
                      material="PETG"))
        P.append(Part(f"leaf_plug{k}_magnet", zcyl(px, py, Z_BACK1 + PLUG_H - PMAG_H, Z_BACK1 + PLUG_H, PMAG_D),
                      node=node, color=C["magnet"], name=f"Plug {k + 1} magnet 4x2", material="N52 magnet",
                      role="hardware", metal=True, touches=(f"leaf_plug{k}_cup",)))
        P.append(Part(f"leaf_finger{k}", make_finger(px, py), node=node, color=C["petg"],
                      name=f"Plug {k + 1} return finger", material="PETG flexure", role="spring", check=False))
    P.append(Part("leaf_draw_bar", make_bar(), node="draw", color=C["bronze"], name="DRAW bar and tab",
                  material="PETG, bronze", tol=0.1, ang=0.4))
    P.append(Part("leaf_draw_hook", make_hook(), node="draw", color=C["petg"], name="DRAW latch hook",
                  material="PETG", touches=("leaf_draw_bar",)))
    sp = kit.spring((SPR["x"], SPR["y0"], SPR["z"]), (SPR["x"], SPR["y1"], SPR["z"]), SPR["od"], SPR["wire"], 8)
    P.append(Part("leaf_draw_spring", sp, node="leaf_draw_spring", color=C["steel"], name="DRAW return spring",
                  material="spring steel", role="spring", metal=True, check=False, tol=0.2, ang=0.8))
    P.append(Part("leaf_keeper_guide", make_guide(), color=C["petg"], name="Keeper guide (on the face plate)",
                  material="PETG"))
    P.append(Part("leaf_keeper_slide", make_slide(), node="leaf_keeper", color=C["petg"], name="Keeper slide",
                  material="PETG"))
    P.append(Part("leaf_keeper_pin", cyl((PIN_X0, PIN_Y, PIN_Z), (PIN_X1, PIN_Y, PIN_Z), PIN_D), node="leaf_keeper",
                  color=C["steel"], name="Keeper striker pin Ø3", material="steel", role="hardware", metal=True,
                  touches=("leaf_keeper_slide",)))
    ksp = kit.spring((KSPR["x"], KSPR["y0"], KSPR["z"]), (KSPR["x"], KSPR["y1"], KSPR["z"]), KSPR["od"], KSPR["wire"], 5)
    P.append(Part("leaf_keeper_spring", ksp, node="leaf_keeper_spring", color=C["steel"], name="Keeper spring",
                  material="spring steel", role="spring", metal=True, check=False, tol=0.2, ang=0.8))
    P.append(Part("leaf_gutter", make_gutter(), color=C["parchment"], name="Gutter rail (open stop) with hinge blocks",
                  material="PETG", tol=0.1, ang=0.4))
    for i, h in enumerate(HINGES):
        P.append(Part(f"leaf_hinge_pin{i}", ycyl(AXX, AXZ, PIN_D / 2, *h["pin"]), color=C["steel"],
                      name=f"Leaf hinge pin {i + 1} (Ø3)", material="steel", role="hardware", metal=True,
                      touches=("leaf_gutter",)))
    for i, (mx, my) in enumerate(L.CLOSURE_MAGNETS):
        P.append(Part(f"leaf_closure_magnet{i}", zcyl(mx, my, 48.7, 51.7, 6.0), node="leaf", color=C["magnet"],
                      name=f"Closure magnet 6x3 ({i + 1})", material="N52 magnet", role="hardware", metal=True,
                      touches=("leaf_frame",)))
        P.append(Part(f"leaf_closure_cap{i}", zcyl(mx, my, 51.7, Z_TOP, 6.0), node="leaf", color=C["parchment"],
                      name=f"Closure magnet cap ({i + 1})", material="PLA, glued",
                      touches=("leaf_frame", f"leaf_closure_magnet{i}")))

    for i, (x, y) in enumerate(GUTTER_SCREWS):
        P.append(Part(f"leaf_gutter_screw{i}", csk_screw(x, y, L.Z_FACE0, M3, FACE_LEN), color=C["steel"],
                      name=f"Gutter rail screw M3x6 ({i + 1})", material="steel", role="hardware", metal=True,
                      touches=("leaf_gutter", "shell_face"), tol=0.05, ang=0.3))
    for i, (x, y) in enumerate(GUIDE_SCREWS):
        P.append(Part(f"leaf_guide_screw{i}", csk_screw(x, y, L.Z_FACE0, M3, FACE_LEN), color=C["steel"],
                      name=f"Keeper guide screw M3x6 ({i + 1})", material="steel", role="hardware", metal=True,
                      touches=("leaf_keeper_guide", "shell_face"), tol=0.05, ang=0.3))
    for i, (x, y) in enumerate(LATCH_SCREWS):
        P.append(Part(f"leaf_layer_screw{i}", csk_screw(x, y, Z0, M2, 6.0), node="leaf", color=C["steel"],
                      name=f"Back plate latch-end screw M2x6 ({i + 1})", material="steel", role="hardware", metal=True,
                      touches=("leaf_back", "leaf_frame"), tol=0.05, ang=0.3))
    for i, (x, y) in enumerate(RAIL_SCREWS):
        P.append(Part(f"leaf_rail_screw{i}", csk_screw(x, y, Z0, M2, 8.0), node="leaf", color=C["steel"],
                      name=f"Side rail screw M2x8 ({i + 1})", material="steel", role="hardware", metal=True,
                      touches=("leaf_back", "leaf_frame", "leaf_floor", "leaf_rail"), tol=0.05, ang=0.3))

    nodes = [Node("leaf_draw_spring", "leaf", "stretch", (SPR["x"], SPR["y0"], SPR["z"]), (0, 1, 0), "draw",
                  -1.0 / (SPR["y1"] - SPR["y0"]), 0.0, TRAVEL),
             Node("leaf_keeper", None, "prismatic", axis=(0, 1, 0), var="keeper"),
             Node("leaf_keeper_spring", None, "stretch", (KSPR["x"], KSPR["y1"], KSPR["z"]), (0, 1, 0), "keeper",
                  -1.0 / (KSPR["y1"] - KSPR["y0"]), 0.0, SL_HI)]
    vars_ = {"leaf": {"hi": HI},
             "keeper": dict(lo=0, hi=SL_HI, unit="mm", doc="leaf keeper slide pushed toward the head (+Y) by the hook's "
                                                         "ramp as the leaf closes; its spring returns it")}
    up = {"plug0": LIFT, "plug1": LIFT, "plug2": LIFT}
    poses = {
        "p1_tile1_half": {"tile1_dx": -21.5},
        "p1_tile1_moved": {"tile1_dx": -43.0},
        "p1_tile3_half": {"tile3_dy": 21.5},
        "p1_tile4_half": {"tile1_dx": -43.0, "tile4_dy": 21.5},
        "p1_tile2_half": {"tile1_dx": -43.0, "tile2_dx": -21.5},
        "p1_plugs_up": dict(up),
        "p1_draw_half": {**up, "draw": TRAVEL / 2},
        "p1_relatch_scrambled": {"cover": 199, "leaf": 1.0, "keeper": 3.5},
        "p1_leaf_30": {**up, "cover": 199, "draw": TRAVEL, "leaf": 30},
        "p1_leaf_90": {**up, "cover": 199, "draw": TRAVEL, "leaf": 90},
        "p1_leaf_open_drawn": {**up, "cover": 199, "draw": TRAVEL, "leaf": "hi"},
    }
    labels = [
        Label("leaf_title1", "A SURVEY OF THE", (82.0, 221.0, Z_TOP), (0, 0, 1), (0, 1, 0), 5.0, node="leaf", font="caps"),
        Label("leaf_title2", "WRENFIELD GROUNDS", (82.0, 210.0, Z_TOP), (0, 0, 1), (0, 1, 0), 6.0, node="leaf", font="caps"),
        Label("leaf_draw", "DRAW", ((TAB[0] + TAB[2]) / 2, TAB[1] + 4.5, Z_TILE1), (0, 0, 1), (0, 1, 0), 3.5,
              node="draw", color=C["gilt"], font="caps"),
        Label("leaf_signature", "E · HARROW · MDCCCXCIX", (82.0, 57.0, Z_TOP), (0, 0, 1), (0, 1, 0), 3.5, node="leaf", font="serif"),
    ]
    return Module("leaf", parts=P, nodes=nodes, labels=labels, poses=poses, vars=vars_, notes=list(NOTES),
                  face_cuts=face_cuts())


NOTES = [
    "DEVIATION: hinge rebuilt about the lowered LEAF_AXIS (X 15, Z 49.5). Two straight Ø3 steel pins (Y 3.3..15.0 and "
    "225.0..236.7) are pressed into ring blocks on the gutter rail (ring R 2.9 to Z 52.4 on a stem to the face plate) and "
    "turn in Ø3.4 bores in the leaf's end knuckles (Y 3..9, 231..237); each pin goes in through a Ø3.4 hole in the leaf's "
    "head or tail edge, which is closed with a glued plug. The leaf is notched round each block (radius 3.2, and X < 17.5). "
    "Its spine-side edge is rounded R 4.5 about the axis: anything further out on the spine side would swing down into the "
    "face plate. Nothing of the module stands above Z 52.5 when closed.",
    "DEVIATION: leaf open angle hi = 136 deg (Module.vars), so the standard poses use leaf = hi. It is set by the cover: at "
    "136 the leaf's top face is 0.40 mm from the open cover's hinge barrels, the cover and the spine (measured against "
    "shell.py with the cover at 199); at 136.5 that gap would be 0.30. The leaf leans back like a reading stand with "
    "Harrow's note toward the player.",
    "DEVIATION: open stop: the gutter rail's upper face lies in the plane of the leaf's top face at 136 deg, so the opened "
    "leaf rests on it along the full length (Y 3..237). The contact band is 3.7 mm wide, centred about 6.3 mm from the "
    "axis. It carries the leaf's weight (about 1.5 N at about 70 mm, so roughly 17 N in all) and any push on the open "
    "leaf at about 23:1: a 10 N push at the fore edge puts about 230 N on the rail face (about 0.3 MPa over the band) and "
    "the same 230 N back through the two pins (about 6 MPa bearing in the PETG blocks and the PLA knuckles). The rail "
    "must be screwed or glued to the face plate along its length. These loads are estimates; not rig-tested.",
    "DEVIATION: the leaf stack is 0.8 back + 1.4 bar channel + 2.7 plug space + 0.8 floor + 0.2 clearance + 4.0 tile "
    "= 9.9 mm (leaf top 52.5, tile top 52.4); layout's 2.6 plug space is 0.1 short because a 2.4 plug lifting 1.7 "
    "must clear a bar that it fully engages (2.4 + 1.7 = 4.1 = 1.4 + 2.7). The DRAW bar is 1.2 thick in its 1.4 channel.",
    "DEVIATION: tile magnets are Ø3 x 2 (D45, were Ø3 x 1.5 for D42; plug magnets stay 4 x 2), capped under 0.8 mm "
    "of PLA below the 0.3 paper recess (Z 49.3..51.3), with 0.9 mm of tile under the pocket and at least 7 mm to any "
    "tile edge. Magnet centre to plug-magnet centre: 5.60 mm before the lift, 3.90 mm when lifted. By a dipole "
    "estimate, if both tile and plug magnets are N35 (the likely grade of unlabelled magnets) the seated pull is roughly "
    "0.75 N and the pull at the start of the lift roughly 0.23 N, about what the 3 x 1.5 N52 pair gave; if both are N52, "
    "roughly 1.1 N and 0.35 N. Both are estimates for the rig to measure; the gap is tuned there.",
    "DEVIATION: the plug return fingers are separate PETG flexures (0.8 x 1.4 x 11 mm beam, root glued in a slot in "
    "the frame), not frame material: the frame is PLA (design rule 6) and a rigid finger above the plug leaves no room "
    "for the lift. Each tip sits in a notch in its cup's rim, flush with the cup top, so it stays under the floor when "
    "lifted and keeps the cup from turning. Modelled as a spring part riding with its plug.",
    "DEVIATION: latch (D37): the DRAW bar carries a PETG hook block (printed on its side, glued into a seat in the tab) "
    "whose lip reaches 2 mm past the centreline of a Ø3 steel striker; release travel 7 mm. The striker now sits on a "
    "sprung PETG slide (node leaf_keeper, variable keeper 0..3.8 mm along +Y), held down by the lips of a fixed guide on "
    "the face plate and pushed toward the hook against two front stops by a light steel spring. Closing the leaf, the "
    "lip's 40 deg underside ramps the striker aside (up to 3.5 mm) instead of the bar, so the leaf latches whatever "
    "the tiles are doing and design rule 1 holds. The lip top rises 5 deg toward its tip, so a pull on a latched leaf "
    "presses the striker down and toward its stops, square to nothing the slide can do: it cannot be back-driven.",
    "DEVIATION: service override: the old D41 pin from the back cannot reach this keeper (the tail drawer is under it). "
    "The leaf's override is instead a card carrying three magnets, laid on the map over the three marked spots: it lifts "
    "the three plugs and frees DRAW, with no hole anywhere.",
    "DEVIATION: tiles have V tongues (45 deg, 0.85 proud, 0.8 tip) on +X/+Y and grooves (0.7 deep, 0.15 normal "
    "clearance) on -X/-Y; tongues stop 1.1 mm short of the corners so a sliding tongue never meets a crossing one. The "
    "fore-edge rail (X 146.65..152.75) is the removable one: rows load by sliding in along -X.",
    "DEVIATION: fastening (all countersunk, all heads flush). Gutter rail: 7 x M3x6 up from the face plate's "
    "underside at X 8.8, Y 12.3, 45, 85, 125, 165, 205, 227.7 (the end two sit under the hinge blocks and take the pins' "
    "pull), into Ø2.5 pilots in the PETG rail; the face plate gets Ø3.4 holes with Ø6.4 countersinks flush at Z 40 "
    "(face_cuts), over the open spine channel and tail zone, clear of the tray wall top and the spine partition. Keeper "
    "guide: 4 x M3x6 the same way at (76.6, 50), (76.6, 59), (93.2, 50), (93.2, 59), into its side walls (widened to "
    "X 73.8..79.35 and 90.65..95.8, raised to Z 47.5; the DRAW rails moved out to X 64..70 and 100..106 to make room). "
    "Leaf layers (D44): the back plate snaps in. The frame has a 2 mm skirt down to Z 42.5 along both long edges "
    "(X 15..17 and 155..157) with a 0.6 x 0.4 mm lip at its foot; the plate's edges are rebated so a 0.4 mm flange "
    "runs over each lip (0.1 mm play, at least 0.4 mm engagement). Fit it by hooking one long edge under its lip, "
    "bowing the plate about 5 mm (0.1% strain) and pressing the other edge home; prise it out from the fore edge. "
    "Thirteen Ø2 x 1.0 press pegs on the plate, in Ø2 x 1.3 holes in the frame where the bed and head-end screws "
    "were, keep the middle flat and stop it sliding. Four M2x6 countersunk screws stay at the latch end, at (40, 20), "
    "(125, 20), (30, 45) and (130, 45), because a pull on the latched leaf comes down the hook into the DRAW bar and the "
    "bar bears on the back plate there, loading the plate away from the frame: a snap must not carry a lock load. "
    "All clear of the DRAW bar's travel, the plug bores and fingers, the keeper pocket, the closure magnets and the "
    "hinge notches. The floor is captive "
    "(it slides in under the bed walls' 1.35 mm overhang and runs under the rail). The removable fore-edge rail is "
    "held by 4 x M2x8 from the back at X 150.5, Y 70, 110, 150, 190, through the back plate, frame and floor into "
    "Ø1.6 pilots in the rail: invisible when the book is closed, and under Harrow's back-of-leaf note sheet when it "
    "is open, so for service that sheet is a replaceable sticker.",
    "REQUEST: layout: the 11 face-plate screws (gutter rail and keeper guide) necessarily occupy Z 40..42.5 inside the "
    "face plate, so check.py reports them OUTSIDE ENVELOPE; please add two leaf envelope boxes (x0, y0, z0, x1, y1, "
    "z1): (5.5, 9.0, 40.0, 12.1, 231.0, 42.5) for the rail screws and (73.3, 46.7, 40.0, 96.5, 62.3, 42.5) for the "
    "guide screws. They touch nothing but the face plate's own countersinks (selftest), and nothing of them is below Z 40.",
    "DEVIATION: printing: the frame prints top face down (channel, bores and pockets open upward). The DRAW bar prints "
    "flat; the hook block, keeper slide and guide print on their sides or flat without supports. Tiles print face up.",
]


# ----------------------------------------------------------------------------- selftest
def selftest():
    import time
    m = build()
    nodes, vars_ = kit.all_nodes([m]), kit.all_vars([m])
    P = {p.id: p for p in m.parts}
    up = {"plug0": LIFT, "plug1": LIFT, "plug2": LIFT}
    res = []

    def at(pid, state):
        return kit.posed(P[pid], nodes, state)

    def clear(state, parts=None):
        hits = kit.interference(parts or m.parts, nodes, state)
        return hits

    # 1. DRAW blocked by any one plug down
    worst = []
    ok = True
    for k in range(3):
        for d in (2.0, 7.0):
            st = {**up, f"plug{k}": 0.0, "draw": d}
            v = vol(at("leaf_draw_bar", st), at(f"leaf_plug{k}_cup", st)) + vol(at("leaf_draw_bar", st), at(f"leaf_plug{k}_magnet", st))
            worst.append(f"plug{k} down, draw {d:g}: {v:.1f} mm3")
            ok &= v > 0.5
    res.append(("DRAW is blocked when any one plug is down (bar moved 2 and 7 mm hits that plug)", ok, "; ".join(worst)))
    # 2. all plugs lifted: bar clear along its travel
    moving = [p for p in m.parts if p.node in ("draw", "plug0", "plug1", "plug2")]
    others = [p for p in m.parts if p not in moving]
    ok, det = True, []
    for d in (0.0, 2.0, 4.0, 7.0):
        h = clear({**up, "draw": d})
        ok &= not h
        det.append(f"{d:g} mm: {len(h)} hits")
    res.append(("all three plugs lifted 1.7: DRAW clear at 0, 2, 4, 7 mm", ok, ", ".join(det)))
    # 3. plug lifted clears the bar, stays in its bore, cannot leave it
    det, ok = [], True
    for k, (px, py) in enumerate(PLUGS):
        st = {**up, "draw": TRAVEL}
        cup = at(f"leaf_plug{k}_cup", st)
        bb = cup.bounding_box()
        gap = bb.min.Z - Z_BAR1
        inside = bb.min.Z >= Z_CH1 - 1e-6 and bb.max.Z <= Z_FLOOR0 + 1e-6
        over = vol(at(f"leaf_plug{k}_cup", {f"plug{k}": LIFT + 0.5}), P["leaf_floor"].shape)
        under = vol(at(f"leaf_plug{k}_cup", {f"plug{k}": -0.5}), P["leaf_back"].shape)
        side = vol(Pos(0.5, 0, 0) * at(f"leaf_plug{k}_cup", {f"plug{k}": LIFT}), P["leaf_frame"].shape)
        ok &= gap >= 0.2 and inside and over > 0.5 and under > 0.5 and side > 0.5
        det.append(f"plug{k}: lifted bottom {gap:.2f} above bar, in bore Z {bb.min.Z:.2f}..{bb.max.Z:.2f}, "
                   f"+0.5 over lift hits floor {over:.1f}, -0.5 hits back {under:.1f}, 0.5 sideways hits frame {side:.1f}")
    res.append(("lifted plug clears the bar and stays captive in its bore", ok, " | ".join(det)))
    # 4. tile slides into the gap (and the next ones), with no interference
    det, ok = [], True
    for name, st in [("tile1 -X 21.5", {"tile1_dx": -21.5}), ("tile1 -X 43", {"tile1_dx": -43.0}),
                     ("tile3 +Y 21.5", {"tile3_dy": 21.5}), ("tile3 +Y 43", {"tile3_dy": 43.0}),
                     ("then tile4 +Y 21.5", {"tile1_dx": -43.0, "tile4_dy": 21.5}),
                     ("then tile2 -X 21.5", {"tile1_dx": -43.0, "tile2_dx": -21.5})]:
        h = clear(st)
        ok &= not h
        det.append(f"{name}: {len(h)} hits" + (f" {h[:3]}" if h else ""))
    res.append(("tiles next to the gap slide into it freely, incl. halfway", ok, "; ".join(det)))
    # 5. no tile can be lifted out
    det, ok = [], True
    bed = [p for p in m.parts if p.check and p.node in ("leaf",) or p.id.startswith("leaf_tile")]
    for t in range(1, 9):
        tid = f"leaf_tile{t}"
        lifted = Pos(0, 0, 1.5) * P[tid].shape
        v = sum(vol(lifted, p.shape) for p in bed if p.id != tid and not p.id.startswith(f"leaf_tile{t}_")
                and p.check and p.shape.bounding_box().max.Z > Z_FLOOR1)
        ok &= v > 0.5
        det.append(f"t{t} {v:.0f}")
    res.append(("a tile lifted 1.5 mm hits its neighbours or the frame (mm3)", ok, ", ".join(det)))
    # 6. latched at draw 0 (keeper home)
    st = {"leaf": 3.0}
    v = vol(at("leaf_draw_hook", st), at("leaf_keeper_pin", st))
    res.append(("leaf latched: rotating it 3 deg with DRAW home drives the hook into the striker", v > 0.5, f"{v:.1f} mm3"))
    # 7. swings clear with DRAW pulled, against the real shell with the cover open
    import shell as SH
    S = SH.build()
    nodes2 = kit.all_nodes([m, S])
    allp = m.parts + S.parts
    det, ok = [], True
    for a in (0, 1, 3, 6, 10, 20, 45, 90, 120, 130, HI - 0.5, HI):
        h = kit.interference(allp, nodes2, {**up, "cover": 199, "draw": TRAVEL, "leaf": a})
        ok &= not h
        if h:
            det.append(f"{a}: {h[:3]}")
    res.append((f"DRAW pulled: the leaf swings 0..{HI:g} deg clear of its rail, blocks, pins, keeper and the shell "
                f"(cover at 199)", ok, "; ".join(det) or "12 angles clear"))
    h = kit.interference(allp, nodes2, {})
    res.append(("closed leaf against the closed cover and the rest of the shell: no interference", not h, str(h[:4])))
    # 8. the open angle: clearances to the cover's barrels and the spine, and the stop
    bx, bz, br = BARREL
    barrel = ycyl(bx, bz, br, 0, 240)
    st = {**up, "cover": 199, "leaf": HI}
    leafparts = [p for p in m.parts if p.node != "fixed" and p.check]
    shellp = {p.id: kit.posed(p, nodes2, st) for p in S.parts if p.check}
    dmin = {}
    for p in leafparts:
        ps = kit.posed(p, nodes2, st)
        bbp = ps.bounding_box()
        if bbp.min.X > 40:
            continue
        dmin.setdefault("barrel stand-in", 99)
        dmin["barrel stand-in"] = min(dmin["barrel stand-in"], ps.distance_to(barrel))
        for sid, ss in shellp.items():
            if _near(bbp, ss.bounding_box(), 5):
                dmin[sid] = min(dmin.get(sid, 99), ps.distance_to(ss))
    ok = all(v >= 0.3 for v in dmin.values())
    res.append((f"opened leaf at {HI:g} deg keeps >= 0.3 mm to the cover barrels, cover and spine",
                ok, ", ".join(f"{k} {v:.2f}" for k, v in sorted(dmin.items()))))
    fr_on = at("leaf_frame", {"leaf": HI})
    g = P["leaf_gutter"].shape
    v_on, d_on = vol(fr_on, g), fr_on.distance_to(g)
    over = isect(at("leaf_frame", {"leaf": HI + 1.0}), g)
    v_over = over.volume if over is not None else 0.0
    bbo = over.bounding_box() if over is not None else None
    span = (bbo.max.Y - bbo.min.Y) if bbo else 0.0
    res.append((f"open stop: at {HI:g} deg the leaf's top face lies on the gutter rail along its whole length",
                v_on < 0.05 and d_on < 0.02 and v_over > 10 and span > 200,
                f"at {HI:g}: overlap {v_on:.3f} mm3, gap {d_on:.3f}; at {HI + 1:g}: overlap {v_over:.0f} mm3 over "
                f"Y {bbo.min.Y:.1f}..{bbo.max.Y:.1f}"))
    # 9. re-latch with the bottom row scrambled: all plugs DOWN, bar at home; the striker slide gives way
    RELATCH = (6.0, 4.0, 3.0, 2.0, 1.5, 1.0, 0.5, 0.2, 0.0)
    need, allclear = [], True
    for a in RELATCH:
        def hit(k):
            stt = {"leaf": a, "keeper": k}
            hk = at("leaf_draw_hook", stt)
            return vol(hk, at("leaf_keeper_pin", stt)) + vol(hk, at("leaf_keeper_slide", stt)) > 0.01
        if not hit(0.0):
            need.append(0.0)
        else:
            lo, hi = 0.0, SL_HI
            if hit(hi):
                need.append(float("inf")); allclear = False; continue
            for _ in range(10):
                mid = (lo + hi) / 2
                lo, hi = (lo, mid) if not hit(mid) else (mid, hi)
            need.append(hi)
        hh = clear({"leaf": a, "keeper": need[-1]})
        allclear &= not hh
    det = ", ".join(f"{a:g}deg->{n:.2f}" for a, n in zip(RELATCH, need))
    ok = need[-1] == 0.0 and need[0] == 0.0 and max(need) <= SL_HI and allclear
    res.append((f"re-latch with all plugs DOWN and DRAW home: striker slide travel needed while closing (<= {SL_HI:g}), "
                "ends latched at 0", ok, det + ("" if allclear else " (other interference found)")))
    # keeper slide is held down by the guide and stops on its front stops
    sl = P["leaf_keeper_slide"].shape
    gd = P["leaf_keeper_guide"].shape
    v_up = vol(Pos(0, 0, 0.5) * sl, gd)
    v_fw = vol(Pos(0, -0.5, 0) * sl, gd)
    v_bk = vol(at("leaf_keeper_slide", {"keeper": SL_HI}), gd)
    res.append(("keeper slide: lifted 0.5 it hits the guide lips, pushed 0.5 toward the hook it hits the stops, "
                f"free to {SL_HI:g} mm", v_up > 0.1 and v_fw > 0.1 and v_bk < 0.01,
                f"{v_up:.2f}, {v_fw:.2f}, {v_bk:.3f} mm3"))
    # 10. magnets where layout says
    det, ok = [], True
    for t in (6, 7, 8):
        c = P[f"leaf_tile{t}_magnet"].shape.bounding_box().center()
        mx, my = L.magnet_xy(t)
        e = math.hypot(c.X - mx, c.Y - my)
        ok &= e < 0.01
        det.append(f"tile{t} {e:.3f}")
    for k in range(3):
        c = P[f"leaf_plug{k}_magnet"].shape.bounding_box().center()
        mx, my = L.magnet_xy(6 + k)
        e = math.hypot(c.X - mx, c.Y - my)
        ok &= e < 0.01
        det.append(f"plug{k} {e:.3f}")
    res.append(("tile 6-8 and plug magnets sit on layout.magnet_xy (error mm)", ok, ", ".join(det)))
    tc = (TMAG_Z0 + TMAG_Z1) / 2
    pc = Z_BACK1 + PLUG_H - PMAG_H / 2
    res.append(("tile magnet (Ø3x2) to plug magnet (4x2) centre distance, unlifted / lifted", True,
                f"{tc - pc:.2f} / {tc - pc - LIFT:.2f} mm (tile magnet Z {TMAG_Z0:.2f}..{TMAG_Z1:.2f})"))
    thin = []
    for t in (6, 7, 8):
        mx, my = L.magnet_xy(t)
        ring = zcyl(mx, my, TMAG_Z0 - 0.8, CAP_Z1, TMAG_D + 1.6).cut(zcyl(mx, my, TMAG_Z0, CAP_Z1 + 1, TMAG_D))
        miss = ring.volume - vol(ring, P[f"leaf_tile{t}"].shape)
        if miss > 0.01:
            thin.append((t, round(miss, 3)))
    res.append(("tile magnet pockets (Ø3 x 2) keep >= 0.8 mm of tile round and under them", not thin,
                f"floor {TMAG_Z0 - Z_TILE0:.2f} mm; short walls {thin}"))
    # 12. fasteners: against the real face plate (with these face_cuts) and the real compartments, standard poses
    import compartments as CP
    Cm = CP.build()
    S2 = SH.build(face_cuts=m.face_cuts, tray_cuts=Cm.tray_cuts)
    mods = [m, S2, Cm]
    nodes3, vars3 = kit.all_nodes(mods), kit.all_vars(mods)
    allp3 = [p for mm in mods for p in mm.parts]
    screws = {p.id for p in m.parts if "_screw" in p.id}
    bad = []
    for name, pose in L.POSES.items():
        st3 = kit.resolve_pose(pose, vars3)
        live = [p for p in allp3 if p.id in screws or True]
        for hh in kit.interference(allp3, nodes3, st3):
            if hh["a"] in screws or hh["b"] in screws:
                bad.append((name, hh))
    face = {p.id: p for p in S2.parts}["shell_face"].shape
    fs = [p for p in m.parts if p.id.startswith(("leaf_gutter_screw", "leaf_guide_screw"))]
    v_face = max(vol(p.shape, face) for p in fs)
    zmin = min(p.shape.bounding_box().min.Z for p in fs)
    res.append((f"no fastener collides with anything in the {len(L.POSES)} standard poses (real face plate with the "
                "countersinks, real compartments); face screws sit in their countersinks, heads flush at Z 40",
                not bad and v_face < 0.01 and abs(zmin - L.Z_FACE0) < 1e-6,
                f"{len(screws)} screws, hits {bad[:3]}, max screw/face-plate overlap {v_face:.4f} mm3, lowest point Z {zmin:.3f}"))
    keep_out = [(3.0, 5.5), (25.5, 27.5)]
    heads = [(x - M3["csk"] / 2, x + M3["csk"] / 2) for x, y in GUTTER_SCREWS]
    ok = all(h1 <= a or h0 >= b for h0, h1 in heads for a, b in keep_out) and len(GUTTER_SCREWS) >= 5
    res.append(("gutter-rail countersinks clear the tray wall top (X 3..5.5) and the spine partition top (X 25.5..27.5)",
                ok, f"{len(GUTTER_SCREWS)} rail screws, countersinks X {heads[0][0]:.1f}..{heads[0][1]:.1f}"))
    # stop load: the open leaf presses the rail face along its outward normal at HI
    nrm, dr = n_hi()
    t0, t1 = math.sqrt((R_EDGE + 0.3) ** 2 - 9.0), (Z_TOP - (AXZ + 3 * nrm[1])) / dr[1]
    tc = (t0 + t1) / 2
    cx, cz = AXX + 3 * nrm[0] + tc * dr[0], AXZ + 3 * nrm[1] + tc * dr[1]
    lever = math.hypot(3.0, tc)
    F = 10.0 * 140.0 / lever                       # stop force from a 10 N push at the fore edge
    fx, fz = F * nrm[0], F * nrm[1]
    # tipping about the rail's outer bottom edge (X 3, Z 42.5): moment of the stop force, resisted by the screws at X 8.8
    mom = (cx - 3.0) * fz - (cz - Z0) * fx
    tension = max(0.0, mom) / (RAIL_SCREW_X - 3.0)
    pin_lift = F * nrm[1] * -1                     # pins see the opposite reaction, upward, at the two block screws
    ok = fz < 0 and fx < 0
    res.append(("stop load direction: the open leaf pushes the rail down onto the face plate and toward the spine "
                "(compression and shear in the screws, little tension)", ok,
                f"10 N push at the fore edge -> {F:.0f} N on the rail face (Fx {fx:.0f}, Fz {fz:.0f}); tipping tension "
                f"{tension:.0f} N over {len(GUTTER_SCREWS)} screws; the same {F:.0f} N comes back up through the pins, "
                f"{pin_lift:.0f} N upward, taken by the screws at Y 12.3 and 227.7 under the hinge blocks"))
    # 11. nothing of the module above Z 52.5 at rest
    hi = {p.id: round(p.shape.bounding_box().max.Z, 3) for p in m.parts if p.shape.bounding_box().max.Z > Z_TOP + 1e-3}
    res.append(("nothing of the leaf module stands above Z 52.5 at rest", not hi, str(hi) or "none"))
    # back-plate snap fit (D44): retained by the lips, located by the skirts and pegs, solid wall round each peg hole
    bk, fr = P["leaf_back"].shape, P["leaf_frame"].shape
    rest = vol(bk, fr)
    drop = vol(Pos(0, 0, -0.3) * bk, fr)                     # plate pulled 0.3 off the frame meets both lips
    side = [vol(Pos(dx, 0, 0) * bk, fr) for dx in (-0.15, 0.15)]   # 0.1 play each way, then the skirt
    eng = min(XS0 + LIP_W - (XS0 + 2 * PLATE_GAP), (XS1 - 2 * PLATE_GAP) - (XS1 - LIP_W))
    span = (XS1 - XS0) - 2 * PLATE_GAP
    sag = math.sqrt(3 * span * (eng + PLATE_GAP) / 8)        # bow that shortens the plate past one lip
    strain = 0.8 / 2 / (span ** 2 / (8 * sag))
    res.append(("back plate snap: seated clear of the frame, pulled 0.3 mm off it hits the lips, moved 0.15 mm "
                "sideways hits a skirt; worst-case lip engagement >= 0.4 mm; bowing it in strains it < 0.5%",
                rest < 0.01 and drop > 1.0 and min(side) > 0.5 and eng >= 0.4 - 1e-9 and strain < 0.005,
                f"seated {rest:.3f} mm3, pulled off {drop:.1f} mm3, sideways {side[0]:.1f}/{side[1]:.1f} mm3, "
                f"engagement {eng:.2f} mm, bow {sag:.1f} mm at {100 * strain:.2f}% strain"))
    thin = []
    for x, y in PEGS:
        ring = zcyl(x, y, Z_BACK1 + 0.01, Z_BACK1 + PEG_HOLE_H, PEG_D + 1.6).cut(
            zcyl(x, y, Z_BACK1, Z_BACK1 + PEG_HOLE_H + 0.1, PEG_D))
        miss = ring.volume - vol(ring, fr)
        if miss > 0.01:
            thin.append(((x, y), round(miss, 2)))
    moving = [P[k].shape for k in P if k in ("leaf_draw_bar", "leaf_draw_hook") or k.startswith(("leaf_plug", "leaf_finger"))]
    peg_hits = [((x, y), d) for x, y in PEGS for d in (0, TRAVEL)
                for sh in moving if vol(Pos(0, -d, 0) * sh, zcyl(x, y, Z_BACK1 - 0.1, Z_BACK1 + PEG_HOLE_H + 0.1, PEG_D + 1.6)) > 0.01]
    res.append((f"{len(PEGS)} back-plate pegs: 0.8 mm of solid frame round every hole, nothing moving within 0.8 mm "
                "at DRAW 0 and fully drawn", not thin and not peg_hits, f"thin walls {thin}, near moving parts {peg_hits[:4]}"))
    return res


def _near(a, b, pad):
    return kit._bb_overlap(a, b, pad)
