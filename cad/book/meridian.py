"""P6 The Meridian: slider carriage with a press-in knob, latch plate with a hole at every click,
and the U-shaped rock shaft whose left-arm tooth is the spine drawer's catch (decision D34).

World coordinates, rest pose (slider at 0 deg, knob up, rock shaft at 0).

How the parts work together
  * The carriage (frame + floor plate) slides along Y on the latch plate. The plate's right wall,
    hung from the face-plate underside, guides it (a tongue on the carriage runs in a groove in the
    wall); the keel's top runs under the face plate on the left.
  * The knob (node `plunger`) carries a steel Ø2 pin. At every click the pin drops into a blind
    hole and stops on its floor after 3 mm. At +12 deg the hole goes through: after 2.8 mm the pin
    meets a steel transfer pin (the "follower") standing on the rock shaft's right arm, and the last
    4.2 mm push the arm down.
  * The rock shaft turns in two split saddles. Its left arm's upstand carries the tooth that holds
    the spine drawer's Ø3 striker pin; the tooth face is a neutral face (its normal passes through
    the rock axis), the back is a 40 deg ramp so a closing drawer re-latches.
"""
from __future__ import annotations

import math

from build123d import Plane, Polygon, Pos, Sphere, extrude

import kit
import layout as L
from kit import Label, Module, Node, Part, box, cyl

C = L.C
CL, CLR = L.CLEAR, L.CLEAR_ROT
CLS, CLL = L.CLEAR_SHORT, L.CLEAR_LONG   # side-to-side sliding fits: knob (short), carriage (long)

# ----------------------------------------------------------------------------- key numbers
C0 = L.SL_Y0DEG                       # carriage centre at rest (0 deg)
DEGS = list(range(-20, 31, 2))        # the 26 clicks
PIN_X = L.SL_X                        # 112
PIN_D = L.PLUNGER["d"]                # 2
HOLE_D = PIN_D + 2 * CL               # 2.5
PLATE = L.LATCH_PLATE
PL_X0 = 102.75                        # plate widened toward the keel to carry the detent notch row
PIN_TIP = PLATE["z1"] + 0.3           # 30.3 pin tip at rest
BLIND = L.PLUNGER["blind"]
THROUGH = L.PLUNGER["through"]
HOLE_FLOOR = PIN_TIP - BLIND - 0.05   # 27.25
FREE = 2.8                            # free pin travel at +12 before it meets the follower
PUSH = THROUGH - FREE                 # 4.2 mm of push on the rock shaft
FOL_TOP = PIN_TIP - FREE              # 27.5

# carriage (local Y about its centre)
CAR_HALF = 7.75                       # body half length (envelope Y 76..182 at the travel ends)
SHOE_HALF = 6.75                      # part that runs in the slot (slot Y 77..181)
WALL_X0 = 119.25
CAR_X1 = WALL_X0 - CLL                # 119.10, body right face (guiding face on the wall)
SHOE_X0 = L.SL_SLOT["x0"] + CLL       # 103.15 (guiding face in the slot)
FLOOR_Z0, FLOOR_Z1 = PLATE["z1"] + CL, 31.5
FRAME_TOP = L.Z_FACE0 - CL            # 39.75
KEEL = L.KEEL
KEEL_Z0 = 17.05                       # 1.2 mm wall under the Ø3.5 bolt hole
KEEL_RAMP_HALF = 7.0                  # keel solid length 14 mm (Y 113..127 at 0 deg) where the bolt runs
KEEL_X1B = 103.25                     # cheek under the latch plate: ramps 3.75 mm deep in X
KEEL_CHEEK_Z1 = 25.5                  # cheek top, 0.5 below the latch plate
KEEL_RAMP_Z1 = 30.0                   # ramps cut from the keel bottom up to here
POCKET = (106.8, 117.8)
KNOB_X = (POCKET[0] + CLS, POCKET[1] - CLS)     # 106.90 .. 117.70
KNOB_HALF = 5.0
KNOB_H = 4.0
KNOB_SPRING_X = 115.2
TONGUE = dict(x0=CAR_X1, x1=119.85, z0=34.75, z1=36.25)
GROOVE = dict(x1=120.1, z0=34.5, z1=36.5)

# detent: Ø3 ball in a 90 deg V notch 1.2 deep
BALL_D = 3.0
BALL_X = 104.0
V_DEPTH = 1.2
BALL_ZC = PLATE["z1"] - V_DEPTH + (BALL_D / 2) * math.sqrt(2)   # seated centre, 30.92
BORE_TOP = 38.5

# rock shaft
RK = L.ROCK
AY, AZ = RK["y"], RK["z"]             # axis (176, 11)
HALF = RK["section"] / 2
BAR = dict(x0=RK["x0"], x1=RK["x1"], y0=AY - HALF, y1=AY + HALF, z0=AZ - HALF, z1=AZ + HALF)
RARM_X = (107.0, 117.0)
LARM_X = L.ROCK_LEFT_ARM_X
JOURNAL_D = 8.0
SADDLE_R = (103.5, 106.75)
SADDLE_L = (35.0, 41.0)
J_R = (SADDLE_R[0] - CL, SADDLE_R[1] + CL)
J_L = (SADDLE_L[0] - CL, SADDLE_L[1] + CL)
ARM_TIP_Y = 138.0
ARM_TIP_ZB = 10.0                     # arm underside tapers from Z 6 at the bar to Z 10 at the tip


def arm_zb(y):
    return BAR["z0"] + max(0.0, BAR["y0"] - y) / (BAR["y0"] - ARM_TIP_Y) * (ARM_TIP_ZB - BAR["z0"])


# follower (steel transfer pin) at the target hole
TY = L.slider_y(L.SL_TARGET_DEG)      # 141.6
FOL_R = 1.0                           # domed foot radius
ARM_TOP_REL = BAR["z1"] - AZ          # 5: arm top above the axis
LEV_F = AY - TY                       # 34.4


def follower_drop(th):
    """Drop of the follower (domed foot on the arm's top face) for a rock angle th (rad)."""
    a = ARM_TOP_REL + FOL_R
    return a - (a - LEV_F * math.sin(th)) / math.cos(th)


def _solve_hi():
    lo, hi = 0.0, 0.3
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if follower_drop(mid) < PUSH else (lo, mid)
    return math.degrees((lo + hi) / 2)


ROCK_HI = round(_solve_hi(), 3)       # deg
FOL_K = PUSH / ROCK_HI                # mm of follower drop per degree of rock (linearised)

# tooth: neutral face, its normal passes through the rock axis
SP = L.SPINE_STRIKER
PY, PZ, PR = SP["y"], SP["z"], SP["d"] / 2
_ux, _uz = AY - PY, AZ - PZ
_n = math.hypot(_ux, _uz)
U = (_ux / _n, _uz / _n)              # from the pin centre toward the axis
TV = (-U[1], U[0])                    # face direction, pointing up
GAP = 0.1
CY_, CZ_ = PY + (PR + GAP) * U[0], PZ + (PR + GAP) * U[1]      # contact point (0.1 off the pin)
TOOTH_TOP = PZ - PR + 2.0             # 30.5: covers the pin's lower 2 mm, across its centreline
_s = (TOOTH_TOP - CZ_) / TV[1]
TOP_FRONT_Y = CY_ + _s * TV[0]
TOP_BACK_Y = TOP_FRONT_Y + 0.9
UP_Y1 = 146.5
RAMP_DEG = 40.0
RAMP_Z = TOOTH_TOP - (UP_Y1 - TOP_BACK_Y) * math.tan(math.radians(RAMP_DEG))
_s0 = (140.0 - CY_) / TV[0]
FACE_Z_AT_140 = CZ_ + _s0 * TV[1]
UP_X = (LARM_X[0], 33.0)

# frame screw flanges (between the shell's face bosses) and the left saddle's floor screws
FLANGES = [(82.5, 135.5), (144.5, 181.5)]
FLANGE_X = (122.0, 125.0)
SCREW_X = 123.4                       # M2 axis: 0.8 mm pilot wall to X 125, countersink rim 0.4 mm from the slot edge
FRAME_SCREWS_Y = [90.0, 128.0, 152.0, 174.0]
SADDLE_SCREWS = [(36.6, 176.0), (39.4, 176.0)]
SADDLE_L_Z0 = L.Z_FLOOR               # left saddle base stands on the tray floor
# service override: a pin pushed up through the tray floor under the head side of the bar rocks the shaft (+)
OVR = dict(x=45.0, y=180.2, d_hole=2.0, d_pin=1.5)


def ovr_rise(deg):
    """How far the bar's underside rises over the override hole for a rock angle (deg)."""
    t = math.radians(deg)
    dy, dz = OVR["y"] - AY, BAR["z0"] - AZ
    # the bar's flat underside turns about the axis; find its height above the hole
    # underside line: points (p, dz) rotated; at y_rel = dy: p = (dy + dz*sin t)/cos t
    p = (dy + dz * math.sin(t)) / math.cos(t)
    return (p * math.sin(t) + dz * math.cos(t)) - dz


# rock return spring (extension) and its anchor
RSP = dict(x=PIN_X, y=155.0, z0=BAR["z1"], z1=22.0)


def rel_rot(y, z, deg):
    """Point (y, z) rotated by the rock node (about +X through the rock axis)."""
    t = math.radians(deg)
    dy, dz = y - AY, z - AZ
    return AY + dy * math.cos(t) - dz * math.sin(t), AZ + dy * math.sin(t) + dz * math.cos(t)


def rock_of_plunger(p):
    """Rock angle (deg) at plunger travel p (mm) with the slider at +12 deg (linear; exact within 0.01 mm)."""
    return max(0.0, min(p, THROUGH) - FREE) / FOL_K


# ----------------------------------------------------------------------------- helpers
def yz_prism(pts, x0, x1):
    """Polygon in the YZ plane (points are (y, z)) extruded from X x0 to x1."""
    return extrude(Plane.YZ.offset(x0) * Polygon(*pts, align=None), amount=x1 - x0, dir=(1, 0, 0))


def xcyl(x0, x1, y, z, d):
    return cyl((x0, y, z), (x1, y, z), d)


def zcyl(x, y, z0, z1, d):
    return cyl((x, y, z0), (x, y, z1), d)


# ----------------------------------------------------------------------------- parts
def _latch_plate():
    s = box(PL_X0, PLATE["y0"], PLATE["z0"], 120.0, PLATE["y1"], PLATE["z1"])
    s = s.fuse(box(WALL_X0, 76.0, PLATE["z0"], 122.0, 182.0, L.Z_FACE0))
    s = s.cut(box(WALL_X0 - 0.01, 75.0, GROOVE["z0"], GROOVE["x1"], 183.0, GROOVE["z1"]))
    for y0, y1 in FLANGES:                                          # screw flanges
        s = s.fuse(box(FLANGE_X[0] - 0.01, y0, PLATE["z0"], FLANGE_X[1], y1, L.Z_FACE0))
    for y in FRAME_SCREWS_Y:                                        # M2 self-tapping pilots, 8 deep
        s = s.cut(zcyl(SCREW_X, y, L.Z_FACE0 - 8.0, L.Z_FACE0 + 0.1, 1.6))
    for deg in DEGS:
        y = L.slider_y(deg)
        z0 = PLATE["z0"] - 0.1 if deg == L.SL_TARGET_DEG else HOLE_FLOOR
        s = s.cut(zcyl(PIN_X, y, z0, PLATE["z1"] + 0.1, HOLE_D))
        w = V_DEPTH + 0.1
        s = s.cut(yz_prism([(y - w, PLATE["z1"] + 0.1), (y + w, PLATE["z1"] + 0.1), (y, PLATE["z1"] - V_DEPTH)],
                           PL_X0 - 0.1, 106.6))
    return s


def _hanger():
    """Under-plate bracket: right saddle (upper half), follower sleeve, rock stop, spring anchor."""
    s = box(SADDLE_R[0], 138.0, 24.5, CAR_X1, PLATE["y1"], PLATE["z0"])             # flange
    s = s.fuse(zcyl(PIN_X, TY, 17.25, 24.6, HOLE_D + 2.4))                         # sleeve
    s = s.fuse(box(108.0, 160.0, BAR["z1"], 116.0, 164.0, 24.6))                  # rock stop (arm top at rest)
    s = s.fuse(box(110.5, 153.5, RSP["z1"], 113.5, 156.5, 24.6))                  # spring anchor
    s = s.fuse(box(SADDLE_R[0], 170.0, AZ, SADDLE_R[1], 182.0, 24.6))             # saddle hanger
    s = s.cut(zcyl(PIN_X, TY, 17.0, 26.1, HOLE_D))
    s = s.cut(xcyl(SADDLE_R[0] - 1, SADDLE_R[1] + 1, AY, AZ, JOURNAL_D + 2 * CLR))
    return s


def _saddle_block(x0, x1, z0, z1):
    return box(x0, 170.0, z0, x1, 182.0, z1).cut(xcyl(x0 - 1, x1 + 1, AY, AZ, JOURNAL_D + 2 * CLR))


def _saddle_base_l():
    s = _saddle_block(*SADDLE_L, SADDLE_L_Z0, AZ)
    for x, y in SADDLE_SCREWS:                                      # M2 self-tapping pilots from below, 2 deep
        s = s.cut(zcyl(x, y, SADDLE_L_Z0 - 0.1, SADDLE_L_Z0 + 2.0, 1.6))
    return s


def _rock():
    b = BAR
    s = box(b["x0"], b["y0"], b["z0"], b["x1"], b["y1"], b["z1"])
    for j in (J_L, J_R):
        s = s.cut(box(j[0], b["y0"] - 1, b["z0"] - 1, j[1], b["y1"] + 1, b["z1"] + 1))
        s = s.fuse(xcyl(j[0] - 0.01, j[1] + 0.01, AY, AZ, JOURNAL_D))
    # right arm (tapered underside so the tip stays above the tray floor at full rock)
    s = s.fuse(yz_prism([(ARM_TIP_Y, ARM_TIP_ZB), (b["y0"] + 0.5, arm_zb(b["y0"] + 0.5)),
                         (b["y0"] + 0.5, b["z1"]), (ARM_TIP_Y, b["z1"])], *RARM_X))
    # left arm
    s = s.fuse(yz_prism([(140.0, arm_zb(140.0)), (b["y0"] + 0.5, arm_zb(b["y0"] + 0.5)),
                         (b["y0"] + 0.5, b["z1"]), (140.0, b["z1"])], *LARM_X))
    # upstand with the tooth: front = neutral face, back = 40 deg ramp
    s = s.fuse(yz_prism([(140.0, 12.0), (140.0, FACE_Z_AT_140), (TOP_FRONT_Y, TOOTH_TOP),
                         (TOP_BACK_Y, TOOTH_TOP), (UP_Y1, RAMP_Z), (UP_Y1, 12.0)], *UP_X))
    return s


def _follower():
    s = zcyl(PIN_X, TY, BAR["z1"] + FOL_R, FOL_TOP, PIN_D)
    s = s.fuse(zcyl(PIN_X, TY, BAR["z1"] + 0.5, BAR["z1"] + FOL_R, 4.0))
    s = s.fuse(Pos(PIN_X, TY, BAR["z1"] + FOL_R) * Sphere(FOL_R))
    return s


def _carriage_frame():
    c = C0
    s = box(KEEL["x0"], c - CAR_HALF, KEEL_Z0, KEEL["x1"], c + CAR_HALF, FRAME_TOP)            # keel
    s = s.fuse(box(KEEL["x1"] - 0.01, c - CAR_HALF, FLOOR_Z1, CAR_X1, c + CAR_HALF, FRAME_TOP))  # body
    s = s.fuse(box(SHOE_X0, c - SHOE_HALF, FRAME_TOP - 0.01, CAR_X1, c + SHOE_HALF, L.Z_FACE1))  # shoe
    s = s.fuse(box(TONGUE["x0"] - 0.01, c - CAR_HALF, TONGUE["z0"], TONGUE["x1"], c + CAR_HALF, TONGUE["z1"]))
    s = s.cut(box(POCKET[0], c - (KNOB_HALF + 1.0 + CLS), FLOOR_Z1 - 0.1, POCKET[1], c + (KNOB_HALF + 1.0 + CLS), FRAME_TOP))
    s = s.cut(box(POCKET[0], c - (KNOB_HALF + CLS), FRAME_TOP - 0.1, POCKET[1], c + (KNOB_HALF + CLS), L.Z_FACE1 + 0.1))
    s = s.cut(zcyl(BALL_X, c, FLOOR_Z0 - 0.5, BORE_TOP, BALL_D + 0.2))                  # detent bore
    # keel cheek under the bolt: thickened to X 103.25 so the end ramps are 3.75 mm deep in X
    s = s.fuse(box(KEEL["x1"] - 0.01, c - KEEL_RAMP_HALF, KEEL_Z0, KEEL_X1B, c + KEEL_RAMP_HALF, KEEL_CHEEK_Z1))
    # 45 deg ramps on both Y ends, facing the bolt (-X): a bolt left extended is pushed back as the slider returns
    for sg in (-1, 1):
        y_e = c + sg * KEEL_RAMP_HALF                    # end of the keel at X KEEL_X1B
        d = KEEL_X1B - (KEEL["x0"] - 0.5)
        tri = [(KEEL["x0"] - 0.5, y_e - sg * d), (KEEL_X1B + 2.0, y_e + sg * 2.0), (KEEL["x0"] - 0.5, y_e + sg * 4.0)]
        s = s.cut(extrude(Plane.XY.offset(KEEL_Z0 - 1) * Polygon(*tri, align=None), amount=KEEL_RAMP_Z1 - KEEL_Z0 + 1, dir=(0, 0, 1)))
    s = s.cut(xcyl(KEEL["x0"] - 0.5, KEEL_X1B + 0.5, L.BOLT["y"], L.BOLT["z"], L.BOLT["d"] + 2 * CL))
    s = s.cut(_index_inlay())
    return s


def _carriage_floor():
    c = C0
    s = box(KEEL["x1"], c - CAR_HALF, FLOOR_Z0, CAR_X1, c + CAR_HALF, FLOOR_Z1)
    s = s.cut(zcyl(PIN_X, c, FLOOR_Z0 - 0.1, FLOOR_Z1 + 0.1, HOLE_D))
    s = s.cut(zcyl(BALL_X, c, FLOOR_Z0 - 0.1, FLOOR_Z1 + 0.1, BALL_D + 0.2))
    return s


def _knob():
    c, (x0, x1) = C0, KNOB_X
    z0 = L.Z_FACE1 - KNOB_H
    s = box(x0, c - KNOB_HALF, z0, x1, c + KNOB_HALF, L.Z_FACE1)
    s = s.fuse(box(x0, c - KNOB_HALF - 1.0, z0, x1, c - KNOB_HALF + 0.01, FRAME_TOP - 0.05))   # retaining lips
    s = s.fuse(box(x0, c + KNOB_HALF - 0.01, z0, x1, c + KNOB_HALF + 1.0, FRAME_TOP - 0.05))
    R = 30.0                                                                                  # concave thumb pad
    s = s.cut(Pos((x0 + x1) / 2, c, L.Z_FACE1 - 0.5 + R) * Sphere(R))
    s = s.cut(zcyl(KNOB_SPRING_X, c, z0 - 0.1, 40.9, 2.8))                                  # spring pocket
    return s


def _pin():
    return zcyl(PIN_X, C0, PIN_TIP, 41.2, PIN_D)


def _index_inlay():
    return box(103.6, C0 - 0.4, 42.1, 106.4, C0 + 0.4, L.Z_FACE1)


def _screw_cuts():
    """Ø2.4 clearance holes with 90 deg countersinks (Ø4.0 at the face) through the face plate."""
    from build123d import Cone
    out = []
    for y in FRAME_SCREWS_Y:
        c = zcyl(SCREW_X, y, L.Z_FACE0 - 0.1, L.Z_FACE1 + 0.1, 2.4)
        c = c.fuse(Pos(SCREW_X, y, L.Z_FACE1 - 0.35) * Cone(1.2, 2.1, 0.9))
        out.append(c)
    return out


def _tray_cuts():
    cuts = [zcyl(x, y, L.Z_SKIN - 0.5, L.Z_FLOOR + 0.1, 2.4) for x, y in SADDLE_SCREWS]
    cuts.append(zcyl(OVR["x"], OVR["y"], L.Z_SKIN - 0.5, L.Z_FLOOR + 0.1, OVR["d_hole"]))
    return cuts


def _tick_boxes():
    out = []
    for deg in DEGS:
        y = L.slider_y(deg)
        x0 = 99.2 if deg % 10 == 0 else 100.6
        out.append(box(x0, y - 0.4, 42.1, 102.6, y + 0.4, L.Z_FACE1))
    return out


# ----------------------------------------------------------------------------- module
def build() -> Module:
    c = C0
    nodes = [
        Node("meridian_follower", None, "prismatic", axis=(0, 0, -1), var="rock", scale=FOL_K),
        Node("meridian_knob_spring", "carriage", "stretch", origin=(KNOB_SPRING_X, c, FLOOR_Z1), axis=(0, 0, 1),
             var="plunger", scale=-1.0 / (40.9 - FLOOR_Z1), lo=0.0, hi=THROUGH),
        Node("meridian_rock_spring", None, "stretch", origin=(RSP["x"], RSP["y"], RSP["z1"]), axis=(0, 0, 1),
             var="rock", scale=(AY - RSP["y"]) * math.sin(math.radians(ROCK_HI)) / (RSP["z1"] - RSP["z0"]) / ROCK_HI,
             lo=0.0, hi=ROCK_HI),
    ]
    ticks = _tick_boxes()
    tick_shape = ticks[0]
    for t in ticks[1:]:
        tick_shape = tick_shape.fuse(t)
    sp = dict(role="spring", check=False, color=C["steel"], metal=True, material="spring steel", tol=0.2, ang=0.8)
    parts = [
        Part("meridian_latch_plate", _latch_plate(), color=C["petg"], material="PETG",
             name="Latch plate and guide wall (26 holes, +12 through)", tol=0.1),
        Part("meridian_hanger", _hanger(), color=C["petg"], material="PETG",
             name="Under-plate bracket: right saddle, follower sleeve, rock stop", touches=("meridian_latch_plate",)),
        Part("meridian_saddle_r_cap", _saddle_block(*SADDLE_R, 5.0, AZ), color=C["petg"], material="PETG",
             name="Right saddle cap", touches=("meridian_hanger",)),
        Part("meridian_saddle_l_base", _saddle_base_l(), color=C["petg"], material="PETG",
             name="Left saddle base"),
        Part("meridian_saddle_l_cap", _saddle_block(*SADDLE_L, AZ, BAR["z1"] + 1.0), color=C["petg"], material="PETG",
             name="Left saddle cap", touches=("meridian_saddle_l_base",)),
        Part("meridian_rock", _rock(), node="rock", color=C["petg"], material="PETG (printed flat)",
             name="Rock shaft (U, 10 x 10) with catch tooth", tol=0.1),
        Part("meridian_follower", _follower(), node="meridian_follower", color=C["steel"], metal=True,
             role="hardware", material="steel", name="Transfer pin (Ø2 steel, domed foot)"),
        Part("meridian_carriage", _carriage_frame(), node="carriage", color=C["petg"], material="PETG",
             name="Slider carriage with keel"),
        Part("meridian_carriage_floor", _carriage_floor(), node="carriage", color=C["petg"], material="PETG",
             name="Carriage floor plate", touches=("meridian_carriage",)),
        Part("meridian_ball", Pos(BALL_X, c, BALL_ZC) * Sphere(BALL_D / 2), node="carriage", color=C["steel"],
             metal=True, role="hardware", material="steel ball Ø3", name="Detent ball"),
        Part("meridian_knob", _knob(), node="plunger", color=C["bronze"], material="PETG, bronze",
             name="Slider knob (flush, concave pad)"),
        Part("meridian_pin", _pin(), node="plunger", color=C["steel"], metal=True, role="hardware",
             material="steel pin Ø2", name="Plunger pin", touches=("meridian_knob",)),
        Part("meridian_detent_spring", kit.spring((BALL_X, c, BALL_ZC + 1.5), (BALL_X, c, BORE_TOP), 3.0, 0.4, 6),
             node="carriage", name="Detent spring", **sp),
        Part("meridian_knob_spring", kit.spring((KNOB_SPRING_X, c, FLOOR_Z1), (KNOB_SPRING_X, c, 40.9), 2.5, 0.25, 8),
             node="meridian_knob_spring", name="Knob return spring", **sp),
        Part("meridian_rock_spring", kit.spring((RSP["x"], RSP["y"], RSP["z0"]), (RSP["x"], RSP["y"], RSP["z1"]), 4.0, 0.5, 7),
             node="meridian_rock_spring", name="Rock shaft return spring (extension)", **sp),
        Part("meridian_ticks", tick_shape, color=C["brown"], material="PLA, Engraving Brown (face-plate swap layer)",
             name="Meridian scale ticks", check=False, role="paper"),
        Part("meridian_index", _index_inlay(), node="carriage", color=C["ivory"], material="PETG, ivory inlay",
             name="Carriage index line", check=False, role="paper"),
    ]
    labels = [Label(f"meridian_lbl_{'p' if d > 0 else 'm' if d < 0 else ''}{abs(d)}",
                    ("+" if d > 0 else "−" if d < 0 else "") + str(abs(d)),
                    (124.6, L.slider_y(d), L.Z_FACE1), (0, 0, 1), (0, 1, 0), 2.6, font="serif")
              for d in (30, 20, 10, 0, -10, -20)]
    labels.append(Label("meridian_lbl_title", "MERIDIAN", (PIN_X, 186.5, L.Z_FACE1), (0, 0, 1), (0, 1, 0), 3.0, font="caps"))
    st = lambda deg: L.slider_y(deg) - C0
    open_ = {"cap": 150, "key_present": 1, "key_turn": 90, "bolt": 5}
    poses = {
        "p6_click_m20_pressed": {**open_, "slider": st(-20), "plunger": 3},
        "p6_click_p30_pressed": {**open_, "slider": st(30), "plunger": 3},
        "p6_target_mid": {**open_, "slider": st(12), "plunger": 5.0, "rock": rock_of_plunger(5.0)},
        "p6_target_touch": {**open_, "slider": st(12), "plunger": FREE},
        "p6_rock_hi_only": {"rock": "hi"},
        "p6_slider_p14": {**open_, "slider": st(14)},
    }
    notes = [
        "FLAW: the written spec has the pin's last 2 mm trip the catch, and layout's post top at Z 25.5 under a "
        "4 mm latch plate (Z 26..30) with the pin resting above it leaves only about 2.2 mm of the 7 mm for the arm, "
        "which against a catch with 2 mm engagement releases with no margin. FIX: the arm is pushed through a Ø2 steel "
        f"transfer pin standing on the arm's top face and guided in the plate's through-hole and a sleeve; the pin meets it "
        f"after {FREE:.1f} mm and pushes it {PUSH:.1f} mm, rocking the shaft {ROCK_HI:.2f} deg.",
        "FLAW: a straight post on the arm cannot reach into the plate, because its top swings about 1.9 mm toward the tail "
        "over a 4 mm stroke while the neighbouring blind holes leave only 2.3 mm between them. FIX: the transfer pin sits "
        "on the arm top 5 mm above the axis, where the contact only drifts 0.6 mm and the pin itself never moves sideways.",
        "FLAW: a vertical tooth face touching the pin on its centreline sits 19 mm above the rock axis, so it swings "
        "about 2.3 mm toward the tail as it drops and would drag the drawer in against its spring before letting go. "
        "FIX: the tooth face is tilted 28 deg so its normal at the contact passes through the rock axis (contact 0.75 mm "
        "below the pin centreline, 2 mm engagement measured vertically); the drawer spring gives no torque on the shaft "
        "and the face slides off the pin, pinching it by at most 0.02 mm.",
        "FLAW: 10 x 10 arms rocked down 7 deg would put the arm tips 1.6 mm into the tray floor. FIX: both arms taper "
        f"underneath from Z 6 at the bar to Z {ARM_TIP_ZB:.0f} at the tips.",
        "FLAW: layout's keel (Z 18..40) leaves 0.25 mm of wall under a Ø3.5 bolt hole at Z 20. FIX: the keel runs down "
        f"to Z {KEEL_Z0} for a 1.2 mm wall (inside the envelope).",
        f"DEVIATION: the latch plate starts at X {PL_X0} instead of 104 (still 0.25 mm clear of the keel) to carry the "
        "detent notch row: a 90 deg V notch, 1.2 mm deep, at every click, for the Ø3 steel ball at X 104.",
        "DEVIATION: the right arm's post is replaced by the steel transfer pin (meridian_follower, own node driven by "
        f"`rock` at {FOL_K:.4f} mm per degree) and a sleeve hung under the plate; the pin presses the arm at "
        f"ROCK_RIGHT_TIP.",
        "DEVIATION: the left saddle base stands on the tray floor (Z 4) and is held by two M2 x 6 self-tapping screws up "
        "through the floor from the back (tray_cuts: Ø2.4 holes at X 36.6 and 39.4, Y 176); M3 does not fit, since "
        "under the Ø8.4 journal bore there is only 2.8 mm of material in a 6 mm wide block, and two screws also stop "
        "the saddle turning. The cap is screwed to the base (screws not modelled).",
        "DEVIATION: the latch-plate frame is screwed down through the face plate with four M2 countersunk self-tapping "
        "screws at X 123.4, Y 90, 128, 152, 174 into two flanges X 122..125 (Y 82.5..135.5 and 144.5..181.5, clear of "
        "the shell's bosses); face_cuts carry the Ø2.4 holes with 90 deg countersinks Ø4.0 at the face. M3 does not fit: "
        "a 3 mm flange cannot hold an M3 pilot, and an M3 countersink (Ø6) would break into the slot edge at X 121; "
        "the M2 countersink rim stays 0.4 mm from the slot edge.",
        f"SERVICE OVERRIDE (rule 3): with the back skin off, push a Ø1.5 pin (a straightened paper clip) straight up "
        f"through the Ø2 hole in the tray floor at X {OVR['x']:.0f}, Y {OVR['y']}: it lifts the head side of the rock "
        f"shaft's bar, {OVR['y'] - AY:.1f} mm beyond the axis, so the shaft rocks the same way as the plunger drives it and "
        f"the tooth drops. About {ovr_rise(3.6):.2f} mm of push frees the drawer and {ovr_rise(ROCK_HI):.2f} mm gives the "
        "full rock; the return spring needs roughly 10 N at the pin. Pushing up under either arm would lift the tooth "
        "instead, so the hole is on the far side of the axis.",
        "REQUEST: shell: put a matching Ø2 hole (or a hole under the label) in the back skin at the override hole, "
        "and apply meridian.tray_cuts (two Ø2.4 saddle screw holes and the Ø2 override hole) to the tray floor.",
        "REQUEST: keylock: keep X 99.25..103.5 clear above Z 16.8 for Y 76..182 apart from the bolt itself (the keel and "
        "its cheek sweep it); the bolt tip at X 103 stays 0.25 mm clear of the latch plate.",
        "DEVIATION (keylock request): the keel is 14 mm long (Y 113..127 at 0 deg) where the bolt runs, thickened under "
        "the latch plate to X 103.25 (Z 17..25.5), with a 45 deg ramp on each Y end facing the bolt, 3.75 mm deep in X, "
        "so a bolt left extended is pushed back as the slider returns and snaps into the keel's hole at 0 deg; the keel "
        "above Z 30 stays 15.5 mm long.",
        "REQUEST: shell: apply meridian.face_cuts (26 tick inlay pockets 0.4 mm deep, X 99.2..102.6) to the face plate.",
        f"Rock relation for the viewer: rock = max(0, plunger - {FREE}) * {ROCK_HI / PUSH:.4f} deg/mm with the slider at +12 "
        "deg (rock stays 0 at every other click); the follower node follows `rock` by itself.",
    ]
    return Module("meridian", parts=parts, nodes=nodes, face_cuts=ticks + _screw_cuts(), tray_cuts=_tray_cuts(), labels=labels,
                  vars={"rock": {"hi": ROCK_HI}}, poses=poses, notes=notes)


# ----------------------------------------------------------------------------- self test
def _vol(a, b):
    try:
        r = a.intersect(b)
    except Exception:
        return -1.0
    if r is None:
        return 0.0
    return sum(x.volume for x in r) if isinstance(r, (list, tuple)) else r.volume


def selftest():
    m = build()
    nodes, vars_ = kit.all_nodes([m]), kit.all_vars([m])
    P = {p.id: p for p in m.parts}
    live = [p for p in m.parts if p.check]
    res = []

    def st(deg, **kw):
        return {"slider": L.slider_y(deg) - C0, **kw}

    def at(pid, state):
        return kit.posed(P[pid], nodes, state)

    def hits(state, extra=(), exclude=()):
        ps = [p for p in live if p.id not in exclude] + list(extra)
        return kit.interference(ps, nodes, state)

    def fmt(h):
        return "; ".join(f"{x['a']}/{x['b']} {x.get('overlap_mm3', x.get('error'))}" for x in h) or "none"

    # 1. every click: press 3 mm clear; 3.5 mm blocked by the hole floor (except +12)
    bad, blocked_ok, msgs = [], True, []
    for d in DEGS:
        h = hits(st(d, plunger=BLIND, rock=rock_of_plunger(BLIND) if d == L.SL_TARGET_DEG else 0))
        if h:
            bad.append(f"{d}: {fmt(h)}")
        s35 = st(d, plunger=3.5)
        if d == L.SL_TARGET_DEG:
            s35["rock"] = rock_of_plunger(3.5)
            h2 = hits(s35)
            if h2:
                blocked_ok = False; msgs.append(f"+12 @3.5 not free: {fmt(h2)}")
        else:
            v = _vol(at("meridian_pin", s35), P["meridian_latch_plate"].shape)
            if v <= 0.5:
                blocked_ok = False; msgs.append(f"{d}: pin/plate only {v:.2f}")
    res.append(("26 clicks: knob presses 3 mm clear", not bad, "; ".join(bad) or "all 26 clear"))
    res.append(("3.5 mm press blocked at 25 blind holes, free at +12", blocked_ok,
                "; ".join(msgs) or "pin/plate overlap > 0.5 mm3 at every blind hole; +12 clear with rock following"))

    # 2. half-way between clicks: 1 mm press lands on the plate
    vs = []
    for d in DEGS[:-1]:
        vs.append(_vol(at("meridian_pin", {"slider": L.slider_y(d) - C0 + 1.8, "plunger": 1.0}),
                       P["meridian_latch_plate"].shape))
    res.append(("between clicks: 1 mm press hits the plate", min(vs) > 0.5,
                f"pin/plate overlap min {min(vs):.2f} mm3 over the 25 gaps"))

    # 3. pressed 3 mm, carriage moved 1.8 mm: pin is in a hole
    vs = []
    for d in DEGS:
        for sgn in (1, -1):
            if (d == DEGS[0] and sgn < 0) or (d == DEGS[-1] and sgn > 0):
                continue
            s = {"slider": L.slider_y(d) - C0 + 1.8 * sgn, "plunger": BLIND}
            vs.append(_vol(at("meridian_pin", s), P["meridian_latch_plate"].shape))
    res.append(("pressed 3 mm: moving 1.8 mm is blocked", min(vs) > 0.5, f"pin/plate overlap min {min(vs):.2f} mm3"))

    # 4. the target
    ok, det = True, []
    for p in (FREE, 3.0, 4.0, 5.0, 6.0, THROUGH):
        h = hits(st(12, plunger=p, rock=rock_of_plunger(p)))
        if h:
            ok = False; det.append(f"p={p}: {fmt(h)}")
    res.append(("+12: knob presses 7 mm with rock following, clear", ok,
                "; ".join(det) or f"clear at p = {FREE}, 3, 4, 5, 6, 7 (rock hi = {ROCK_HI} deg)"))
    v = _vol(at("meridian_pin", st(12, plunger=THROUGH)), at("meridian_follower", {}))
    res.append(("+12 pressed 7 mm with rock at 0 hits the follower", v > 0.5, f"pin/follower {v:.2f} mm3"))

    # 5. the catch
    def striker(dy=0.0):
        return xcyl(SP["x0"], SP["x1"], SP["y"] + dy, SP["z"], SP["d"])
    v0 = _vol(striker(), P["meridian_rock"].shape)
    v3 = _vol(striker(3.0), P["meridian_rock"].shape)
    sweep = striker(0.0).fuse(box(SP["x0"], SP["y"], SP["z"] - PR, SP["x1"], 237.0, SP["z"] + PR)).fuse(striker(237.0 - SP["y"]))
    stand = Part("standin_striker_sweep", sweep)
    h = hits({"rock": ROCK_HI}, extra=[stand])
    hs = [x for x in h if "standin_striker_sweep" in (x["a"], x["b"])]
    res.append(("catch holds at rock 0 (striker +3 mm hits the tooth)", v0 < 0.01 and v3 > 0.5,
                f"at rest {v0:.3f} mm3, moved +3 mm {v3:.2f} mm3"))
    res.append(("catch released at rock hi (striker free to Y 237)", not hs, fmt(hs)))
    pinch = max(_vol(striker(), at("meridian_rock", {"rock": ROCK_HI * f})) for f in (0.1, 0.2, 0.3, 0.5, 0.75))
    res.append(("release does not drag the drawer (pinch while rocking)", pinch < 0.05, f"max overlap {pinch:.3f} mm3"))
    # drop at the tooth
    y1, z1 = rel_rot(TOP_FRONT_Y, TOOTH_TOP, ROCK_HI)
    cut = at("meridian_rock", {"rock": ROCK_HI}).intersect(box(UP_X[0], 130, 12, UP_X[1], 160, 40))
    bbz = max(x.bounding_box().max.Z for x in (cut if isinstance(cut, (list, tuple)) else [cut]))
    drop = TOOTH_TOP - z1
    res.append(("tooth drops >= 4 mm for the 4.2 mm push", drop >= 4.0 and bbz < PZ - PR,
                f"tooth top corner drops {drop:.2f} mm (to Z {z1:.2f}); highest point of upstand at hi Z {bbz:.2f} "
                f"vs pin bottom {PZ - PR:.1f} ({PZ - PR - bbz:.2f} mm clear)"))

    # 6. the keel and the bolt
    bolt = Part("standin_bolt", xcyl(72.0, L.BOLT["x_tip_locked"], L.BOLT["y"], L.BOLT["z"], L.BOLT["d"]))
    h0 = hits({}, extra=[bolt])
    vb = [_vol(bolt.shape, at("meridian_carriage", {"slider": s})) for s in (3.6, -3.6)]
    res.append(("bolt in, slider 0: clear", not h0, fmt(h0)))
    res.append(("bolt in: one click either way hits the keel", min(vb) > 0.5, f"bolt/keel {vb[0]:.2f}, {vb[1]:.2f} mm3"))
    bad = []
    for d in DEGS:
        h = hits(st(d))
        if h:
            bad.append(f"{d}: {fmt(h)}")
    for k in range(-20, 30, 1):          # between clicks the ball rides up on its spring: leave it out
        s = L.slider_y(k) - C0 + 0.9
        h = hits({"slider": s}, exclude=("meridian_ball",))
        if h:
            bad.append(f"{s:.1f}: {fmt(h)}")
    bw = Part("standin_bolt_out", xcyl(72.0, L.BOLT["x_tip_locked"] - L.BOLT["withdraw"], L.BOLT["y"], L.BOLT["z"], L.BOLT["d"]))
    for s in (-36.0, 0.0, 3.6, 54.0):
        h = hits({"slider": s}, extra=[bw])
        h = [x for x in h if "standin_bolt_out" in (x["a"], x["b"])]
        if h:
            bad.append(f"withdrawn bolt at {s}: {fmt(h)}")
    res.append(("no bolt: carriage travels -36..+54 clear", not bad,
                "; ".join(bad) or "clear at all 26 clicks and 50 off-click points (ball excluded off-click); withdrawn bolt clear"))

    # 6b. a bolt left extended is ramped back as the slider returns to 0 from either side
    from build123d import Cone, Rot
    b = L.BOLT
    keel = P["meridian_carriage"].shape.intersect(box(98.0, 100.0, 15.0, 104.0, 140.0, 26.0))
    keel = keel if not isinstance(keel, (list, tuple)) else keel[0].fuse(*keel[1:]) if len(keel) > 1 else keel[0]
    bolt_x = cyl((b["x_tip_locked"] - 25.0, b["y"], b["z"]), (b["x_tip_locked"] - 0.5, b["y"], b["z"]), b["d"]).fuse(
        Pos(b["x_tip_locked"] - 0.25, b["y"], b["z"]) * Rot(0, 90, 0) * Cone(b["d"] / 2, b["d"] / 2 - 0.5, 0.5))

    def retract(s):
        k = Pos(0, s, 0) * keel
        if _vol(bolt_x, k) <= 0.01:
            return 0.0
        lo, hi = 0.0, b["withdraw"]
        for _ in range(12):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if _vol(Pos(-mid, 0, 0) * bolt_x, k) > 0.01 else (lo, mid)
        return hi
    ok, det = True, []
    for sg in (1, -1):
        ss = [sg * (10.0 - 0.25 * i) for i in range(41)]
        rr = [retract(s) for s in ss]
        steps = [rr[i + 1] - rr[i] for i in range(len(rr) - 1)]
        worst = max(steps)
        rmax = max(rr)
        ok &= worst <= 0.25 * 1.05 + 0.02 and rr[-1] == 0.0 and rmax <= b["withdraw"]
        det.append(f"from {'+' if sg > 0 else '-'}: push-back rises at most {worst:.2f} mm per 0.25 mm of travel, "
                   f"max {rmax:.2f} mm (bolt can give {b['withdraw']}), 0 at 0 deg")
    res.append(("extended bolt is ramped back as the slider returns to 0", ok, "; ".join(det)))

    # 7. the rock shaft rocks clear
    bad = []
    for f in (0.25, 0.5, 0.75, 1.0):
        h = hits({"rock": ROCK_HI * f})
        if h:
            bad.append(f"{f:.2f} hi: {fmt(h)}")
    bb = at("meridian_rock", {"rock": ROCK_HI}).bounding_box()
    if bb.min.Z < 5.0:
        bad.append(f"arm dips to Z {bb.min.Z:.2f}")
    res.append(("rock shaft rocks 0..hi clear", not bad, "; ".join(bad) or f"clear; lowest point at hi Z {bb.min.Z:.2f}"))

    # 7b. service override: a pin pushed up under the head side of the bar drops the tooth
    rise = ovr_rise(ROCK_HI)
    def spin(h):
        return zcyl(OVR["x"], OVR["y"], 0.0, BAR["z0"] + h, OVR["d_pin"])
    v_block = _vol(spin(0.3), P["meridian_rock"].shape)
    v_hi = _vol(spin(rise - 0.1), at("meridian_rock", {"rock": ROCK_HI}))
    drop_frac = rel_rot(TOP_FRONT_Y, TOOTH_TOP, 3.6)
    res.append(("service pin from below rocks the shaft the releasing way", v_block > 0.1 and v_hi < 0.01 and rise > 0,
                f"pin raised 0.3 mm hits the bar at rock 0 ({v_block:.2f} mm3); at rock hi the bar has risen "
                f"{rise:.2f} mm over the hole and the pin raised 0.1 mm less is clear ({v_hi:.3f} mm3); "
                f"{ovr_rise(3.6):.2f} mm of push gives 3.6 deg = tooth down {TOOTH_TOP - drop_frac[1]:.2f} mm"))

    # 8. twist of the bar under 2 N at the arm tip
    G, F = 700.0, 2.0
    T = F * LEV_F
    J_sq = 0.1406 * RK["section"] ** 4
    J_rd = math.pi * JOURNAL_D ** 4 / 32
    L_tot = (sum(RARM_X) / 2) - (sum(LARM_X) / 2)
    L_rd = (J_L[1] - J_L[0]) + (J_R[1] - J_R[0])
    phi = T / G * ((L_tot - L_rd) / J_sq + L_rd / J_rd)
    lost = phi * (AY - TOP_FRONT_Y)
    res.append(("twist under 2 N at the arm tip", drop - lost >= 2.0 + 1.5,
                f"T {T:.0f} N.mm over {L_tot:.1f} mm ({L_rd:.1f} mm of it Ø8 journal): {math.degrees(phi):.2f} deg, "
                f"eats {lost:.2f} mm at the tooth -> tooth drop {drop - lost:.2f} mm under load vs 2 mm engagement"))
    return res


if __name__ == "__main__":
    for n, ok, d in selftest():
        print("PASS" if ok else "FAIL", n, "-", d)
