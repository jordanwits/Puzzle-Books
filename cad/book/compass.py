"""P2, The Observatory Compass: a safe-style combination lock (drive cam on the dial + two floating wheels).

The release slide frees the tail drawer. Decisions D32, D33. See cad/book/CONTRACT.md.

Geometry notes (all "rel" coordinates are relative to the compass centre O = (CX, CY), Y toward the head):
  * The pack, top to bottom: dial (Z 38.0..42.5, hub down to 34.8), drive cam (34.8..37.4), spacer,
    wheel1 (30.0..32.6), spacer, wheel2 (25.0..27.6), bracket top (24.8).
  * Drive pins are O3 steel on the R18 circle, 180 deg apart on facing faces, so a pair touches at
    a relative turn of +-170.4 deg (the 2D demo's LOST = 170).
  * The lever pivots on the release slide at P, on the -X side of the fence. Fence and nose sit at
    bearing ~174 (2.5 mm +X of S) at slide 0 and at ~186 at slide 5: the gates are cut wide enough
    for the fence to travel 5 mm tangentially while the cam drags the lever.
"""
from __future__ import annotations

import math

import numpy as np
from build123d import (Axis, BuildPart, BuildSketch, Plane, Polygon, Pos, Sphere, extrude)

import kit
import layout as L
from kit import Label, Module, Node, Part, box, cyl

C = L.C
CX, CY = L.CX, L.CY
O3 = (CX, CY, 0.0)
DIAL_AXIS = Axis(O3, (0, 0, -1))          # the kinematic axis of dial / wheel1 / wheel2 (cw positive)

# ----------------------------------------------------------------------------- Z stack
Z_BR = L.BRACKET["z1"]                    # 24.8 bracket top
W2 = (25.0, 27.6)                         # wheel2
SPA = (27.8, 29.8)                        # fixed spacer between the wheels
W1 = (30.0, 32.6)                         # wheel1
SPB = (32.8, 34.6)                        # fixed spacer between wheel1 and the cam
CAM = (34.8, 37.4)                        # drive cam
DIAL_Z0 = 38.0                            # dial body underside
DIAL_HUB_Z0 = 34.8                        # dial hub (spline) bottom
LIP_TOP = 39.3                            # dial lip under the post flange
DISH_Z = 40.8                             # dished centre
FL = (39.5, 41.0)                         # post flange
POST_Z0 = L.BRACKET["z0"]                 # 21.8, post bottom flush with the bracket underside

# ----------------------------------------------------------------------------- radii
R_RIM = L.WHEEL_D / 2                     # 25: wheel and cam rims
R_BORE = L.POST_D / 2 + L.CLEAR_ROT       # 8.2 bores on the post
FLAT_Y = 7.0                              # D-flat on the post (-Y side, clear of the cap pivot hole), keys the fixed spacers
R_PIN = L.PIN_CIRCLE_R                    # 18
PIN_D = 3.0
HUB_R = 20.3                              # wheel hub (carries the pins) / ring spline base
TOOTH_H = 0.8                             # spline tooth height
DIAL_SPL_R = 11.5                         # dial hub spline base (cam bore)
N_SPLINE = 16

# ----------------------------------------------------------------------------- lever / nose / fence
RHO = 1.2                                 # nose head radius
NOSE_GAP = 0.2                            # nose head above the cam rim, lever up
FENCE_GAP = 0.4                           # fence above the wheel rims, lever up
DROP = 2.8                                # nose head centre moves 2.8 mm toward the axis when dropped
LEVER_L = 14.0                            # pivot to nose
X_NOSE = 2.5                              # nose / fence centre at slide 0, rel X
TRAVEL = 5.0                              # slide travel
ALPHA = 15.0                              # hook-face undercut at the end of the drag (deg)
NECK = 18.0                               # nose neck flank angle (deg), > ALPHA
CHAMF_R = 24.5                            # hook-face lead chamfer starts here (partial drops get lifted out)
FLOOR_R = 21.6                            # cam notch floor
RAMP_DEG = 35.0                           # ramp face, from the tangent
D_DROP_DESIGN = 254.0                     # dial angle at which the ramp lets the nose reach full drop
GATE_M = 1.7                              # gate margin each side (= about 4 deg at the rim)

# gate and notch bearings at variable 0 (layout doc): the fence works at bearing 180
TARGET = dict(dial=270.0, wheel1=350.0, wheel2=65.0)
TOL_DEMO = 11.5

# ----------------------------------------------------------------------------- pins (bearing at rest)
PIN_CAM = 45.0                            # on the cam's back
PIN_W1F = PIN_CAM + 180.0                 # wheel1 front
PIN_W1B = 135.0                           # wheel1 back
PIN_W2F = PIN_W1B + 180.0                 # wheel2 front
PIN_EMBED = 1.6


def _rcw(p, deg):
    """Rotate a rel 2D point clockwise (seen from the front) by deg."""
    a = math.radians(deg)
    x, y = p
    return (x * math.cos(a) + y * math.sin(a), -x * math.sin(a) + y * math.cos(a))


def _rot_about(p, c, deg):
    """Rotate 2D point p counter-clockwise by deg about c."""
    a = math.radians(deg)
    dx, dy = p[0] - c[0], p[1] - c[1]
    return (c[0] + dx * math.cos(a) - dy * math.sin(a), c[1] + dx * math.sin(a) + dy * math.cos(a))


def _bear(r, b):
    a = math.radians(b)
    return (r * math.sin(a), r * math.cos(a))


def _w(p):
    """rel -> world XY."""
    return (CX + p[0], CY + p[1])


# ---- lever geometry (rel). Rest: nose head centre on the radius R_RIM + NOSE_GAP + RHO at x = X_NOSE.
_RN0 = R_RIM + NOSE_GAP + RHO
NC0 = (X_NOSE, -math.sqrt(_RN0 ** 2 - X_NOSE ** 2))
P_REL = (X_NOSE - LEVER_L, NC0[1])                     # pivot, same height as the nose
_RNH = _RN0 - DROP


def _solve_theta():
    lo, hi = 0.0, 40.0
    for _ in range(80):
        mid = (lo + hi) / 2
        q = _rot_about(NC0, P_REL, mid)
        if math.hypot(*q) > _RNH:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


THETA = _solve_theta()                                 # lever hi (deg, ccw about +Z)
NCH = _rot_about(NC0, P_REL, THETA)                    # nose head centre, lever hi, slide 0
P_W = _w(P_REL)
FENCE_HALF = RHO                                       # fence is as wide as the nose (2.4)


def _fence_tip_level():
    """Fence tip is a straight edge, level (constant Y) when the lever is down (hi). Choose its level so that
    with the lever up the closest point of the tip is FENCE_GAP off the rim."""
    xl, xr = NCH[0] - FENCE_HALF, NCH[0] + FENCE_HALF

    def gap(yh):
        a = _rot_about((xl, yh), P_REL, -THETA)
        b = _rot_about((xr, yh), P_REL, -THETA)
        rmin = min(math.hypot(*(np.array(a) + t * (np.array(b) - np.array(a)))) for t in np.linspace(0, 1, 201))
        return rmin - R_RIM

    lo, hi = -26.0, -21.0                              # gap decreases as yh rises
    for _ in range(60):
        mid = (lo + hi) / 2
        if gap(mid) > FENCE_GAP:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


Y_FENCE_HI = _fence_tip_level()
GATE_FLOOR_Y = Y_FENCE_HI + 0.5                        # gate floor (target frame), 0.5 under the dropped fence

# ---- cam notch, designed in the "dial = 270" frame (notch on the tail side)
_N = (-math.cos(math.radians(ALPHA)), math.sin(math.radians(ALPHA)))     # hook-face normal, into the notch
_U = (math.sin(math.radians(ALPHA)), math.cos(math.radians(ALPHA)))      # along the hook face, inward
E_END = (NCH[0] - TRAVEL, NCH[1])                                         # nose head centre at slide 5
HOOK_GAP = 0.03
H_PT = (E_END[0] - (RHO + HOOK_GAP) * _N[0], E_END[1] - (RHO + HOOK_GAP) * _N[1])
K_HOOK = _N[0] * H_PT[0] + _N[1] * H_PT[1]


def slide_of_dial(d: float) -> float:
    """Release slide travel (mm) forced by the cam's hook face at dial angle d (deg), lever down, gates aligned.
    Exact for the modelled geometry: the hook face is a plane on the cam, the nose a R1.2 round on the lever.
    slide = Nx + c / cos(a) - Ny * tan(a), a = ALPHA + (d - 270), clamped to 0..5."""
    phi = ((d - 270.0 + 180.0) % 360.0) - 180.0
    a = math.radians(ALPHA + phi)
    c = RHO + HOOK_GAP + K_HOOK
    s = NCH[0] + c / math.cos(a) - NCH[1] * math.tan(a)
    return max(0.0, min(TRAVEL, s))


def _contact_dial():
    lo, hi = 240.0, 270.0
    for _ in range(60):
        mid = (lo + hi) / 2
        phi = mid - 270.0
        a = math.radians(ALPHA + phi)
        s = NCH[0] + (RHO + HOOK_GAP + K_HOOK) / math.cos(a) - NCH[1] * math.tan(a)
        if s > 0:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


D_CONTACT = _contact_dial()


GATE_FLOOR_Y = min(GATE_FLOOR_Y, -(HUB_R + TOOTH_H + 1.2))   # keep 1.2 of ring under the gate floor


# ============================================================================= helpers
def prism(pts, z0, z1):
    """Vertical prism from a world-XY polygon."""
    with BuildPart() as bp:
        with BuildSketch(Plane.XY.offset(z0)):
            Polygon(*[tuple(map(float, p)) for p in pts], align=None)
        extrude(amount=z1 - z0)
    return bp.part


def prism_rel(pts, z0, z1):
    return prism([_w(p) for p in pts], z0, z1)


def ccyl(r, z0, z1, xy=(CX, CY)):
    return cyl((xy[0], xy[1], z0), (xy[0], xy[1], z1), 2 * r)


def ring(r0, r1, z0, z1, xy=(CX, CY)):
    return ccyl(r1, z0, z1, xy).cut(ccyl(r0, z0 - 1, z1 + 1, xy))


def rot_dial(shape, deg):
    """Rotate like the dial/wheel nodes do: clockwise seen from the front for positive deg."""
    return shape.rotate(DIAL_AXIS, deg)


def _one(s):
    """A boolean result as one shape (build123d may hand back a ShapeList)."""
    if isinstance(s, (list, tuple)):
        out = s[0]
        for x in s[1:]:
            out = out.fuse(x)
        return out
    return s


def d_profile(z0, z1, r=L.POST_D / 2):
    """The post's D section: circle with a flat on the -Y side (the cap pivot hole is on the +Y side)."""
    return _one(ccyl(r, z0, z1).intersect(box(CX - r - 1, CY - FLAT_Y, z0, CX + r + 1, CY + r + 1, z1)))


def teeth(r0, r1, z0, z1, width=2.0, n=N_SPLINE, phase=0.0):
    """n spline teeth (radial blocks) between r0 and r1, the first at bearing `phase`."""
    t = box(CX - width / 2, CY + r0 - 0.01, z0, CX + width / 2, CY + r1, z1)
    out = None
    for k in range(n):
        tk = t.rotate(Axis(O3, (0, 0, -1)), phase + k * 360.0 / n)
        out = tk if out is None else out.fuse(tk)
    return out


def arc_pts(r, a0, a1, n=24):
    """Points on a circle (rel), math angles in degrees from a0 to a1."""
    return [(r * math.cos(math.radians(a)), r * math.sin(math.radians(a))) for a in np.linspace(a0, a1, n)]


def line_circle(p, v, r, sign=1):
    """Point p + t v on the circle of radius r (rel); sign picks the root."""
    p, v = np.array(p, float), np.array(v, float)
    a, b, c = v @ v, 2 * p @ v, p @ p - r * r
    t = (-b + sign * math.sqrt(b * b - 4 * a * c)) / (2 * a)
    return tuple(p + t * v)


def _ang(p):
    return math.degrees(math.atan2(p[1], p[0]))


# ============================================================================= derived 2D geometry
def notch_polygon():
    """The cam notch (rel, dial = 270 frame). Hook face on the +X side, ramp on the -X side."""
    # hook face: line through H_PT along _U (inward)
    A = line_circle(H_PT, _U, FLOOR_R, sign=-1)          # toward the floor (inward, t>0 small root)
    if math.hypot(*np.subtract(A, H_PT)) > 6:
        A = line_circle(H_PT, _U, FLOOR_R, sign=1)
    B = line_circle(H_PT, (-_U[0], -_U[1]), CHAMF_R, sign=-1)
    if math.hypot(*np.subtract(B, H_PT)) > 6:
        B = line_circle(H_PT, (-_U[0], -_U[1]), CHAMF_R, sign=1)
    rb = np.array(B) / np.linalg.norm(B)
    ch = rb + np.array([-rb[1], rb[0]])                  # outward + ccw tangent (toward +X at the bottom): 45 deg lead
    ch = ch / np.linalg.norm(ch)
    G = line_circle(B, ch, 25.8, sign=1)
    # ramp: tangent (with 0.05 gap) to the dropped nose head as it is at D_DROP_DESIGN (slide 0)
    M = np.array(_rcw(NCH, 270.0 - D_DROP_DESIGN))
    rm = M / np.linalg.norm(M)
    cw = np.array([rm[1], -rm[0]])                       # clockwise tangent (toward -X at the bottom)
    wv = math.cos(math.radians(RAMP_DEG)) * cw + math.sin(math.radians(RAMP_DEG)) * rm
    nr = np.array([-wv[1], wv[0]])
    if nr @ cw > 0:
        nr = -nr
    Q = M - (RHO + 0.05) * nr
    D = line_circle(Q, -wv, FLOOR_R, sign=1)
    if np.linalg.norm(np.array(D) - Q) > 8:
        D = line_circle(Q, -wv, FLOOR_R, sign=-1)
    F = line_circle(Q, wv, 25.8, sign=1)
    aD, aA = _ang(D), _ang(A)
    floor = arc_pts(FLOOR_R, aD, aA, 16)
    aF, aG = _ang(F), _ang(G)
    outer = arc_pts(27.0, aG, aF, 8)
    pts = [tuple(F), *floor, tuple(A), tuple(B), tuple(G), *outer]
    return pts, dict(A=A, B=B, G=G, D=D, F=F, M=tuple(M))


def fence_xrange():
    """X extent of the fence (rel) over its whole path: dropping at slide 0, then travelling 5 mm."""
    xs = []
    for ang in np.linspace(0, THETA, 9):
        for x in (NCH[0] - FENCE_HALF, NCH[0] + FENCE_HALF):
            for y in (Y_FENCE_HI, Y_FENCE_HI - 3.5):
                xs.append(_rot_about((x, y), P_REL, ang - THETA)[0])
    return min(xs) - TRAVEL, max(xs)


GX0, GX1 = fence_xrange()
GATE_X = (GX0 - GATE_M, GX1 + GATE_M)                   # gate opening in the target frame (rel X)


def stop_post_xy():
    """The lever's down-stop: a O2.5 post on the slide that the arm's top edge meets at lever = hi."""
    xq = 58.0 - CX
    a = _rot_about((0.0, ARM_Y[1]), P_REL, THETA)
    dvec = (math.cos(math.radians(THETA)), math.sin(math.radians(THETA)))
    t = (xq - a[0]) / dvec[0]
    on = (a[0] + t * dvec[0], a[1] + t * dvec[1])
    nrm = (-dvec[1], dvec[0])
    off = 1.25 + 0.02
    return (on[0] + off * nrm[0], on[1] + off * nrm[1])


ARM_Y = (-30.5, -28.0)                                   # lever arm (rel Y), lever up
LEVER_Z = (25.0, 34.5)
FENCE_Z = (25.0, 34.6)
NOSE_Z = (34.5, 37.2)
SLIDE_Z = (35.0, 37.6)
HOOK_Z0 = 34.8
Q_REL = stop_post_xy()
SPR_X = 58.5                                             # lever spring (world X)
GUIDE_X = (48.0, 68.0)
GUIDE_Y = 83.0
BAR = (42.0, 78.0, 78.0, 88.0)                           # slide bar x0, x1, y0, y1 (slide 0)
DET_XY = (CX, CY + 29.0)                                 # detent: ball under the dial at bearing 0
BALL_Z = DIAL_Z0 - 0.02 - 1.5                            # ball centre, riding on the land between notches
GROOVE_D = 2.0
BALL_RISE = 0.38                                         # how far the ball rises into a notch at a click


OVR_XY = (61.0, 78.2)                                    # service override: O2 rod up through the tray floor here
OVR_TAB = dict(x0=58.0, x1=67.0, y0=76.9, y1=79.5, z0=24.0, z1=35.2, cx=58.8)   # wedge tab hanging from the slide
OVR_Z_TOUCH = OVR_TAB["z0"] + (OVR_XY[0] - 1.0 - OVR_TAB["cx"])                  # rod top (its -X edge) meets the wedge here


def make_override_tab():
    t = OVR_TAB
    pts = [(t["x0"], t["z1"]), (t["x1"], t["z1"]), (t["x1"], t["z0"] + t["x1"] - t["cx"]), (t["cx"], t["z0"]), (t["x0"], t["z0"])]
    with BuildPart() as bp:
        with BuildSketch(Plane(origin=(0, t["y1"], 0), x_dir=(1, 0, 0), z_dir=(0, -1, 0))):
            Polygon(*pts, align=None)
        extrude(amount=t["y1"] - t["y0"])
    return bp.part


# Screws down through the face plate (countersunk, heads flush with the instrument face) into the hanging parts.
# size: (clearance d, countersink D at the face, pilot d, nominal d)
SCREW_SIZES = {"M2": (2.4, 4.0, 1.6, 2.0), "M3": (3.4, 6.4, 2.5, 3.0)}
REST_X1 = 84.5                                           # slide rest stop block, widened so its M3 pilot has wall
SCREWS = [  # (name, x, y, size, pilot bottom Z or None for a through-bolt into a nut)
    *[(f"standoff{k}", x, y, "M2", 34.0) for k, (x, y) in enumerate(L.BRACKET_STANDOFFS)],
    ("guide0", GUIDE_X[0], GUIDE_Y, "M2", None),
    ("guide1", GUIDE_X[1], GUIDE_Y, "M2", None),
    ("slide_end_stop", 33.2, 79.5, "M3", 34.0),
    ("slide_rest_stop", (BAR[1] + 0.05 + REST_X1) / 2, 83.0, "M3", 34.0),
]
NUT_Z = (32.65, 34.25)                                   # guide: M2 nut under a 0.5 washer under the slide
WASHER_Z = (34.25, 34.75)


def screw_face_cut(x, y, size):
    from build123d import Cone
    d, D, _, _ = SCREW_SIZES[size]
    h = (D - d) / 2                                      # 90 deg countersink depth
    c = ccyl(d / 2, L.Z_FACE0 - 0.3, L.Z_FACE1 + 0.1, xy=(x, y))
    c = c.fuse(Pos(x, y, L.Z_FACE1 - h / 2) * Cone(d / 2, D / 2, h))
    return c.fuse(ccyl(D / 2, L.Z_FACE1 - 0.01, L.Z_FACE1 + 0.1, xy=(x, y)))


def screw_pilot(x, y, size, z_bottom):
    return ccyl(SCREW_SIZES[size][2] / 2, z_bottom, L.Z_FACE0 + 0.1, xy=(x, y))


def _screw(name):
    return next(sc for sc in SCREWS if sc[0] == name)


KL_LID = (49.0, 111.0, 99.25, 140.0)                     # key lock's lid area on the bracket underside
KL_HOLES = [(51.3, 125.0), (59.6, 137.6), (68.4, 137.6), (92.0, 114.0), (92.0, 126.0)]   # M2 clearance (O2.4)

# ============================================================================= parts
def make_post():
    p = d_profile(POST_Z0, FL[0]).fuse(ccyl(L.POST_FLANGE_D / 2, FL[0], FL[1]))
    kx, ky = L.KEYWAY
    p = p.cut(box(CX - kx / 2, CY - ky / 2, POST_Z0 - 1, CX + kx / 2, CY + ky / 2, FL[1] + 1))
    p = p.cut(ccyl(1.0, FL[1] - 3.0, FL[1] + 1, xy=L.CAP_PIVOT))
    return p


def make_bracket():
    b = L.BRACKET
    pl = box(b["x0"], b["y0"], b["z0"], b["x1"], b["y1"], b["z1"])
    # key lock lid: the underside must be flat over X 49..99.25, Y 111..140 (beyond layout's x1 = 94)
    pl = pl.fuse(box(b["x1"] - 1.0, KL_LID[1], b["z0"], KL_LID[2], KL_LID[3], b["z1"]))
    for (x, y) in KL_HOLES:
        pl = pl.cut(ccyl(1.2, b["z0"] - 1, b["z1"] + 1, xy=(x, y)))
    pl = pl.cut(d_profile(b["z0"] - 1, b["z1"] + 1))
    for (x, y) in L.BRACKET_STANDOFFS:
        pl = pl.fuse(ccyl(3.0, b["z1"] - 0.5, L.Z_FACE0, xy=(x, y)))
    for (nm, x, y, size, zb) in SCREWS:
        if nm.startswith("standoff"):
            pl = pl.cut(screw_pilot(x, y, size, zb))
    col = ccyl(3.0, b["z1"] - 0.5, 37.2, xy=DET_XY).cut(ccyl(1.6, 31.0, 38, xy=DET_XY))
    return pl.fuse(col)


def make_spacer(z0, z1):
    return ccyl(13.0, z0, z1).cut(d_profile(z0 - 1, z1 + 1))


def make_dial():
    hub = ring(R_BORE, DIAL_SPL_R, DIAL_HUB_Z0, LIP_TOP)
    tt = teeth(DIAL_SPL_R, DIAL_SPL_R + TOOTH_H, DIAL_HUB_Z0, DIAL_Z0 + 0.5, phase=11.25)
    body = ring(11.2, L.DIAL_D / 2, DIAL_Z0, L.Z_FACE1)
    d = hub.fuse(tt).fuse(body)
    d = d.cut(ccyl(20.5, DISH_Z, L.Z_FACE1 + 1))
    d = d.cut(Pos(CX, CY, DISH_Z + 0.9) * Cone_(20.5, 22.3, 1.8))
    rs = (36.0 + 2.5 ** 2) / (2 * 2.5)                  # dimple sphere radius: O12 x 2.5 deep
    for b in (22.5, 112.5, 202.5, 292.5):
        x, y = kit.bearing_xy(CX, CY, 25.0, b)
        d = d.cut(Pos(x, y, L.Z_FACE1 - 2.5 + rs) * Sphere(rs))
    for k in range(16):
        b = 22.5 * k
        p0 = kit.bearing_xy(CX, CY, 26.0, b)
        p1 = kit.bearing_xy(CX, CY, 31.6, b)
        d = d.cut(cyl((p0[0], p0[1], DIAL_Z0), (p1[0], p1[1], DIAL_Z0), GROOVE_D))
    return d


def Cone_(r0, r1, h):
    from build123d import Cone
    return Cone(r0, r1, h)


def make_pointer():
    pts = [_bear(23.5, -1.3), _bear(31.3, -0.9), _bear(31.3, 0.9), _bear(23.5, 1.3)]
    return prism_rel(pts, L.Z_FACE1, L.Z_FACE1 + 0.05)


def make_cam():
    c = ring(DIAL_SPL_R, R_RIM, *CAM)
    tt = teeth(DIAL_SPL_R, DIAL_SPL_R + TOOTH_H, CAM[0] - 1, CAM[1] + 1, phase=11.25)
    c = c.cut(tt)
    pts, _ = notch_polygon()
    c270 = c.cut(prism_rel(pts, CAM[0] - 1, CAM[1] + 1))
    c0 = rot_dial(c270, -TARGET["dial"])
    # teeth were cut at bearings 11.25 + 22.5k in the 270 frame; 270 is a multiple of 22.5, so they still match
    x, y = kit.bearing_xy(CX, CY, R_PIN, PIN_CAM)
    return c0.cut(cyl((x, y, CAM[0]), (x, y, CAM[0] + PIN_EMBED), PIN_D))


def gate_cutter(z0, z1):
    return prism_rel([(GATE_X[0], -30.0), (GATE_X[1], -30.0), (GATE_X[1], GATE_FLOOR_Y), (GATE_X[0], GATE_FLOOR_Y)],
                     z0 - 1, z1 + 1)


def make_wheel(zr, target, front_pin, back_pin):
    """(hub, ring) in the rest pose. Ring and hub spline are built in the target frame (gate at S), then turned back."""
    z0, z1 = zr
    tt = teeth(HUB_R - 0.01, HUB_R + TOOTH_H, z0, z1, phase=0.0)
    hub_t = ring(R_BORE, HUB_R, z0, z1).fuse(tt)
    ring_t = ring(HUB_R, R_RIM, z0, z1).cut(tt).cut(gate_cutter(z0, z1))
    hub = rot_dial(hub_t, -target)
    rg = rot_dial(ring_t, -target)
    if front_pin is not None:
        x, y = kit.bearing_xy(CX, CY, R_PIN, front_pin)
        hub = hub.cut(cyl((x, y, z1 - PIN_EMBED), (x, y, z1 + 0.1), PIN_D))
    if back_pin is not None:
        x, y = kit.bearing_xy(CX, CY, R_PIN, back_pin)
        hub = hub.cut(cyl((x, y, z0 - 0.1), (x, y, z0 + PIN_EMBED), PIN_D))
    return hub, rg


def make_pin(bearing, z0, z1):
    x, y = kit.bearing_xy(CX, CY, R_PIN, bearing)
    return cyl((x, y, z0), (x, y, z1), PIN_D)


def _hi_to_rest(pts):
    return [_rot_about(p, P_REL, -THETA) for p in pts]


def nose_polygon_hi():
    """Nose section (rel, lever down, slide 0): R1.2 head, vertical ramp-side flank, undercut neck on the hook side."""
    nx, ny = NCH
    a = math.radians(NECK)
    T = (nx + RHO * math.cos(a), ny - RHO * math.sin(a))
    T2 = (T[0] - 2.2 * math.sin(a), T[1] - 2.2 * math.cos(a))
    head = [(nx + RHO * math.cos(math.radians(t)), ny + RHO * math.sin(math.radians(t)))
            for t in np.linspace(180.0, -NECK, 20)]
    return [(nx - RHO, -31.5), (nx - RHO, ny), *head[1:], T2, (nx + RHO, T2[1] - 0.6), (nx + RHO, -31.5)]


def make_lever():
    px, py = P_W
    hubp = ccyl(3.5, *LEVER_Z, xy=P_W)
    arm = box(px, CY + ARM_Y[0], LEVER_Z[0], CX + NC0[0], CY + ARM_Y[1], LEVER_Z[1])
    nx, _ = NCH
    fence_hi = [(nx - FENCE_HALF, -31.5), (nx + FENCE_HALF, -31.5), (nx + FENCE_HALF, Y_FENCE_HI), (nx - FENCE_HALF, Y_FENCE_HI)]
    fence = prism_rel(_hi_to_rest(fence_hi), *FENCE_Z)
    nose = prism_rel(_hi_to_rest(nose_polygon_hi()), *NOSE_Z)
    lv = hubp.fuse(arm).fuse(fence).fuse(nose)
    lv = lv.cut(ccyl(1.5 + L.CLEAR_ROT, LEVER_Z[0] - 1, LEVER_Z[1] + 1, xy=P_W))
    # pocket for the lever spring in the arm's underside (-Y face)
    lv = lv.cut(cyl((SPR_X, CY + ARM_Y[0] - 0.1, 29.5), (SPR_X, CY + ARM_Y[0] + 1.0, 29.5), 2.8))
    return lv


def make_slide():
    x0, x1, y0, y1 = BAR
    bar = box(x0, y0, SLIDE_Z[0], x1, y1, SLIDE_Z[1])
    for gx in GUIDE_X:
        bar = bar.cut(box(gx - 2.25, GUIDE_Y - 2.25, SLIDE_Z[0] - 1, gx + 2.25 + TRAVEL, GUIDE_Y + 2.25, SLIDE_Z[1] + 1))
    piv = box(49.0, y1 - 0.5, SLIDE_Z[0], 59.5, P_W[1] + 3.5, SLIDE_Z[1]).cut(ccyl(25.7, 20, 45))
    hook = prism([(53.0, 78.5), (53.0, 60.0), (54.1, 60.0), (60.5, 66.4), (60.5, 67.4), (58.2, 67.4), (58.2, 78.5)],
                 HOOK_Z0, SLIDE_Z[1])
    blk = box(SPR_X - 1.5, 86.0, 25.5, SPR_X + 1.5, 91.0, SLIDE_Z[1])
    blk = blk.cut(cyl((SPR_X, 89.5, 29.5), (SPR_X, 91.1, 29.5), 2.8))
    qx, qy = _w(Q_REL)
    post = ccyl(1.25, 25.5, SLIDE_Z[0] + 0.5, xy=(qx, qy))
    s = bar.fuse(piv).fuse(hook).fuse(blk).fuse(post).fuse(make_override_tab())
    s = s.cut(ccyl(1.5, SLIDE_Z[0] - 0.1, SLIDE_Z[1] + 0.1, xy=P_W))        # pivot pin hole (pressed)
    return s


def build() -> Module:
    parts = []
    P = lambda *a, **k: parts.append(Part(*a, **k))  # noqa: E731

    # ---- fixed structure
    P("compass_bracket", make_bracket(), color=C["petg"], name="Carrier bracket with standoffs and detent column",
      material="PETG", tol=0.15, ang=0.5, touches=("compass_post",))
    P("compass_post", make_post(), color=C["plaplus"], name="Hollow post (keyway, flange, cap pivot hole)",
      material="PLA+", touches=("compass_bracket", "compass_spacer_a", "compass_spacer_b"))
    P("compass_spacer_a", make_spacer(*SPA), color=C["petg"], name="Fixed spacer between the wheels", material="PETG",
      touches=("compass_post",))
    P("compass_spacer_b", make_spacer(*SPB), color=C["petg"], name="Fixed spacer under the cam", material="PETG",
      touches=("compass_post",))

    # ---- dial + cam (node dial)
    P("compass_dial", make_dial(), node="dial", color=C["bronze"], metal=True, name="Dial (compass rose)",
      material="PLA silk bronze", touches=("compass_cam",))
    P("compass_pointer", make_pointer(), node="dial", color=C["brown"], name="Dial pointer inlay",
      material="PLA engraving brown", check=False)
    P("compass_cam", make_cam(), node="dial", color=C["bronze_lt"], name="Drive cam (notch, splined to the dial)",
      material="PLA+", touches=("compass_dial", "compass_pin_cam"))
    P("compass_pin_cam", make_pin(PIN_CAM, CAM[0] - 1.8, CAM[0] + PIN_EMBED), node="dial", color=C["steel"],
      metal=True, role="hardware", name="Drive pin on the cam", material="steel O3", touches=("compass_cam",))

    # ---- wheels
    h1, r1 = make_wheel(W1, TARGET["wheel1"], PIN_W1F, PIN_W1B)
    h2, r2 = make_wheel(W2, TARGET["wheel2"], PIN_W2F, None)
    P("compass_wheel1_hub", h1, node="wheel1", color=C["ivory"], name="Front wheel hub (drive pins)", material="PLA+",
      touches=("compass_wheel1_ring", "compass_pin_w1f", "compass_pin_w1b"))
    P("compass_wheel1_ring", r1, node="wheel1", color=C["plaplus"], name="Front wheel gated ring", material="PLA+",
      touches=("compass_wheel1_hub",))
    P("compass_pin_w1f", make_pin(PIN_W1F, W1[1] - PIN_EMBED, W1[1] + 1.8), node="wheel1", color=C["steel"], metal=True,
      role="hardware", name="Front wheel drive pin (front)", material="steel O3", touches=("compass_wheel1_hub",))
    P("compass_pin_w1b", make_pin(PIN_W1B, W1[0] - 1.9, W1[0] + PIN_EMBED), node="wheel1", color=C["steel"], metal=True,
      role="hardware", name="Front wheel drive pin (back)", material="steel O3", touches=("compass_wheel1_hub",))
    P("compass_wheel2_hub", h2, node="wheel2", color=C["ivory"], name="Back wheel hub (drive pin)", material="PLA+",
      touches=("compass_wheel2_ring", "compass_pin_w2f"))
    P("compass_wheel2_ring", r2, node="wheel2", color=C["plaplus"], name="Back wheel gated ring", material="PLA+",
      touches=("compass_wheel2_hub",))
    P("compass_pin_w2f", make_pin(PIN_W2F, W2[1] - PIN_EMBED, W2[1] + 1.9), node="wheel2", color=C["steel"], metal=True,
      role="hardware", name="Back wheel drive pin", material="steel O3", touches=("compass_wheel2_hub",))

    # ---- lever (node lever, child of slide) and slide
    P("compass_lever", make_lever(), node="lever", color=C["petg"], name="Fence lever (fence + nose)", material="PETG")
    P("compass_lever_pin", cyl((P_W[0], P_W[1], LEVER_Z[0] + 0.2), (P_W[0], P_W[1], SLIDE_Z[1]), 3.0), node="slide",
      color=C["steel"], metal=True, role="hardware", name="Lever pivot pin", material="steel O3",
      touches=("compass_slide",))
    P("compass_slide", make_slide(), node="slide", color=C["petg"], name="Release slide with catch hook",
      material="PETG", touches=("compass_lever_pin",))
    P("compass_lever_spring", kit.spring((SPR_X, 89.5, 29.5), (SPR_X, CY + ARM_Y[0] + 1.0, 29.5), 2.4, wire=0.4, coils=6),
      node="compass_lever_spring", color=C["steel"], metal=True, role="spring", name="Lever spring", material="steel",
      check=False, tol=0.2, ang=0.8)

    # slide guides, stops and return spring (hung from the face plate underside)
    for i, gx in enumerate(GUIDE_X):
        xy = (gx, GUIDE_Y)
        stud = ccyl(2.0, WASHER_Z[1], L.Z_FACE0, xy=xy).fuse(ccyl(3.5, SLIDE_Z[1] + 0.25, L.Z_FACE0, xy=xy))
        stud = stud.cut(ccyl(1.2, WASHER_Z[1] - 1, L.Z_FACE0 + 1, xy=xy))
        P(f"compass_guide_stud{i}", stud, color=C["petg"], name=f"Slide guide stud {i + 1} (shank in the slot, collar above)",
          material="PETG", touches=(f"compass_guide_screw{i}",))
        P(f"compass_guide_screw{i}", ccyl(1.0, NUT_Z[0] - 0.35, L.Z_FACE0, xy=xy), color=C["steel"], metal=True,
          role="hardware", name=f"Slide guide screw {i + 1} (M2 x 10 countersunk, from the face)",
          material="steel M2 countersunk screw (head in the face plate, not shown)",
          touches=(f"compass_guide_stud{i}", f"compass_guide_nut{i}"))
        hexp = [(gx + 2.0 / math.cos(math.radians(30)) * math.cos(math.radians(60 * k)),
                 GUIDE_Y + 2.0 / math.cos(math.radians(30)) * math.sin(math.radians(60 * k))) for k in range(6)]
        nut = prism(hexp, *NUT_Z).fuse(ccyl(2.5, *WASHER_Z, xy=xy)).cut(ccyl(1.0, NUT_Z[0] - 1, WASHER_Z[1] + 1, xy=xy))
        P(f"compass_guide_nut{i}", nut, color=C["steel"], metal=True, role="hardware",
          name=f"Slide guide nut and washer {i + 1} (M2)", material="steel M2 nut + O5 washer",
          touches=(f"compass_guide_screw{i}",))
    endb = box(29.5, 77.0, 33.5, BAR[0] - TRAVEL - 0.05, 89.0, L.Z_FACE0)
    endb = endb.cut(cyl((31.0, 85.0, 36.3), (BAR[0], 85.0, 36.3), 4.2))
    nm, x, y, size, zb = _screw("slide_end_stop")
    endb = endb.cut(screw_pilot(x, y, size, zb))
    P("compass_slide_stop", endb, color=C["petg"], name="Slide end stop (5 mm) and spring seat", material="PETG")
    nm, x, y, size, zb = _screw("slide_rest_stop")
    rest = box(BAR[1] + 0.05, 77.0, 33.5, REST_X1, 89.0, L.Z_FACE0).cut(screw_pilot(x, y, size, zb))
    P("compass_slide_rest", rest, color=C["petg"], name="Slide rest stop", material="PETG")
    P("compass_slide_spring", kit.spring((31.0, 85.0, 36.3), (BAR[0], 85.0, 36.3), 3.6, wire=0.5, coils=7),
      node="compass_slide_spring", color=C["steel"], metal=True, role="spring", name="Slide return spring",
      material="steel", check=False, tol=0.2, ang=0.8)

    # detent
    P("compass_detent_ball", Pos(DET_XY[0], DET_XY[1], BALL_Z) * Sphere(1.5), color=C["steel"], metal=True,
      role="hardware", name="Detent ball", material="steel O3 ball")
    P("compass_detent_spring", kit.spring((DET_XY[0], DET_XY[1], 31.0), (DET_XY[0], DET_XY[1], BALL_Z - 1.5), 3.0,
                                          wire=0.4, coils=6),
      color=C["steel"], metal=True, role="spring", name="Detent spring", material="steel", check=False, tol=0.2, ang=0.8)

    # ticks on the face round the well
    for k in range(16):
        b = 22.5 * k
        major = k % 4 == 0
        r1_ = 35.5 if major else 34.5
        w = 0.9 if major else 0.8
        a = math.degrees(w / 2 / 33.0)
        pts = [_bear(33.0, b - a), _bear(r1_, b - a * 33 / r1_), _bear(r1_, b + a * 33 / r1_), _bear(33.0, b + a)]
        P(f"compass_tick{k:02d}", prism_rel(pts, L.Z_FACE1, L.Z_FACE1 + 0.05), color=C["brown"],
          name=f"Rose tick {b:g}", material="PLA engraving brown (face swap layer)", check=False)

    labels = []
    for txt, b in (("N", 0), ("NE", 45), ("E", 90), ("SE", 135), ("S", 180), ("SW", 225), ("W", 270), ("NW", 315)):
        x, y = kit.bearing_xy(CX, CY, 37.5 if len(txt) == 1 else 42.0, b)   # NE/SE/SW/NW clear the standoff screw heads
        labels.append(Label(f"compass_lbl_{txt}", txt, (x, y, L.Z_FACE1 + 0.06), (0, 0, 1), (0, 1, 0),
                            3.5 if len(txt) == 1 else 2.5, font="caps", color=C["brown"]))

    nodes = [
        Node("lever", "slide", "revolute", (P_W[0], P_W[1], 0.0), (0, 0, 1), "lever"),
        Node("compass_slide_spring", None, "stretch", (31.0, 85.0, 36.3), (1, 0, 0), "slide",
             scale=-1.0 / (BAR[0] - 31.0), lo=0.0, hi=TRAVEL),
        Node("compass_lever_spring", "slide", "stretch", (SPR_X, 89.5, 29.5), (0, 1, 0), "lever",
             scale=(SPR_X - P_W[0]) * math.pi / 180.0 / (CY + ARM_Y[0] + 1.0 - 89.5), lo=0.0, hi=THETA),
    ]

    s_mid = round(slide_of_dial(264.0), 3)
    poses = {
        "p2_leg1_NE": {"dial": 1125, "wheel1": 955, "wheel2": 785},
        "p2_leg2_S": {"dial": 540, "wheel1": 710, "wheel2": 785},
        "p2_half_click": {"dial": 101.25, "wheel1": -20, "wheel2": 100},
        "p2_click_before_W": {"dial": 247.5, "wheel1": 350, "wheel2": 65},
        "p2_nose_dropped": {"dial": 256.0, "wheel1": 350, "wheel2": 65, "lever": "hi"},
        "p2_drag_mid": {"dial": 264.0, "wheel1": 350, "wheel2": 65, "lever": "hi", "slide": s_mid},
        "p2_released": {"dial": 270, "wheel1": 350, "wheel2": 65, "lever": "hi", "slide": TRAVEL},
    }

    notes = NOTES[:]
    tray_cuts = [cyl((OVR_XY[0], OVR_XY[1], L.Z_SKIN - 0.5), (OVR_XY[0], OVR_XY[1], L.Z_FLOOR + 0.5), 2.2)]
    face_cuts = [screw_face_cut(x, y, size) for (_, x, y, size, _) in SCREWS]
    return Module("compass", parts=parts, nodes=nodes, labels=labels, vars={"lever": {"hi": round(THETA, 4)}},
                  poses=poses, notes=notes, tray_cuts=tray_cuts, face_cuts=face_cuts)


NOTES = [
    "FLAW: the spec puts the fence at bearing 180 and runs the slide along X, so while the cam drags the lever the "
    "fence slides 5 mm sideways inside the gates (about 11.7 deg at the rim); gates 1.5x the fence width cannot allow "
    "that, and no gate can both accept the demo's symmetric +-11.5 deg and reject 22.5 deg. FIX: each gate is 11.45 mm "
    "wide (4.8x the 2.4 mm fence) and asymmetric about the fence; the fence drops for wheel offsets -16.5..+5 deg and "
    "the full release works for -4.5..+5 deg. Every state the player can reach by clicks is 0 or +-2.5 deg off "
    "(accepted) or at least 20 deg off (rejected), so the lock gives the demo's answer in every reachable state.",
    "DEVIATION: the bracket standoff at (40, 98) sits in the lever's corridor, so the lever pivot is at (52.5, 98.72), "
    "14 mm from the nose; the lever drops 11.48 deg (lever hi).",
    "DEVIATION: at the key lock's request the bracket reaches X 99.25 over Y 111..140 (layout BRACKET x1 = 94) to lid "
    "its rotor and bolt channel, and has five O2.4 holes at (51.3, 125), (59.6, 137.6), (68.4, 137.6), (92, 114), (92, 126).",
    "DEVIATION: layout moved CAP_PIVOT to (CX, CY + 6.5), on the keyway's long side, after this module reported only "
    "0.5 mm of wall at the old point; the O2 x 3 pivot hole now has 3 mm of wall to the keyway, and the post's D-flat "
    "was moved to the -Y side so the hole does not break through it.",
    "DEVIATION: the detent ball clicks into 16 radial grooves in the dial's underside at r 26..31.6 (bearing 0, ball on a "
    "column of the bracket), so the silk-bronze dial carries the light detent load; every other place is blocked "
    "(the diagonals by the bracket standoffs, E/N/W by the envelope edge, S by the lever).",
    "DEVIATION: the detent ball is modelled pressed down onto the land between notches (top 0.02 below the dial), "
    "because a node cannot make it rise at each click; selftest shows it rises 0.38 mm into a notch at every 22.5 deg.",
    "DEVIATION: the post has a D-flat at 7 mm on the -Y side that keys the two fixed spacers and the bracket, so a wheel never drags "
    "its neighbour; it goes in from above after the pack is stacked and is glued into the bracket. The flange retains the dial.",
    "DEVIATION: each wheel is a splined hub carrying the drive pins plus a gated ring (16 teeth, 0.8 high), so "
    "re-indexing a ring moves its gate relative to its pins; the cam re-indexes on the dial's 16-tooth spline.",
    "DEVIATION: the cam notch's hook face is undercut 15 deg at the end of the drag (1 deg when it first meets the nose) "
    "and has a 45 deg lead chamfer over its outer 0.5 mm, so a nose that drops only 0.4 mm (fence landing on a wrong "
    "wheel) is lifted out instead of hooked; the nose has a matching 18 deg neck. That lift-out was not checked "
    "with geometry.",
    "DEVIATION: the dial needs supports under its ring when printed (its spline sleeve hangs below the body); every other "
    "printed part prints flat without supports (slide upside down, lever and bracket base down, post flange down).",
    "DEVIATION: everything that hangs from the face plate is held by countersunk screws driven down through the plate "
    "from the instrument face (heads flush; Module.face_cuts carries each O-clearance hole with its 90 deg countersink). "
    "M2 (O2.4 through, O4.0 at the face, O1.6 x 6 pilot): the four bracket standoffs at (40, 98), (88, 98), (40, 152), "
    "(88, 152). M2 through-bolts with a nut and washer under the slide: the two slide guide studs at (48, 83) and (68, 83) "
    "(a head under the slide cannot pass its slot, so each stud goes in collar-up from above and the screw runs through it). "
    "M3 (O3.4 through, O6.4 at the face, O2.5 x 6 pilot): the slide end stop at (33.2, 79.5) and the slide rest stop at "
    "(81.3, 83), which is widened to X 84.5 for wall round the pilot. M3 does not fit the standoffs: an O6.4 countersink "
    "at 36.1 mm from the compass centre leaves only 0.6 mm of plate to the dial hole. The NE/SE/SW/NW labels moved out "
    "to r 42 so they do not sit on the standoff heads.",
    "DEVIATION (design rule 3, service override): a O2.2 hole through the tray floor at (61, 78.2) (Module.tray_cuts) "
    "lines up with a 45 deg wedge on a tab hanging from the slide. To open the tail drawer without the combination: "
    "lift the back skin, push a O2 rod (a straightened paper clip, 40 mm) straight in through the hole; it meets the "
    "wedge 21.2 mm above the tray floor, and 5 mm more push drives the slide 5 mm toward -X to its chassis stop, so the hook "
    "lets the drawer spring out. Withdraw the rod and the return spring re-sets the slide.",
    "REQUEST: shell: a matching O2.2 hole through the back skin at (61, 78.2), under the back-cover label, for the override rod.",
    "REQUEST: compartments: the hook reaches over the tail-zone wall at Z 34.8 (wall top 34.5) and down to Z 34.8 over "
    "the drawer at Y 60..67.4, X 48..60.5; keep the drawer's top at or below Z 34.25 there and the striker pin O3 at (60, 69).",
]


# ============================================================================= self test
def _demo_set(st, a):
    """The 2D demo's setA: lost motion of LOST = 170 between dial/wheel1 and wheel1/wheel2."""
    LOST = 170.0
    d, b, c = a, st[1], st[2]
    b = min(max(b, d - LOST), d + LOST)
    c = min(max(c, b - LOST), b + LOST)
    return (d, b, c)


def _turn(st, to, step=1.0):
    d = st[0]
    sgn = 1 if to > d else -1
    while abs(to - d) > 1e-9:
        d = d + sgn * min(step, abs(to - d))
        st = _demo_set(st, d)
    return st


def selftest():
    mod = build()
    nodes = kit.all_nodes([mod])
    hi = mod.vars["lever"]["hi"]
    parts = {p.id: p for p in mod.parts}
    res = []

    def shape(pid, state):
        return kit.posed(parts[pid], nodes, state)

    def vol(a, b, state):
        sa, sb = shape(a, state), shape(b, state)
        if not kit._bb_overlap(sa.bounding_box(), sb.bounding_box()):
            return 0.0
        x = sa.intersect(sb)
        if x is None:
            return 0.0
        return sum(c.volume for c in x) if isinstance(x, (list, tuple)) else x.volume

    def gap(a, b, state):
        return shape(a, state).distance_to(shape(b, state))

    def lever_hits(state, against):
        return {k: round(vol("compass_lever", k, state), 2) for k in against}

    def all_clear(state):
        h = kit.interference([p for p in mod.parts], nodes, state)
        return h

    PACK = ("compass_cam", "compass_wheel1_ring", "compass_wheel2_ring", "compass_wheel1_hub", "compass_wheel2_hub")

    # 1. lost motion -----------------------------------------------------------------------------------------
    for (a, b, var, fixed) in (("compass_pin_cam", "compass_pin_w1f", "dial", {"wheel1": 0}),
                               ("compass_pin_w1b", "compass_pin_w2f", "wheel1", {"wheel2": 0})):
        rows, ok = [], True
        for sgn in (1, -1):
            st = lambda v: {**fixed, var: sgn * v}  # noqa: E731
            g170 = gap(a, b, st(170))
            g168 = gap(a, b, st(168))
            v168 = vol(a, b, st(168))
            v173 = vol(a, b, st(173))
            ok &= g170 < 0.2 and v168 == 0 and g168 > 0.2 and v173 > 0.5
            rows.append(f"{var}={sgn * 170:+d}: gap {g170:.3f} mm; +-168 gap {g168:.2f}; +-173 overlap {v173:.2f} mm3")
        res.append((f"lost motion {a} vs {b}", ok, "; ".join(rows)))
    # where exactly the pins touch
    lo, hi_ = 168.0, 173.0
    for _ in range(25):
        mid = (lo + hi_) / 2
        if gap("compass_pin_cam", "compass_pin_w1f", {"dial": mid}) > 1e-4:
            lo = mid
        else:
            hi_ = mid
    res.append(("pins touch at", True, f"relative turn {lo:.2f} deg (demo LOST = 170)"))

    # 2. combination ------------------------------------------------------------------------------------------
    st = (0.0, 60.0, -80.0)                                       # the demo's fresh() state
    st = _turn(st, 3 * 360 + 45)                                  # three turns right to NE
    st = _turn(st, 540)                                           # left, once past NE, to S
    st = _turn(st, 630)                                           # right to W
    m = [x % 360 for x in st]
    ok = abs(m[0] - 270) < 1e-6 and abs(m[1] - 350) < 1e-6 and abs(m[2] - 65) < 1e-6
    res.append(("demo sequence ends at the gate", ok, f"dial {st[0]:g} ({m[0]:g}), wheel1 {st[1]:g} ({m[1]:g}), wheel2 {st[2]:g} ({m[2]:g})"))
    # pins agree with the demo's clamp along the whole sequence (wheel follows only at |diff| = 170.4)
    open_state = {"dial": st[0], "wheel1": st[1], "wheel2": st[2], "lever": hi, "slide": TRAVEL}
    h = all_clear(open_state)
    res.append(("open state (dial 630, lever down, slide 5) clear", not h, str(h) if h else "no interference"))
    base = {"dial": 270.0, "wheel1": 350.0, "wheel2": 65.0}
    for (lbl, var, ring_id) in (("wheel1", "wheel1", "compass_wheel1_ring"), ("wheel2", "wheel2", "compass_wheel2_ring"),
                                ("dial", "dial", "compass_cam")):
        rows, ok = [], True
        for off in (22.5, -22.5):
            for (d_, s_) in ((256.0, 0.0), (270.0, TRAVEL)):
                stt = {**base, "dial": d_, "lever": hi, "slide": s_}
                stt[var] = stt[var] + off
                v_ = vol("compass_lever", ring_id, stt)
                ok &= v_ > 0.5
                rows.append(f"{off:+g} (dial {stt['dial']:g}, slide {s_:g}): {v_:.1f} mm3")
        res.append((f"{lbl} 22.5 deg off blocks the lever ({ring_id})", ok, "; ".join(rows)))

    # tolerance windows (wheel offset in deg)
    def window(var, ring_id, s_):
        good = []
        for off in np.arange(-25.0, 25.01, 0.5):
            stt = {**base, "dial": 256.0 if s_ == 0 else 270.0, "lever": hi, "slide": s_}
            stt[var] += off
            if vol("compass_lever", ring_id, stt) <= 0.5:
                good.append(off)
        return (min(good), max(good)) if good else None
    w_drop = window("wheel1", "compass_wheel1_ring", 0.0)
    w_rel = window("wheel1", "compass_wheel1_ring", TRAVEL)
    ok = w_drop and w_rel and w_rel[0] <= -2.5 and w_rel[1] >= 2.5 and w_drop[0] > -20 and w_drop[1] < 20
    res.append(("gate tolerance (wheel1; wheel2 is identical)", bool(ok),
                f"fence drops for offsets {w_drop[0]:+g}..{w_drop[1]:+g} deg; fence fits at 5 mm travel for {w_rel[0]:+g}..{w_rel[1]:+g} deg; "
                f"so the full release works for {max(w_drop[0], w_rel[0]):+g}..{min(w_drop[1], w_rel[1]):+g} deg (every reachable click state is 0 or +-2.5 off, or >= 20 off)"))

    # 3. release ----------------------------------------------------------------------------------------------
    al = {"wheel1": 350.0, "wheel2": 65.0, "lever": hi, "slide": 0.0}
    def nose_v(d_, s_=0.0):
        return vol("compass_lever", "compass_cam", {**al, "dial": d_, "slide": s_})
    lo, hi_ = 247.5, 257.0
    ok0 = nose_v(lo) > 0.5 and nose_v(hi_) <= 0.5
    for _ in range(14):
        mid = (lo + hi_) / 2
        if nose_v(mid) > 0.5:
            lo = mid
        else:
            hi_ = mid
    d_drop = hi_
    h = all_clear({**al, "dial": 256.0})
    res.append(("nose first drops fully", ok0 and not h,
                f"at dial {d_drop:.2f} deg (slide 0); at 256 deg, lever down, slide 0: {'clear' if not h else h}; "
                f"hook meets the nose at {D_CONTACT:.2f} deg"))
    rows, ok = [], True
    for d_ in (258.0, 260.0, 262.0, 264.0, 266.0, 268.0, 269.0):
        s_ = slide_of_dial(d_)
        stt = {**al, "dial": d_, "slide": s_}
        h = all_clear(stt)
        behind = nose_v(d_, max(0.0, s_ - 0.3))
        ok &= (not h) and (behind > 0.05 or s_ < 0.3)
        rows.append(f"{d_:g}: slide {s_:.2f} {'clear' if not h else h}, 0.3 mm less -> {behind:.2f} mm3")
    res.append(("cam drags the slide (slide = formula)", ok, "; ".join(rows)))
    h = all_clear({**al, "dial": 270.0, "slide": TRAVEL})
    res.append(("dial 270, lever down, slide 5", not h, "clear" if not h else str(h)))
    # the slide meets its chassis stop at 5 mm
    g = gap("compass_slide", "compass_slide_stop", {"slide": TRAVEL})
    v6 = vol("compass_slide", "compass_slide_stop", {"slide": TRAVEL + 0.6})
    res.append(("slide stop in the chassis at 5 mm", g < 0.1 and v6 > 0.5, f"gap at 5 mm {g:.3f}; at 5.6 mm overlap {v6:.1f} mm3"))

    # 4. catch ------------------------------------------------------------------------------------------------
    ts = L.TAIL_STRIKER
    pin = cyl((ts["x"], ts["y"], ts["z0"]), (ts["x"], ts["y"], ts["z1"]), ts["d"])
    hook0 = shape("compass_slide", {})
    hook5 = shape("compass_slide", {"slide": TRAVEL})
    v_rest = hook0.intersect(pin)
    v_rest = sum(c.volume for c in v_rest) if isinstance(v_rest, (list, tuple)) else (v_rest.volume if v_rest else 0)
    moved = Pos(0, -3, 0) * pin
    v3 = hook0.intersect(moved)
    v3 = sum(c.volume for c in v3) if isinstance(v3, (list, tuple)) else (v3.volume if v3 else 0)
    sweep = cyl((ts["x"], ts["y"] - 22, ts["z0"]), (ts["x"], ts["y"] - 22, ts["z1"]), ts["d"]).fuse(pin).fuse(
        box(ts["x"] - 1.5, ts["y"] - 22, ts["z0"], ts["x"] + 1.5, ts["y"], ts["z1"]))
    st5 = {"slide": TRAVEL, "lever": hi, "dial": 270, "wheel1": 350, "wheel2": 65}
    hits5 = [p.id for p in mod.parts if p.check and (lambda s_: kit._bb_overlap(s_.bounding_box(), sweep.bounding_box()) and
             (lambda x: (sum(c.volume for c in x) if isinstance(x, (list, tuple)) else (x.volume if x else 0)) > 0.01)(s_.intersect(sweep)))(kit.posed(p, nodes, st5))]
    cover = 60.5 - (ts["x"] - ts["d"] / 2)
    res.append(("catch holds at slide 0", v_rest < 0.01 and v3 > 0.5,
                f"pin in place: {v_rest:.2f} mm3; pin 3 mm toward -Y: {v3:.1f} mm3 into the hook; hook covers {cover:.1f} mm of the pin, past its centreline by {60.5 - ts['x']:.1f}"))
    res.append(("catch free at slide 5", not hits5, f"pin swept 22 mm toward -Y: {'no contact' if not hits5 else hits5}"))
    # re-latch: drawer pushed home at slide 0, the pin cams the hook aside; minimum slide that lets the pin pass
    need = []
    for y in np.arange(58.0, 69.01, 0.5):
        p_ = Pos(0, y - ts["y"], 0) * pin
        lo, hi_ = 0.0, TRAVEL
        if not (lambda x: (sum(c.volume for c in x) if isinstance(x, (list, tuple)) else (x.volume if x else 0)) > 0.01)(hook0.intersect(p_)):
            need.append(0.0); continue
        for _ in range(12):
            mid = (lo + hi_) / 2
            sh = Pos(-mid, 0, 0) * hook0
            x = sh.intersect(p_)
            v_ = sum(c.volume for c in x) if isinstance(x, (list, tuple)) else (x.volume if x else 0)
            if v_ > 0.01:
                lo = mid
            else:
                hi_ = mid
        need.append(hi_)
    res.append(("ramp re-latches the drawer", max(need) < TRAVEL and need[-1] == 0.0,
                f"pushing the drawer home moves the slide at most {max(need):.2f} mm (< 5); it snaps back once the pin is home"))

    # 5. full circle, lever up ---------------------------------------------------------------------------------
    bad = []
    n = 0
    for start in ((0.0, 0.0, 0.0), (0.0, 150.0, -100.0), (0.0, -170.0, 0.0), (270.0, 350.0, 65.0)):
        for sgn in (1, -1):
            s0 = start
            for k in range(1, 17):
                s0 = _demo_set(s0, start[0] + sgn * 22.5 * k)
                stt = {"dial": s0[0], "wheel1": s0[1], "wheel2": s0[2]}
                h = all_clear(stt)
                n += 1
                if h:
                    bad.append((stt, h))
    res.append(("full turns, lever up, every 22.5 deg", not bad, f"{n} states clear" if not bad else str(bad[:3])))

    # 6. detent -----------------------------------------------------------------------------------------------
    ball_up = Pos(0, 0, BALL_RISE) * parts["compass_detent_ball"].shape
    vs = []
    for d_ in (0.0, 22.5, 247.5, 270.0, 11.25):
        dial = shape("compass_dial", {"dial": d_})
        x = dial.intersect(ball_up)
        vs.append(sum(c.volume for c in x) if isinstance(x, (list, tuple)) else (x.volume if x else 0))
    res.append(("detent clicks every 22.5 deg", max(vs[:4]) < 0.01 and vs[4] > 0.05,
                f"ball raised {BALL_RISE} mm sits in a notch at 0/22.5/247.5/270 (overlap {max(vs[:4]):.3f}); "
                f"half-way (11.25) it would cut {vs[4]:.2f} mm3 into the dial, so it is pressed down"))

    # 6b. service override ---------------------------------------------------------------------------------------
    def vol_any(tool, state, only=None):
        hit = {}
        for p in mod.parts:
            if not p.check or (only and p.id not in only):
                continue
            s_ = kit.posed(p, nodes, state)
            if not kit._bb_overlap(s_.bounding_box(), tool.bounding_box()):
                continue
            x = s_.intersect(tool)
            v_ = sum(c.volume for c in x) if isinstance(x, (list, tuple)) else (x.volume if x else 0)
            if v_ > 0.01:
                hit[p.id] = round(v_, 2)
        return hit

    def rod(top):
        return cyl((OVR_XY[0], OVR_XY[1], L.Z_FLOOR), (OVR_XY[0], OVR_XY[1], top), 2.0)
    r0 = vol_any(rod(OVR_Z_TOUCH - 0.2), {})
    r1 = vol_any(rod(OVR_Z_TOUCH + 1.5), {}, only=("compass_slide",))
    rows, ok = [], not r0 and bool(r1)
    for s_ in (1.0, 2.5, 4.0, TRAVEL):
        h = vol_any(rod(OVR_Z_TOUCH + s_ - 0.15), {"slide": s_})
        ok &= not h
        rows.append(f"slide {s_:g}: rod top {OVR_Z_TOUCH + s_ - 0.15:.2f} {'clear' if not h else h}")
    res.append(("service override rod drives the slide", ok,
                f"rod path to Z {OVR_Z_TOUCH - 0.2:.1f} clear at slide 0 ({r0 or 'no contact'}); 1.5 mm higher it meets the "
                f"wedge ({r1}); " + "; ".join(rows) + "; at slide 2 the hook is already clear of the striker"))

    # 6c. star cap swing zone -----------------------------------------------------------------------------------
    cap = ccyl(L.CAP_D / 2, 41.0, 42.5)
    zone = None
    for a in np.arange(0.0, 150.01, 5.0):
        c_ = cap.rotate(Axis((L.CAP_PIVOT[0], L.CAP_PIVOT[1], 0), (0, 0, -1)), a)
        zone = c_ if zone is None else zone.fuse(c_)
    reach = max(math.hypot(v.X - CX, v.Y - CY) for v in zone.vertices())
    worst = {}
    for d_ in np.arange(0.0, 360.0, 7.5):
        for p in mod.parts:
            s_ = kit.posed(p, nodes, {"dial": d_})
            if not kit._bb_overlap(s_.bounding_box(), zone.bounding_box()):
                continue
            x = s_.intersect(zone)
            v_ = sum(c.volume for c in x) if isinstance(x, (list, tuple)) else (x.volume if x else 0)
            if v_ > 1e-4:
                worst[p.id] = max(worst.get(p.id, 0), round(v_, 4))
    end = _rot_about((0.0, 0.0), (L.CAP_PIVOT[0] - CX, L.CAP_PIVOT[1] - CY), -150.0)
    res.append(("star cap swing zone clear (every part incl. inlays, 48 dial angles)", not worst,
                f"cap O13 swept 150 deg cw about {L.CAP_PIVOT}, ends at ({CX + end[0]:.2f}, {CY + end[1]:.2f}), reaches "
                f"{reach:.1f} mm from the centre; {'nothing inside' if not worst else worst}"))

    # 6d. face-plate screws ------------------------------------------------------------------------------------
    import shell as _shell
    plate = next(p for p in _shell.build(face_cuts=[]).parts if p.id == "shell_face").shape
    cut_plate = next(p for p in _shell.build(face_cuts=mod.face_cuts).parts if p.id == "shell_face").shape
    vars_ = kit.all_vars([mod])
    moving = [p for p in mod.parts if p.check and p.node != "fixed"]
    rows, ok = [], bool(cut_plate.is_valid)
    for (nm, x, y, size, zb) in SCREWS:
        d, D, _, dn = SCREW_SIZES[size]
        bottom = (NUT_Z[0] - 0.35) if zb is None else zb
        screw = ccyl(dn / 2, bottom, L.Z_FACE1, xy=(x, y)).fuse(screw_face_cut(x, y, size))
        hits = set()
        for pname, pose in {**L.POSES, **mod.poses}.items():
            stt = kit.resolve_pose(pose, vars_)
            for p in moving:
                if not kit.present(p, stt):
                    continue
                s_ = kit.posed(p, nodes, stt)
                if not kit._bb_overlap(s_.bounding_box(), screw.bounding_box()):
                    continue
                xx = s_.intersect(screw)
                v_ = sum(c.volume for c in xx) if isinstance(xx, (list, tuple)) else (xx.volume if xx else 0)
                if v_ > 0.01:
                    hits.add((pname, p.id))
        # head inside solid plate with 1 mm all round
        ring_ = ccyl(D / 2 + 1.0, L.Z_FACE0, L.Z_FACE1, xy=(x, y))
        xx = plate.intersect(ring_)
        solid = (sum(c.volume for c in xx) if isinstance(xx, (list, tuple)) else xx.volume) / ring_.volume
        w, sl = L.REEL_WINDOW, L.SL_SLOT
        far = (math.hypot(x - CX, y - CY) - D / 2 >= L.DIAL_HOLE_D / 2 + 1.0
               and not (w["x0"] - D / 2 - 1 < x < w["x1"] + D / 2 + 1 and w["y0"] - D / 2 - 1 < y < w["y1"] + D / 2 + 1)
               and not (sl["x0"] - D / 2 - 1 < x < sl["x1"] + D / 2 + 1 and sl["y0"] - D / 2 - 1 < y < sl["y1"] + D / 2 + 1)
               and not (99.2 - D / 2 - 1 < x < 102.6 + D / 2 + 1))
        good = not hits and solid > 0.999 and far
        ok &= good
        rows.append(f"{nm} {size} ({x:g}, {y:g}): {'ok' if good else 'BAD'}"
                    f"{'' if not hits else ' hits ' + str(sorted(hits)[:3])}; plate round the head {100 * solid:.1f}% solid; "
                    f"rim {math.hypot(x - CX, y - CY) - D / 2 - L.DIAL_HOLE_D / 2:.1f} mm from the dial hole")
    res.append(("face-plate screws: clear of moving parts in every pose, heads in solid plate", ok,
                f"face plate with these cuts valid: {cut_plate.is_valid}; " + "; ".join(rows)))

    # 7. envelope and height ----------------------------------------------------------------------------------
    env = L.ENVELOPE["compass"]
    out = []
    zmax = 0.0
    for name, pose in {"rest": {}, **mod.poses}.items():
        stt = kit.resolve_pose(pose, kit.all_vars([mod]))
        for p in mod.parts:
            s_ = kit.posed(p, nodes, stt)
            bb = s_.bounding_box()
            zmax = max(zmax, bb.max.Z if p.check else 0)
            if p.check and not kit.in_envelope(p, s_, env):
                out.append((name, p.id))
    res.append(("inside the envelope in every pose, nothing above Z 42.5", not out and zmax <= L.Z_FACE1 + 1e-6,
                f"highest checked part top Z {zmax:.2f}; outside: {out if out else 'none'}"))
    return res
