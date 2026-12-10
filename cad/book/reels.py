"""Puzzle 4, The Astronomer's Reels: five-reel word lock, spring-driven locking bar, door pawl.

World coordinates, rest pose (book closed, every reel at 0 = face 0 'A' on top, bar 0, pawl 0).

How it works
------------
* A Ø6 steel axle along X at (REEL_Y, REEL_Z) is pressed into two bearing blocks hung from the
  face-plate underside. A detent rail joins the blocks at the bottom.
* Each reel is a PLA+ hub (bore on the axle) and a bronze letter ring pressed on the hub's
  ten-tooth spline. Along X a hub is: a small core (the tab slot), a Ø20 flange, and the ring seat.
  The flange carries ten V detent notches and, inside one of them, the bar keyway.
* The PETG locking bar runs along X on the tail side of the reels, a little above the axle. Its five
  tabs point at the axle and rest against the -X faces of the flanges; a steel spring drives it +X.
  It can only move when every keyway faces its tab; then it travels 4 mm to a stop in the chassis.
* A steel ball on a steel spring in each tower of the detent rail clicks into the flange's V notches.
* The bar's far end carries a cam. The cam lifts a follower on the door pawl, a bell crank pivoting
  on a vertical steel pin, so the hook on the +X side of the door striker swings toward +Y.
"""
from __future__ import annotations

import math

import numpy as np
from build123d import Axis, Face, Pos, Vector, Wire, extrude

import kit
import layout as L
from kit import Label, Module, Node, Part, box, cyl

C = L.C
AY, AZ = L.REEL_Y, L.REEL_Z
AXIS_REEL = Axis((0, AY, AZ), (-1, 0, 0))     # same sense as the reel nodes

# ----------------------------------------------------------------------------- reel dimensions
APOTHEM = L.REEL_AF / 2                        # 12
R_CIRC = APOTHEM / math.cos(math.radians(18))  # 12.618, swept radius of the ring
RING_W = 8.4                                   # letter ring width (see FLAW note)
R_BORE = 3.2                                   # hub bore on the Ø6 axle (0.2 per side)
R_CORE = 6.0                                   # hub core inside the tab slot
R_FL = 10.0                                    # flange rim
FL_T = 4.35                                    # flange thickness (keyway length)
R_SEAT, R_TOOTH, TOOTH_W = 8.5, 9.3, 2.0       # ring seat spline
NOTCH_DEPTH, NOTCH_HALF = 1.2, 55.0            # V notch: depth at the rim, half included angle (deg)
TAB_T, TAB_W = 2.0, 1.8                        # tab thickness along X, width across
R_TAB_TIP = 6.3
KEY_W, R_KEY_FLOOR = TAB_W + 2 * L.CLEAR_SHORT, R_TAB_TIP - L.CLEAR   # keyway sides: short sliding fit
PSI_TAB = -72.0                                # tab direction (= hub direction of face 2 at rest)
BALL_D = 3.0
BALL_DX = -7.3                                 # ball centre X relative to the reel centre


def xc(i):
    return L.REEL_X[i]


def rest_dir(psi):
    """(y, z) unit vector at angle psi (deg) about the reel axis; psi = 0 is +Z, -36 is face 1 (tail side)."""
    a = math.radians(psi)
    return (math.sin(a), math.cos(a))


def face_psi(j):
    return -36.0 * j


def target_face(i):
    return L.RING.index(L.TARGET[i])


def target_deg(i):
    return 36.0 * target_face(i)


def about_axis(shape, psi):
    """Rotate a feature built pointing +Z (psi = 0) round to angle psi."""
    return shape.rotate(AXIS_REEL, psi) if psi else shape


# ----------------------------------------------------------------------------- small helpers
def prism_x(pts_yz, x0, x1):
    """Polygon given in the YZ plane (y, z) extruded from x0 to x1."""
    w = Wire.make_polygon([Vector(x0, y, z) for y, z in pts_yz], close=True)
    return extrude(Face(w), amount=x1 - x0, dir=(1, 0, 0))


def prism_z(pts_xy, z0, z1):
    w = Wire.make_polygon([Vector(x, y, z0) for x, y in pts_xy], close=True)
    return extrude(Face(w), amount=z1 - z0, dir=(0, 0, 1))


def xcyl(x0, x1, r, y=AY, z=AZ):
    return cyl((x0, y, z), (x1, y, z), 2 * r)


def zcyl(x, y, z0, z1, r):
    return cyl((x, y, z0), (x, y, z1), 2 * r)


def radial_box(x0, x1, r0, r1, w, psi):
    """Box spanning radius r0..r1 from the axle and width w across, pointing at angle psi."""
    return about_axis(box(x0, AY - w / 2, AZ + r0, x1, AY + w / 2, AZ + r1), psi)


def fuse_all(shapes):
    s = shapes[0]
    for t in shapes[1:]:
        s = s.fuse(t)
    return s.clean()


# ----------------------------------------------------------------------------- reels
def decagon_pts(r_apothem):
    rc = r_apothem / math.cos(math.radians(18))
    pts = []
    for k in range(10):
        psi = 18.0 + 36.0 * k             # vertices sit half-way between face normals
        y, z = rest_dir(psi)
        pts.append((AY + rc * y, AZ + rc * z))
    return pts


def seat(i):
    x0, x1 = xc(i) - RING_W / 2, xc(i) + RING_W / 2
    s = xcyl(x0, x1, R_SEAT)
    teeth = [radial_box(x0, x1, R_SEAT - 0.3, R_TOOTH, TOOTH_W, -36.0 * k - 18.0) for k in range(10)]
    return fuse_all([s, *teeth])


def letter_ring(i):
    x0, x1 = xc(i) - RING_W / 2, xc(i) + RING_W / 2
    return prism_x(decagon_pts(APOTHEM), x0, x1).cut(seat(i))


def v_notch(x0, x1, psi):
    apex = R_FL - NOTCH_DEPTH
    top = R_FL + 1.0
    hw = (top - apex) * math.tan(math.radians(NOTCH_HALF))
    tri = prism_x([(AY, AZ + apex), (AY - hw, AZ + top), (AY + hw, AZ + top)], x0, x1)
    return about_axis(tri, psi)


def hub(i):
    c = xc(i)
    xf0, xf1 = c - RING_W / 2 - FL_T, c - RING_W / 2          # flange
    xk0 = c - 15.0 + RING_W / 2 + 0.2                          # core starts 0.2 after the previous ring seat
    core = xcyl(xk0, xf0, R_CORE)
    flange = xcyl(xf0, xf1, R_FL)
    h = fuse_all([core, flange, seat(i)])
    for j in range(10):
        h = h.cut(v_notch(xf0 - 0.05, xf1, face_psi(j)))
    # the bar keyway, inside the notch that faces the tab when the target letter is on top
    kpsi = face_psi(target_face(i) + 2)
    h = h.cut(radial_box(xf0 - 0.05, xf1, R_KEY_FLOOR, R_FL + 1.0, KEY_W, kpsi))
    return h.cut(xcyl(xk0 - 1, c + RING_W / 2 + 1, R_BORE)).clean()


# ----------------------------------------------------------------------------- frame
BLK_L = (34.0, 37.0)
BLK_R = (L.REEL_X[4] + RING_W / 2 + 0.2, L.REEL_X[4] + RING_W / 2 + 3.2)   # 112.4 .. 115.4
BAR_A = dict(y0=193.5, y1=197.0, z0=30.5, z1=36.0)            # bar section along the reels
BAR_B = dict(y0=196.5, y1=200.0, z0=30.5, z1=36.0)            # bar section past the right block
BAR_X0 = 34.25                                                # bar's left end at rest
BAR_TRAVEL = 4.0
STOP_X = 137.25                                               # bar's end meets the stop here at 4 mm
BAR_X1 = STOP_X - BAR_TRAVEL                                  # 133.25
RAIL = dict(y0=204.0, y1=216.0, z0=12.0, z1=16.5)
TOWER_Y = (206.6, 213.4)
TOWER_Z1 = AZ - R_FL - L.CLEAR                                # 19.15


def ball_centre_r():
    return (R_FL - NOTCH_DEPTH) + (BALL_D / 2) / math.sin(math.radians(NOTCH_HALF))


# Screws: down through the face plate (countersunk, heads flush on the face) into a pilot hole in the part.
# (x, y, size, part id). M3: Ø3.4 through, Ø6.4 countersink, Ø2.5 pilot. M2: Ø2.4, Ø4.0, Ø1.6 pilot.
SCREWS = [
    (39.5, 193.0, "M3", "reels_block_l"), (37.5, 227.0, "M3", "reels_block_l"),
    (115.0, 193.0, "M3", "reels_block_r"), (115.0, 227.0, "M3", "reels_block_r"),
    (123.5, 203.0, "M3", "reels_hanger"), (125.0, 211.5, "M3", "reels_hanger"),
    (139.75, 198.5, "M2", "reels_bar_stop"),
]
SCREW_SIZE = {"M3": dict(hole=3.4, head=6.4, pilot=2.5), "M2": dict(hole=2.4, head=4.0, pilot=1.6)}
PAD_Z0 = BAR_A["z1"] + L.CLEAR           # 36.25: screw pads sit over the bar
SLOT_LEAD = 1.0                          # lead-in chamfer on the bar's left end and on the slot mouth


def screw_cut(x, y, size):
    """Clearance hole and 90 deg countersink in the face plate (world coords)."""
    from build123d import Cone
    d = SCREW_SIZE[size]
    depth = (d["head"] - d["hole"]) / 2
    hole = zcyl(x, y, L.Z_FACE0 - 1, L.Z_FACE1 + 1, d["hole"] / 2)
    cs = Pos(x, y, L.Z_FACE1 - depth / 2 + 0.005) * Cone(d["hole"] / 2, d["head"] / 2 + 0.005, depth + 0.01)
    return hole.fuse(cs)


def pilots(pid, shape):
    for x, y, size, owner in SCREWS:
        if owner == pid:
            shape = shape.cut(zcyl(x, y, PAD_Z0 - 1.0, L.Z_FACE0 + 1, SCREW_SIZE[size]["pilot"] / 2))
    return shape


def frustum_x(xa, ra, xb, rb):
    """Loft between rectangle ra = (y0, y1, z0, z1) at x = xa and rb at x = xb."""
    from build123d import Solid

    def wire(x, r):
        y0, y1, z0, z1 = r
        return Wire.make_polygon([Vector(x, y0, z0), Vector(x, y1, z0), Vector(x, y1, z1), Vector(x, y0, z1)], close=True)
    return Solid.make_loft([wire(xa, ra), wire(xb, rb)], ruled=True)


def bearing_block(x0, x1, pid):
    b = box(x0, 190.5, RAIL["z0"], x1, 216.0, L.Z_FACE0)
    if pid == "reels_block_l":
        b = b.fuse(box(x0, 190.5, PAD_Z0, 42.5, 196.0, L.Z_FACE0))          # pad over the bar
        b = b.fuse(box(x0, 216.0 - 1, PAD_Z0, x1, 229.5, L.Z_FACE0))
        b = b.fuse(box(x0, 220.5, PAD_Z0, 41.0, 229.5, L.Z_FACE0))           # head-side pad, clear of hub 1
    else:
        b = b.fuse(box(110.5, 190.5, PAD_Z0, 117.5, 196.0, L.Z_FACE0))
        b = b.fuse(box(x0, 216.0 - 1, PAD_Z0, x1, 229.5, L.Z_FACE0))
        b = b.fuse(box(x0, 220.5, PAD_Z0, 117.5, 229.5, L.Z_FACE0))
    a, c, cs = BAR_A, L.CLEAR, L.CLEAR_SHORT     # side walls (Y) are a short sliding fit; top/bottom (Z) keep the general gap
    sy0, sy1, sz0, sz1 = a["y0"] - cs, a["y1"] + cs, a["z0"] - c, a["z1"] + c
    b = b.cut(box(x0 - 1, sy0, sz0, x1 + 1, sy1, sz1))
    if pid == "reels_block_l":                    # lead-in on the slot's +X mouth, where the bar end re-enters
        k = SLOT_LEAD
        b = b.cut(frustum_x(x1 - k, (sy0, sy1, sz0, sz1), x1 + 0.01, (sy0 - k - 0.01, sy1 + k + 0.01, sz0 - k - 0.01, sz1 + k + 0.01)))
    return pilots(pid, b).clean()


def detent_rail():
    r = box(BLK_L[1], RAIL["y0"], RAIL["z0"], BLK_R[0], RAIL["y1"], RAIL["z1"])
    for i in range(5):
        c = xc(i)
        r = r.fuse(box(c - 10.55, TOWER_Y[0], RAIL["z1"] - 0.5, c - RING_W / 2 - L.CLEAR, TOWER_Y[1], TOWER_Z1))
    for i in range(5):
        r = r.cut(zcyl(xc(i) + BALL_DX, AY, RAIL["z0"] + 1.2, TOWER_Z1 + 1, 1.65))
    return r.clean()


# ----------------------------------------------------------------------------- bar
def tab(i, x_off=0.0):
    x1 = xc(i) - RING_W / 2 - FL_T + x_off
    return radial_box(x1 - TAB_T, x1, R_TAB_TIP, 14.5, TAB_W, PSI_TAB)


# pawl / cam geometry (all in the XY plane)
P = (119.5, 203.5)                         # pawl pivot
PIN = L.DOOR_STRIKER
HOOK_X = PIN["x"] + PIN["d"] / 2 + L.CLEAR  # 147.75, hook face
HOOK_TIP_Y = PIN["y"] - 0.5                 # covers 2 mm of the pin, across its centreline
F0 = (131.5, 201.75)                        # follower nub centre at rest
RHO = 1.5                                   # follower nub radius
CAM_Y = BAR_B["y1"]                         # 200, bar top at the low flat
CAM_X1 = 131.25                             # low end of the cam ramp at rest (the high end is solved below)
CAM_PLATEAU = 1.5
CAM_ZTOP = 34.25
THETA_HI = 8.6                              # pawl angle at full bar travel (deg)


def _lhs_coeffs():
    a, c = F0[0] - P[0], F0[1] - P[1]
    return a, c


def _contact_s(theta_deg, m):
    """Bar travel at which the follower, at pawl angle theta, touches the cam ramp of slope m."""
    a, c = _lhs_coeffs()
    t = math.radians(theta_deg)
    fx = P[0] + a * math.cos(t) - c * math.sin(t)
    fy = P[1] + a * math.sin(t) + c * math.cos(t)
    return (fy + m * fx - CAM_Y - m * CAM_X1 - RHO * math.sqrt(1 + m * m)) / m


def _solve_slope():
    lo, hi = 0.05, 2.0
    for _ in range(80):
        m = (lo + hi) / 2
        if _contact_s(THETA_HI, m) > BAR_TRAVEL:
            lo = m
        else:
            hi = m
    return (lo + hi) / 2


CAM_M = _solve_slope()


def _follower(theta_deg):
    a, c = _lhs_coeffs()
    t = math.radians(theta_deg)
    return (P[0] + a * math.cos(t) - c * math.sin(t), P[1] + a * math.sin(t) + c * math.cos(t))


# high end of the ramp: 0.3 mm short of the contact point at full travel, so the nub never reaches the plateau
CAM_X0 = _follower(THETA_HI)[0] - RHO * CAM_M / math.sqrt(1 + CAM_M ** 2) - BAR_TRAVEL - 0.3
CAM_H = CAM_M * (CAM_X1 - CAM_X0)


def pawl_angle(s):
    """Pawl angle (deg) for bar travel s (mm). Closed form of the cam contact; 0 until the cam meets the nub."""
    a, c = _lhs_coeffs()
    m = CAM_M
    A = math.sqrt((1 + m * m) * (a * a + c * c))
    beta = math.atan2(m * a + c, a - m * c)
    k = CAM_Y + m * (CAM_X1 + s) + RHO * math.sqrt(1 + m * m) - P[1] - m * P[0]
    th = math.degrees(math.asin(max(-1.0, min(1.0, k / A))) - beta)
    return max(0.0, th)


def bar_shape():
    a, b = BAR_A, BAR_B
    body = box(BAR_X0 + SLOT_LEAD, a["y0"], a["z0"], 117.65, a["y1"], a["z1"])
    k = SLOT_LEAD                                  # lead-in chamfer on the left end, for re-entering its slot
    body = body.fuse(frustum_x(BAR_X0, (a["y0"] + k, a["y1"] - k, a["z0"] + k, a["z1"] - k),
                               BAR_X0 + k + 0.01, (a["y0"], a["y1"], a["z0"], a["z1"])))
    body = body.fuse(box(115.65, b["y0"], b["z0"], BAR_X1, b["y1"], b["z1"]))
    # spring lug (spring seats on the right bearing block's +X face)
    body = body.fuse(box(122.0, 192.5, 26.5, 124.0, b["y1"], b["z1"]))
    # cam on top of the bar: plateau, then a ramp falling toward +X
    cam = prism_z([(CAM_X0 - CAM_PLATEAU, CAM_Y - 0.5), (CAM_X0 - CAM_PLATEAU, CAM_Y + CAM_H),
                   (CAM_X0, CAM_Y + CAM_H), (CAM_X1, CAM_Y), (CAM_X1, CAM_Y - 0.5)], b["z0"], CAM_ZTOP)
    body = body.fuse(cam)
    for i in range(5):
        body = body.fuse(tab(i))
    return body.clean()


# ----------------------------------------------------------------------------- pawl
PAWL_Z = (27.0, 34.25)          # low arm and boss
UP_Z = (PIN["z1"] + L.CLEAR, L.Z_FACE0 - L.CLEAR)   # upper arm over the striker pin: 37.25 .. 39.75
FINGER_Z0 = PIN["z0"] + L.CLEAR                     # 31.25, just above the striker's tab
ARM_Y = (202.75, 205.0)
RISER_X = (139.0, 141.0)
FINGER_X1 = HOOK_X + 2.0
PAWL_PIN_Z = (26.5, 39.5)
HANGER_Z0 = PAWL_Z[1] + L.CLEAR                     # 34.5


def pawl_shape():
    z0, z1 = PAWL_Z
    boss = zcyl(P[0], P[1], z0, z1, 3.0)
    arm = box(P[0], ARM_Y[0], z0, RISER_X[1], ARM_Y[1], z1)
    nub = zcyl(F0[0], F0[1], z0, z1, RHO)
    riser = box(RISER_X[0], ARM_Y[0], z0, RISER_X[1], ARM_Y[1], UP_Z[1])
    upper = box(RISER_X[0], ARM_Y[0], UP_Z[0], FINGER_X1, ARM_Y[1], UP_Z[1])
    # hook finger: -X face on the pin, ramp on the +X/-Y side so the door re-latches when pushed shut
    finger = prism_z([(HOOK_X, HOOK_TIP_Y), (HOOK_X + 0.8, HOOK_TIP_Y), (FINGER_X1, ARM_Y[1]), (HOOK_X, ARM_Y[1])],
                     FINGER_Z0, UP_Z[1])
    z0f = FIN["z0"]
    fin = prism_x([(ARM_Y[0], z0 + 0.01), (ARM_Y[1], z0f), (ARM_Y[1], z0 + 0.01)], FIN["x0"], FIN["x1"])
    s = fuse_all([boss, arm, nub, riser, upper, finger, fin])
    return s.cut(zcyl(P[0], P[1], z0 - 1, z1 + 1, 1.7)).clean()


# Service override (design rule 3): a Ø1.5 pin pushed up through the tray floor at OVR rides a 45 deg fin under
# the pawl arm and swings the pawl to release, whatever the reels show.
OVR = (125.0, 203.5)
OVR_PIN_D = 1.5
OVR_HOLE_D = 2.0
FIN = dict(x0=124.0, x1=126.0, z0=24.75)          # fin under the low arm; its -Y face is a 45 deg ramp
GUIDE_Z = (15.0, 24.25)


def hanger_shape():
    top = box(116.0, 200.25, HANGER_Z0, 127.5, 214.25, L.Z_FACE0)
    stop = box(123.0, 200.25, PAWL_Z[0], 124.5, ARM_Y[0], HANGER_Z0)          # pawl rest stop
    post = box(124.0, 208.5, PAWL_Z[0], 127.5, 211.5, HANGER_Z0)              # return-spring seat
    column = box(124.5, 208.5, GUIDE_Z[0], 127.5, 211.5, PAWL_Z[0] + 0.01)   # carries the override pin guide
    guide = box(123.5, 201.5, GUIDE_Z[0], 127.5, 211.5, GUIDE_Z[1])
    h = fuse_all([top, stop, post, column, guide])
    h = h.cut(zcyl(OVR[0], OVR[1], GUIDE_Z[0] - 1, GUIDE_Z[1] + 1, OVR_HOLE_D / 2))
    return pilots("reels_hanger", h).clean()


def bar_stop_shape():
    return pilots("reels_bar_stop", box(STOP_X, 196.25, 30.0, STOP_X + 5.0, 200.75, L.Z_FACE0)).clean()


OVR_TOP = 26.6                                   # pin tip height when pushed home (arm underside at 27.0)


def override_pin(top_z):
    return zcyl(OVR[0], OVR[1], 0.5, top_z, OVR_PIN_D / 2)


# ----------------------------------------------------------------------------- module
def build() -> Module:
    parts, labels = [], []
    ax0, ax1 = BLK_L[0], BLK_R[1]
    parts.append(Part("reels_axle", xcyl(ax0, ax1, 3.0), color=C["steel"], name="Reel axle Ø6",
                      material="steel", role="hardware", metal=True, touches=("reels_block_l", "reels_block_r")))
    parts.append(Part("reels_block_l", bearing_block(*BLK_L, "reels_block_l"), color=C["petg"], name="Bearing block (spine side)",
                      material="PETG", tol=0.15, ang=0.5))
    parts.append(Part("reels_block_r", bearing_block(*BLK_R, "reels_block_r"), color=C["petg"], name="Bearing block (fore-edge side)",
                      material="PETG", tol=0.15, ang=0.5))
    parts.append(Part("reels_rail", detent_rail(), color=C["petg"], name="Detent rail", material="PETG",
                      touches=("reels_block_l", "reels_block_r"), tol=0.15, ang=0.5))
    rb = ball_centre_r()
    for i in range(5):
        c = xc(i)
        node = f"reel{i}"
        parts.append(Part(f"reels_hub{i}", hub(i), node=node, color=C["plaplus"], name=f"Reel hub {i + 1}",
                          material="PLA+"))
        parts.append(Part(f"reels_ring{i}", letter_ring(i), node=node, color=C["bronze"], metal=True,
                          name=f"Letter ring {i + 1}", material="silk PLA, bronze", touches=(f"reels_hub{i}",)))
        bx, bz = c + BALL_DX, AZ - rb
        parts.append(Part(f"reels_ball{i}", Pos(bx, AY, bz) * _sphere(BALL_D / 2), color=C["steel"], metal=True,
                          role="hardware", material="steel ball Ø3", name=f"Detent ball {i + 1}"))
        parts.append(Part(f"reels_detent_spring{i}", kit.spring((bx, AY, RAIL["z0"] + 1.2), (bx, AY, bz - BALL_D / 2),
                                                                 2.8, wire=0.35, coils=6),
                          color=C["steel"], metal=True, role="spring", check=False, tol=0.2, ang=0.8,
                          material="steel spring", name=f"Detent spring {i + 1}"))
        for j in range(10):
            y, z = rest_dir(face_psi(j))
            uy, uz = rest_dir(face_psi(j) + 90.0)
            labels.append(Label(f"reels_letter{i}_{j}", L.RING[j], (c, AY + APOTHEM * y, AZ + APOTHEM * z),
                                (0.0, y, z), (0.0, uy, uz), 5.0, node=node, color=C["brown"], font="caps"))
    parts.append(Part("reels_bar", bar_shape(), node="reel_bar", color=C["petg"], name="Locking bar",
                      material="PETG"))
    sp0, sp1 = (BLK_R[1], 194.5, 28.5), (122.0, 194.5, 28.5)
    parts.append(Part("reels_bar_spring", kit.spring(sp0, sp1, 3.5, wire=0.45, coils=7), node="reels_bar_spring",
                      color=C["steel"], metal=True, role="spring", check=False, tol=0.2, ang=0.8,
                      material="steel spring, ~3 N", name="Bar spring"))
    parts.append(Part("reels_pawl", pawl_shape(), node="door_pawl", color=C["petg"], name="Door pawl (bell crank)",
                      material="PETG"))
    parts.append(Part("reels_pawl_pin", zcyl(P[0], P[1], *PAWL_PIN_Z, 1.5), color=C["steel"], metal=True,
                      role="hardware", material="steel pin Ø3", name="Pawl pivot pin", touches=("reels_hanger",)))
    parts.append(Part("reels_hanger", hanger_shape(), color=C["petg"], name="Pawl hanger", material="PETG"))
    ps0, ps1 = (125.75, 208.5, 30.5), (125.75, ARM_Y[1], 30.5)
    parts.append(Part("reels_pawl_spring", kit.spring(ps0, ps1, 2.5, wire=0.35, coils=5), node="reels_pawl_spring",
                      color=C["steel"], metal=True, role="spring", check=False, tol=0.2, ang=0.8,
                      material="steel spring", name="Pawl return spring"))
    parts.append(Part("reels_bar_stop", bar_stop_shape(), color=C["petg"], name="Bar stop", material="PETG"))

    labels.append(Label("reels_title", "· ASTRONOMER'S REELS ·",
                        ((L.REEL_WINDOW["x0"] + L.REEL_WINDOW["x1"]) / 2, L.REEL_WINDOW["y0"] - 2.75, L.Z_FACE1),
                        (0.0, 0.0, 1.0), (0.0, 1.0, 0.0), 2.4, color=C["brown"], font="caps"))

    th_hi = pawl_angle(BAR_TRAVEL)
    rise_ps = (125.75 - P[0]) * math.sin(math.radians(th_hi))
    nodes = [
        Node("door_pawl", None, "revolute", (P[0], P[1], 0.0), (0, 0, 1), "door_pawl"),
        Node("reels_bar_spring", None, "stretch", sp0, (1, 0, 0), "reel_bar", 1.0 / (sp1[0] - sp0[0]), 0.0, BAR_TRAVEL),
        Node("reels_pawl_spring", None, "stretch", ps0, (0, -1, 0), "door_pawl",
             -(rise_ps / (ps0[1] - ps1[1])) / th_hi, 0.0, th_hi),
    ]
    T = [target_deg(i) for i in range(5)]
    poses = {}
    for s in (1.0, 2.0, 3.0):
        poses[f"reels_bar_{s:g}mm"] = {**{f"reel{i}": T[i] for i in range(5)}, "reel_bar": s,
                                       "door_pawl": round(pawl_angle(s), 4)}
    poses["reels_solved_bar0"] = {f"reel{i}": T[i] for i in range(5)}
    poses["reels_scrambled"] = {f"reel{i}": 36.0 * k for i, k in enumerate((3, 8, 5, 9, 6))}
    notes = NOTES
    face_cuts = [screw_cut(x, y, size) for x, y, size, _ in SCREWS]
    tray_cuts = [zcyl(OVR[0], OVR[1], L.Z_SKIN - 0.5, L.Z_FLOOR + 0.5, OVR_HOLE_D / 2)]
    return Module("reels", parts=parts, nodes=nodes, labels=labels, poses=poses, notes=notes,
                  face_cuts=face_cuts, tray_cuts=tray_cuts,
                  vars={"door_pawl": {"hi": round(th_hi, 4)}})


def _sphere(r):
    from build123d import Sphere
    return Sphere(r)


NOTES = [
    "FLAW: the spec puts a 14 mm letter ring on a hub at 15 mm pitch, which leaves 1 mm between rings, so neither "
    "the bar tabs nor the detent balls can reach the hub (a ring is a closed annulus, and a bar threaded inside "
    "the rings would have to pass through every hub). FIX: each hub carries a Ø20 flange (4.35 mm, keyway and ten "
    "detent notches) and a 2.25 mm tab slot beside its ring, so the letter ring is 8.4 mm wide (faces 7.8 x 8.4 mm) "
    "and a dark flange shows between rings in the window.",
    "FLAW: a bell crank driven straight by the bar end needs an input arm about 18 mm below the pivot to turn 4 mm "
    "of bar travel into a 4 mm hook release without swinging the hook into the door cavity's head wall (Y 210), and "
    "the partition window gives only ~7 mm. FIX: the bar end carries a cam (slope 0.52, 2.4 mm rise) that lifts a follower nub "
    "12 mm out along the pawl arm, so the pivot can sit 28 mm from the hook and the hook swings only ~8.6 deg.",
    "DEVIATION: with layout's REEL_Z 29.4 and a 24 mm decagon the ring tops sit at Z 41.4, 1.1 mm below the face "
    "(not 0.5 mm); a corner passing the top reaches Z 42.02.",
    "DEVIATION: layout's comment says TARGET REGIA is faces 7, 1, 2, 4, 0, but 'I' is RING[3]; the model follows "
    "RING.index (faces 7, 1, 2, 3, 0), as layout.POSES does.",
    "DEVIATION: the hub stack takes the bar spring's ~3 N axially: each hub's ring-seat end bears on the next hub's "
    "core (R 3.2-6) and the last on the right bearing block, giving about 4 N.mm of drag against a detent of "
    "about 14 N.mm.",
    "DEVIATION: the letter ring is a light press fit on the hub's ten-tooth spline (modelled size-for-size); it is "
    "re-coded by pulling it off and turning it, because nothing else can hold it axially without blocking the tab.",
    "DEVIATION: the spring opens the lock, so after solving the reels are held by the tabs in the keyways. Reset: "
    "with the door open press the pawl's hook toward the tail (the cam drives the bar back), roll any reel, "
    "let go, then close the door, which re-latches over the hook's ramp.",
    "DEVIATION: the bar's left end leaves its guide slot in the left bearing block after 2.75 mm of travel (the slot "
    "cannot be longer: the envelope ends at X 34 and tab 1 starts at X 37.45); past that the tabs in the keyways "
    "guide that end. To re-enter on reset, the bar end has a 1 mm x 45 deg lead-in chamfer all round and the "
    "slot's +X mouth a matching 1 mm chamfer, so an end up to 2.25 mm off line is still caught.",
    "DEVIATION: the detent balls ride 0.82 mm outward between clicks; the model shows them seated, so poses with a "
    "reel between letters show the ball inside the flange (selftest poses the ball for those angles).",
    "REQUEST: compartments: the door striker's tab must stay below Z 31.0 and must not reach -X of X 143.5 near "
    "the pin, because the pawl's hook finger hangs to Z 31.25 just +X of the pin and its arm passes over the pin "
    "at Z 37.25 (met by compartments.py as built: tab X 143.5..154.5, Y 200..208, Z 26..31).",
    "REQUEST: compartments: keep the door cavity clear of X 137..142.5, Y 196..201, Z 30..40 (bar stop) and of the "
    "pawl's swept area, Y 201..209.5 near the head end wall (met as built; the selftest swings the real door "
    "0..100 deg past the released pawl).",
    "DEVIATION (fastening): every hanging part is held by screws down through the face plate, countersunk flush "
    "with the instrument face, into a pilot hole in the part (M3: Ø3.4 through, 90 deg countersink Ø6.4, Ø2.5 "
    "pilot; M2: Ø2.4, Ø4.0, Ø1.6 pilot); returned as face_cuts. Left bearing block M3 at (39.5, 193.0) and "
    "(37.5, 227.0); right bearing block M3 at (115.0, 193.0) and (115.0, 227.0); pawl hanger M3 at (123.5, 203.0) "
    "and (125.0, 211.5); bar stop M2 at (139.75, 198.5). The 3 mm bearing blocks were too thin for a pilot, so "
    "each carries two pads under the face plate (Z 36.25..40, over the bar and beyond the window's head edge); "
    "the bar stop grew to X 137.25..142.25.",
    "DEVIATION (service override, design rule 3): with the back skin off, push a Ø1.5 x 30 mm steel pin up "
    "through the Ø2 hole in the tray floor at (125.0, 203.5) (returned as a tray_cut); a guide in the pawl hanger "
    "(Z 15..24.25) leads it to a 45 deg fin under the pawl arm, and pushing until the tip meets the arm (tip at "
    "Z 26.6, 26.6 mm above the floor's outside) swings the pawl past its release angle whatever the reels show, "
    "and the door springs open. The pin never touches the reels or the bar.",
    "REQUEST: shell: continue the Ø2 override hole at (125.0, 203.5) through the back panel / clip-on skin under "
    "the back-cover label.",
    "Print note: the pawl prints flat but its hook finger hangs from the upper arm and needs a support under it.",
]


# ----------------------------------------------------------------------------- selftest
def _vol(a, b):
    if not kit._bb_overlap(a.bounding_box(), b.bounding_box()):
        return 0.0
    try:
        c = a.intersect(b)
    except Exception:
        return -1.0
    if c is None:
        return 0.0
    return sum(x.volume for x in c) if isinstance(c, (list, tuple)) else c.volume


def selftest():
    import time
    t0 = time.time()
    m = build()
    nodes, vars_ = kit.all_nodes([m]), kit.all_vars([m])
    parts = {p.id: p for p in m.parts}
    res = []
    T = [target_deg(i) for i in range(5)]
    on_target = {f"reel{i}": T[i] for i in range(5)}

    def posed(pid, state):
        return kit.posed(parts[pid], nodes, state)

    def hits(state, ids=None):
        ps = [p for p in m.parts if ids is None or p.id in ids]
        return kit.interference(ps, nodes, state)

    # 1. bar travel with every reel on target
    for s in (0.0, 1.0, 2.0, 4.0):
        st = {**on_target, "reel_bar": s, "door_pawl": pawl_angle(s)}
        h = hits(st)
        res.append((f"solved: bar {s:g} mm, pawl {pawl_angle(s):.2f} deg, no interference", not h, str(h) if h else "clear"))

    # 2. one letter off, bar moved 2 mm -> that hub blocks it
    for i in range(5):
        for d in (-36.0, 36.0):
            st = {**on_target, f"reel{i}": T[i] + d, "reel_bar": 2.0, "door_pawl": pawl_angle(2.0)}
            v = _vol(posed("reels_bar", st), posed(f"reels_hub{i}", st))
            others = [k for k in range(5) if k != i and _vol(posed("reels_bar", st), posed(f"reels_hub{k}", st)) > 0.5]
            ok = v > 0.5 and not others
            res.append((f"reel {i + 1} at {L.RING[(target_face(i) + int(d / 36)) % 10]} (target {L.TARGET[i]}): "
                        f"bar 2 mm hits hub {i + 1}", ok, f"overlap {v:.2f} mm3; other hubs hit: {others}"))

    # 3. each reel turns a full circle with the bar at 0 (tabs resting on the hubs)
    movers = {"reels_bar", "reels_block_l", "reels_block_r", "reels_rail", "reels_axle"}
    for i in range(5):
        bad = []
        for k in range(20):
            a = 18.0 * k
            st = {f"reel{i}": a}
            ids = movers | {f"reels_hub{j}" for j in range(5)} | {f"reels_ring{j}" for j in range(5)}
            h = [x for x in hits(st, ids) if f"reel" in x["a"] + x["b"] and (f"hub{i}" in x["a"] + x["b"] or f"ring{i}" in x["a"] + x["b"])]
            if h:
                bad.append((a, h))
        res.append((f"reel {i + 1}: full turn at 18 deg steps with bar at 0, no snag", not bad, str(bad[:3]) if bad else "clear"))

    # 4. detent: ball seated at every letter, rides out between letters within its bore
    lifts = []
    ball = parts["reels_ball0"].shape
    for k in range(4):
        a = 9.0 * k
        st = {"reel0": a}
        hb = posed("reels_hub0", st)
        lo, hi = 0.0, 2.0
        if _vol(hb, ball) <= 0.01:
            lifts.append((a, 0.0)); continue
        for _ in range(25):
            mid = (lo + hi) / 2
            if _vol(hb, Pos(0, 0, -mid) * ball) > 0.01:
                lo = mid
            else:
                hi = mid
        lifts.append((a, round(hi, 2)))
    seated_ok = lifts[0][1] == 0.0
    max_lift = max(l for _, l in lifts)
    ball_bottom = AZ - ball_centre_r() - BALL_D / 2 - max_lift
    res.append(("detent: ball seated at a letter, rides out between letters, stays in its bore",
                seated_ok and 0.5 < max_lift < 1.5 and AZ - ball_centre_r() - max_lift > TOWER_Z1 - 2.0,
                f"ball push-back by reel angle (deg, mm): {lifts}; ball centre stays {TOWER_Z1 - (AZ - ball_centre_r() - max_lift):.2f} mm "
                f"inside the bore top; spring room below ball {ball_bottom - RAIL['z0'] - 1.2:.2f} mm"))

    # 5. pawl and striker pin
    pin = Part("striker", zcyl(PIN["x"], PIN["y"], PIN["z0"], PIN["z1"], PIN["d"] / 2), node="door")
    hi = vars_["door_pawl"]["hi"]
    pw0 = posed("reels_pawl", {})
    pwh = posed("reels_pawl", {"door_pawl": hi})
    v0 = _vol(pw0, Pos(3, 0, 0) * pin.shape)
    res.append(("pawl latched: striker moved 3 mm +X hits the hook", v0 > 0.5, f"overlap {v0:.2f} mm3"))
    free = [(dx, round(_vol(pwh, Pos(dx, 0, 0) * pin.shape), 3)) for dx in (1, 2, 3, 5, 8, 12)]
    res.append(("pawl at hi: striker free to move +X (1..12 mm)", all(v < 0.01 for _, v in free), str(free)))
    arc = []
    for ang in (2, 5, 10, 20, 40, 100):
        sp = kit.posed(pin, nodes, {"door": ang})
        arc.append((ang, round(_vol(pwh, sp), 3)))
    res.append(("pawl at hi: striker free along the door's swing (2..100 deg)", all(v < 0.01 for _, v in arc), str(arc)))
    th = pawl_angle(BAR_TRAVEL)
    tip = np.array([HOOK_X - P[0], HOOK_TIP_Y - P[1]])
    t = math.radians(th)
    tip_h = np.array([tip[0] * math.cos(t) - tip[1] * math.sin(t), tip[0] * math.sin(t) + tip[1] * math.cos(t)])
    dy = tip_h[1] - tip[1]
    res.append(("bar 4 mm gives >= 4 mm hook travel toward +Y", dy >= 4.0,
                f"pawl {th:.3f} deg; hook tip moves {dy:.2f} mm +Y, {tip_h[0] - tip[0]:+.2f} mm X; clears the pin by "
                f"{HOOK_TIP_Y + dy - (PIN['y'] + PIN['d'] / 2):.2f} mm"))
    bbh = pwh.bounding_box()
    res.append(("pawl at hi stays clear of the door cavity head wall (Y 210)", bbh.max.Y <= 209.75,
                f"pawl max Y at hi {bbh.max.Y:.2f}"))
    st = kit.resolve_pose(L.POSES["p4_open"], vars_)
    h = hits(st)
    pv = _vol(posed("reels_pawl", st), kit.posed(pin, nodes, st))
    res.append(("pose p4_open: no interference (with striker stand-in)", not h and pv < 0.01, f"{h} striker {pv:.3f}"))
    st = {"door_pawl": 0.0}
    pv = _vol(pw0, pin.shape)
    res.append(("rest: striker clear of the hook (0.25 mm), hook covers 2 mm of it", pv < 0.01 and
                abs((PIN["y"] + PIN["d"] / 2) - HOOK_TIP_Y - 2.0) < 1e-9, f"overlap {pv:.3f}"))
    # re-latch: door pushed shut, striker comes back from +X; the ramp lifts the hook, then it drops back
    need = []
    for dx in (6.0, 4.0, 3.0, 2.0, 1.5, 1.0, 0.5, 0.0):
        sp = Pos(dx, 0, 0) * pin.shape
        a = 0.0
        while a <= hi + 1e-9 and _vol(posed("reels_pawl", {"door_pawl": a}), sp) > 0.01:
            a += 0.25
        need.append((dx, a if a <= hi + 1e-9 else None))
    ok = all(a is not None for _, a in need) and need[-1][1] == 0.0
    res.append(("re-latch: striker pushed shut lifts the hook on its ramp within the pawl's travel",
                ok, f"(striker +X mm, pawl angle needed deg): {need}"))

    # 6. letter rings at rest
    tops = [posed(f"reels_ring{i}", {}).bounding_box().max.Z for i in range(5)]
    f0 = []
    for i in range(5):
        r = posed(f"reels_ring{i}", {})
        top = max(r.faces(), key=lambda f: f.center().Z)
        n = top.normal_at(top.center())
        f0.append(round(n.Z, 4))
    sw = max(posed(f"reels_ring{i}", {f"reel{i}": 18.0}).bounding_box().max.Z for i in range(5))
    res.append(("face 0 of every ring faces +Z at rest; ring tops below Z 42.5",
                all(abs(z - 1) < 1e-6 for z in f0) and max(tops) < L.Z_FACE1 and sw < L.Z_FACE1,
                f"top-face normal Z {f0}; top Z {max(tops):.3f}; corner passing top Z {sw:.3f}"))
    # every label: with reel{i} = 36 j, letter j sits at the top-face centre, facing +Z, its top toward the head (+Y)
    from build123d import Vertex
    worst = 0.0
    for lab in [l for l in m.labels if l.node.startswith("reel")]:
        i, j = int(lab.node[4:]), L.RING.index(lab.text)
        st = {lab.node: 36.0 * j}
        probe = Part("probe", Vertex(*lab.pos), node=lab.node)
        q = kit.posed(probe, nodes, st).center()
        nq = kit.posed(Part("n", Vertex(*np.add(lab.pos, lab.normal)), node=lab.node), nodes, st).center() - q
        uq = kit.posed(Part("u", Vertex(*np.add(lab.pos, lab.up)), node=lab.node), nodes, st).center() - q
        err = max(abs(q.X - xc(i)), abs(q.Y - AY), abs(q.Z - (AZ + APOTHEM)), abs(nq.Z - 1), abs(uq.Y - 1))
        worst = max(worst, err)
    res.append(("all 50 letter labels: letter j on top, upright to a player at the tail, when reel = 36 j",
                worst < 1e-6, f"worst position/direction error {worst:.2e}"))
    # 7. bar end re-enters its guide slot (lead-in chamfers)
    blk = parts["reels_block_l"].shape
    back = []
    for k in range(17):
        sv = 4.0 - 0.25 * k
        v = _vol(posed("reels_bar", {"reel_bar": sv}), blk)
        back.append((sv, round(v, 3)))
    res.append(("bar returns from 4 mm to 0 into the left guide slot with no interference", all(v < 0.01 for _, v in back),
                f"max overlap {max(v for _, v in back):.3f} mm3 over 17 steps"))
    s_mouth = BLK_L[1] - BAR_X0                     # bar end face in the slot mouth plane
    e = 1.5
    tipped = Pos(0, e, -e) * posed("reels_bar", {"reel_bar": s_mouth - 0.1})
    v_ch = _vol(tipped, blk)
    a = BAR_A
    square = Pos(s_mouth - 0.1, e, -e) * box(BAR_X0, a["y0"], a["z0"], BAR_X0 + 6, a["y1"], a["z1"])
    c_, cs_ = L.CLEAR, L.CLEAR_SHORT
    plain = box(BLK_L[0], 190.5, RAIL["z0"], BLK_L[1], 216.0, L.Z_FACE0).cut(
        box(BLK_L[0] - 1, a["y0"] - cs_, a["z0"] - c_, BLK_L[1] + 1, a["y1"] + cs_, a["z1"] + c_))
    v_sq = _vol(square, plain)
    res.append(("bar end 1.5 mm off line in Y and Z is caught by the chamfers (a square end in a square slot would hit the block)",
                v_ch < 0.01 and v_sq > 0.5, f"chamfered end 0.1 mm into the mouth: {v_ch:.3f} mm3; square end: {v_sq:.2f} mm3"))

    # 8-10. neighbours: real shell (with every module's cuts) and compartments
    try:
        import importlib
        comp = importlib.import_module("compartments").build()
        shell_mod = importlib.import_module("shell")
    except Exception as ex:                          # pragma: no cover
        res.append(("neighbour modules available", False, str(ex)[:120]))
        comp = shell_mod = None
    if comp is not None:
        mods = [m, comp]
        sh = shell_mod.build(face_cuts=m.face_cuts + comp.face_cuts, tray_cuts=m.tray_cuts + comp.tray_cuts)
        sh_plain = shell_mod.build(face_cuts=comp.face_cuts, tray_cuts=comp.tray_cuts)
        mods = [m, comp, sh]
        nds, vs = kit.all_nodes(mods), kit.all_vars(mods)
        allp = [p for mm in mods for p in mm.parts]
        mine = {p.id for p in m.parts}
        bad = {}
        for name, pose in {**L.POSES, **m.poses}.items():
            st = kit.resolve_pose(pose, vs)
            h = [x for x in kit.interference(allp, nds, st) if x["a"] in mine or x["b"] in mine]
            if h:
                bad[name] = h
        res.append(("with the real shell (all cuts applied) and compartments: no interference with a reels part in any "
                    "standard or reels pose", not bad, str(bad)[:400] if bad else "clear"))
        # screws: every countersink in solid plate with >= 1 mm of plate round it; clear of the shell's own screw
        face0 = [p for p in sh_plain.parts if p.id == "shell_face"][0].shape
        sbad = []
        for x, y, size, owner in SCREWS:
            d = SCREW_SIZE[size]
            depth = (d["head"] - d["hole"]) / 2
            disc = zcyl(x, y, L.Z_FACE1 - depth - 0.3, L.Z_FACE1, d["head"] / 2 + 1.0)
            missing = disc.volume - _vol(disc, face0)
            dshell = math.hypot(x - 125.8, y - 186.0) - d["head"] / 2 - 3.2
            pil = parts[owner].shape
            pv = _vol(zcyl(x, y, PAD_Z0, L.Z_FACE0, d["pilot"] / 2 - 0.05), pil)
            wall = _vol(zcyl(x, y, PAD_Z0, L.Z_FACE0 - 0.1, d["pilot"] / 2 + 1.2), pil)
            ring_full = math.pi * ((d["pilot"] / 2 + 1.2) ** 2 - (d["pilot"] / 2) ** 2) * (L.Z_FACE0 - 0.1 - PAD_Z0)
            if missing > 0.05 or dshell < 1.0 or pv > 0.01 or wall < ring_full - 0.2:
                sbad.append((x, y, size, round(missing, 2), round(dshell, 2), round(pv, 3), round(ring_full - wall, 2)))
        res.append(("screws: heads in solid plate (>= 1 mm round each countersink, not in the window or scoop), clear "
                    "of the shell screw at (125.8, 186); pilot holes in the parts with >= 1.2 mm wall", not sbad,
                    f"{len(SCREWS)} screws; failures (x, y, size, plate missing mm3, gap to shell head, pilot blocked, wall short): {sbad}"))
        fc = [p for p in sh.parts if p.id == "shell_face"][0].shape
        cut_ok = all(_vol(zcyl(x, y, L.Z_FACE0 + 0.1, L.Z_FACE1 - 0.1, SCREW_SIZE[z]["hole"] / 2 - 0.05), fc) < 0.01
                     for x, y, z, _ in SCREWS)
        res.append(("face_cuts applied by the shell open each clearance hole", cut_ok, ""))
        # the real door and striker against the pawl
        cp = {p.id: p for p in comp.parts}
        door = [cp["comp_door"], cp["comp_door_striker"]]
        sweep = []
        fixed_mine = [p for p in m.parts if p.node == "fixed" and p.check]
        for ang in (1, 2, 4, 8, 15, 30, 60, 100):
            st = {"door": ang, "door_pawl": hi, "reel_bar": 0.0}
            pw = posed("reels_pawl", st)
            v = max(_vol(kit.posed(dp, nds, st), x) for dp in door for x in [pw, *[q.shape for q in fixed_mine]])
            sweep.append((ang, round(v, 3)))
        res.append(("real door: swings 0..100 deg past the released pawl", all(v < 0.01 for _, v in sweep), str(sweep)))
        v = _vol(kit.posed(cp["comp_door_striker"], nds, {"door": 2}), pw0)
        res.append(("real door: latched pawl stops the striker at 2 deg", v > 0.5, f"overlap {v:.2f} mm3"))
        # service override
        tray = [p for p in sh.parts if p.id == "shell_tray"][0].shape
        path_bad = []
        stack = [tray, *[q.shape for q in fixed_mine], posed("reels_bar", {})]
        for zt in (5.0, 10.0, 16.0, 22.0, OVR_TOP):
            pinv = override_pin(zt)
            v = max(_vol(pinv, x) for x in stack)
            if v > 0.01:
                path_bad.append((zt, round(v, 3)))
        need = []
        for zt in (25.0, 25.5, 26.0, OVR_TOP):
            pinv = override_pin(zt)
            a = 0.0
            while a < 20 and _vol(posed("reels_pawl", {"door_pawl": a}), pinv) > 0.01:
                a += 0.1
            need.append((zt, round(a, 1)))
        th_ovr = need[-1][1]
        st = {**{f"reel{i}": 36.0 * k for i, k in enumerate((3, 8, 5, 9, 6))}, "door_pawl": th_ovr}
        h = hits(st)
        freed = all(_vol(posed("reels_pawl", st), Pos(dx, 0, 0) * pin.shape) < 0.01 for dx in (1, 3, 6))
        res.append(("service override: pin up through the tray floor and guide, clear of tray, frame and bar",
                    not path_bad, f"blocked at (tip Z, mm3): {path_bad}"))
        res.append(("service override: pushed home it swings the pawl past release with the reels scrambled",
                    th_ovr >= hi and not h and freed,
                    f"(pin tip Z, pawl angle forced deg): {need}; release angle {hi:.2f}; reels scrambled, bar 0: "
                    f"{h if h else 'no interference'}; striker free +X: {freed}"))
    res.append(("selftest time", True, f"{time.time() - t0:.0f} s"))
    return res


if __name__ == "__main__":
    for n, ok, d in selftest():
        print("PASS" if ok else "FAIL", n, "-", d)
