"""P5, the hidden keyhole: warded lock under the compass post, its key, the star cap and the steel bolt
that holds the meridian slider (D32).

Layout of the lock (all under the compass bracket, whose underside is Z 21.8):

    Z 18.0..21.6  rotor (Ø16) with the 10 x 4.5 key slot; the key's wide top sits in it and turns it.
                  A lug on its rim runs in a 112-degree recess in the collar: the end stops (chassis).
                  A steel ball in the housing clicks into dimples at 0 and 90 degrees.
    Z 11.0..18.0  ward chamber (bore Ø13.4) in the fixed housing:
                  inner wards: two arcs r 2.4..3.3 rising 2.5 mm from the floor, right in the key's path,
                  so the key's bit is cut away from below (|u| < 3.5) to pass over them;
                  outer wards: two shelves r 3.9..6.8, Z 15..17.6, just outside the entry slot,
                  passed by a groove in each edge of the bit.
    Z  9.5..11.0  chamber floor, with an arc slot the crank pin swings through.
    Z  6.0..9.25  bolt carrier (scotch yoke): the rotor's Ø3 crank pin (r 5, at bearing 180 when
                  locked) pulls the slot's -X wall, so the bolt is withdrawn 5*sin(key_turn).
                  The slot is 5.5 mm longer on the +X side (lost motion): a spring extends the bolt,
                  and if the bolt is held back by the carriage the rotor still turns freely.
    Z  4.5..9.5   carrier frame (base, side rails, spring seat, overtravel stop).
    bolt          Ø3 steel, axis X at Y 120, Z 20, glued in the carrier's upright, tip at X 103,
                  slides in a U-channel guide (X 90..99.25) closed on top by the bracket underside.
    star cap      Ø13 x 1.5 on the post top (Z 41..42.5), turns on a Ø2 steel pin at CAP_PIVOT.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np
from build123d import Axis, Face, Pos, Sphere, Wire, chamfer, extrude

sys.path.insert(0, str(Path(__file__).parent))
import kit  # noqa: E402
import layout as L  # noqa: E402
from kit import Module, Node, Part, box, cyl  # noqa: E402

C = L.C
CX, CY = L.CX, L.CY
PX, PY = L.CAP_PIVOT

# ----------------------------------------------------------------------------- dimensions
Z_BRK = L.BRACKET["z0"]          # 21.8 bracket underside
ROTOR = dict(r=8.0, z0=18.0, z1=21.6, slot=(10.0, 4.5))
BORE_R = 8.2                     # rotor bore in the collar
COLLAR_R = 10.7
CHAMBER_R = 6.7                  # ward chamber bore
FLOOR = dict(z0=9.5, z1=11.0)
CRANK_R = 5.0                    # crank pin radius -> 5 mm of bolt travel
PIN_D = 3.0
PIN_Z = (6.5, 21.0)
CARRIER = dict(x0=57.0, x1=86.0, y0=116.0, y1=129.0, z0=6.0, z1=9.25)
UPRIGHT = dict(x0=80.0, x1=86.0, y0=117.3, y1=122.7, z1=21.2)
BOLT_X0 = 81.0
BY, BZ, BD = L.BOLT["y"], L.BOLT["z"], L.BOLT["d"]
BTIP = L.BOLT["x_tip_locked"]
GUIDE = dict(x0=90.0, x1=99.25, y0=115.5, y1=124.5, z0=14.5)
# service override (design rule 3): a Ø1.5 rod pushed up through the tray floor rides a ramp in the carrier
SERVICE = dict(x=81.5, y=BY, rod=1.5, hole=2.0, rise=8.0)
DETENT = dict(y=133.9, z=19.8, ball=3.0, depth=0.6)

# key (local u = X - CX at key_turn 0; the key is 4 thick along Y)
KEY_T = 4.0
KEY_HALF_W = 4.75                # bit is 9.5 wide (keyway 10)
KEY_Z0 = 11.25                   # bit bottom, seated
KEY_LEG_U = 3.5                  # bottom cut: |u| < 3.5 is cut away to Z 13.75 (inner wards)
KEY_LEG_Z1 = 13.75
KEY_GROOVE_U = 3.11              # edge grooves: |u| > 3.11 cut away Z 15.75..17.85 (outer wards)
KEY_GROOVE_Z = (15.75, 17.85)
KEY_TOP_Z = 21.6                 # top of the wide part (in the rotor slot)
BOW_C = 55.0                     # bow centre height
BOW_R = 11.0


def bolt_of(t: float) -> float:
    """Bolt withdrawal (mm) for a key angle t (deg): the scotch-yoke relation."""
    return 5.0 * math.sin(math.radians(t))


def ball_of(t: float) -> float:
    """Detent ball pushed back (mm) by the rotor rim between the two dimples."""
    return DETENT["depth"] * min(1.0, 3.0 * abs(math.sin(math.radians(2 * t))))


BOLT_REL = "5*sin(key_turn*pi/180)"
BALL_REL = "0.6*min(1, 3*abs(sin(key_turn*pi/90)))"


# ----------------------------------------------------------------------------- helpers
def _poly_prism(pts, z0, z1):
    f = Face(Wire.make_polygon([(x, y, z0) for x, y in pts], close=True))
    return extrude(f, amount=z1 - z0, dir=(0, 0, 1))


def sector(r0, r1, b0, b1, z0, z1, cx=CX, cy=CY):
    """Annular sector about (cx, cy): radii r0..r1, compass bearings b0..b1 (clockwise), Z z0..z1."""
    ring = cyl((cx, cy, z0), (cx, cy, z1), 2 * r1)
    if r0 > 0:
        ring = ring - cyl((cx, cy, z0 - 1), (cx, cy, z1 + 1), 2 * r0)
    n = max(3, int(abs(b1 - b0) / 8) + 2)
    pts = [(cx, cy)] + [kit.bearing_xy(cx, cy, 2.2 * r1, b) for b in np.linspace(b0, b1, n)]
    return ring & _poly_prism(pts, z0 - 0.5, z1 + 0.5)


def _vol(a, b) -> float:
    try:
        c = a & b
    except Exception:
        return float("nan")
    if c is None:
        return 0.0
    return float(sum(s.volume for s in c.solids())) if hasattr(c, "solids") else float(c.volume)


def _star(cx, cz, y0, r_card, r_diag, r_val, thick, axis="y", trunc=0.6, tip_w=1.0):
    """Eight-point compass star in the XZ plane (axis='y') or XY plane (axis='z'), tips truncated."""
    pts = []
    for k in range(8):
        a = math.radians(45 * k)
        R = r_card if k % 2 == 0 else r_diag
        d = np.array([math.sin(a), math.cos(a)]); n = np.array([math.cos(a), -math.sin(a)])
        c = d * (R - trunc)
        pts += [tuple(c - n * tip_w / 2), tuple(c + n * tip_w / 2)]
        av = a + math.radians(22.5)
        pts.append((r_val * math.sin(av), r_val * math.cos(av)))
    if axis == "y":
        f = Face(Wire.make_polygon([(cx + u, y0, cz + w) for u, w in pts], close=True))
        return extrude(f, amount=thick, dir=(0, 1, 0))
    f = Face(Wire.make_polygon([(cx + u, cz + w, y0) for u, w in pts], close=True))
    return extrude(f, amount=thick, dir=(0, 0, 1))


# ----------------------------------------------------------------------------- parts
def wards():
    """The fixed wards (part of the housing), returned separately for the selftest."""
    w = []
    # inner wards: arcs rising from the floor inside the entry slot, gaps only where a thin blade enters
    for b0 in (108, 288):
        w.append(sector(2.4, 3.3, b0, b0 + 144, FLOOR["z1"], 13.5))
    # outer wards: shelves from the chamber wall just past the entry slot, stepped underneath for printing
    for b0 in (128, 308):
        w.append(sector(3.9, CHAMBER_R + 0.1, b0, b0 + 27, 16.0, 17.6))
        w.append(sector(5.4, CHAMBER_R + 0.1, b0, b0 + 27, 15.0, 16.0))
    out = w[0]
    for s in w[1:]:
        out = out + s
    return out


def housing():
    f = FLOOR
    body = box(53.3, 114.0, f["z0"], 74.7, 136.0, f["z1"])
    body = body + cyl((CX, CY, f["z1"]), (CX, CY, Z_BRK), 2 * COLLAR_R)
    body = body + box(49.3, 121.0, f["z0"], 54.0, 129.0, Z_BRK)            # west mounting ear
    body = body + box(58.0, 133.0, f["z0"], 70.0, 140.0, Z_BRK)            # detent boss / north ears
    body = body - cyl((CX, CY, ROTOR["z0"]), (CX, CY, Z_BRK + 1), 2 * BORE_R)
    body = body - cyl((CX, CY, f["z1"]), (CX, CY, ROTOR["z0"]), 2 * CHAMBER_R)
    body = body - sector(7.5, 9.5, 39, 151, 19.8, Z_BRK + 1)             # stop recess for the rotor lug
    body = body - sector(3.3, 6.7, 160, 290, f["z0"] - 1, f["z1"] + 0.01)  # crank pin swing slot
    body = body - cyl((CX, 131.0, DETENT["z"]), (CX, 138.5, DETENT["z"]), 3.2)  # detent ball bore
    for x, y in ((51.3, 125.0), (59.6, 137.6), (68.4, 137.6)):           # M2 screws into the bracket
        body = body - cyl((x, y, f["z0"] - 1), (x, y, Z_BRK + 1), 2.2)
    return body + wards()


def frame():
    s = box(44.0, 114.0, 4.5, 88.0, 131.0, 5.75)
    for b in ((44.0, 114.0, 5.75, 88.0, 115.75, FLOOR["z0"]), (44.0, 129.25, 5.75, 88.0, 131.0, FLOOR["z0"]),
              (44.0, 114.0, 5.75, 46.0, 131.0, FLOOR["z0"]), (86.25, 114.0, 5.75, 88.0, 131.0, FLOOR["z0"])):
        s = s + box(*b)
    return s - service_hole(4.0, 6.0)


def rotor():
    r = ROTOR
    s = cyl((CX, CY, r["z0"]), (CX, CY, r["z1"]), 2 * r["r"])
    s = s + sector(7.8, 9.3, 40, 60, 20.0, r["z1"])                       # stop lug
    sx, sy = r["slot"]
    s = s - box(CX - sx / 2, CY - sy / 2, r["z0"] - 1, CX + sx / 2, CY + sy / 2, r["z1"] + 1)
    px, py = kit.bearing_xy(CX, CY, CRANK_R, 180)
    s = s - cyl((px, py, r["z0"] - 1), (px, py, PIN_Z[1]), PIN_D)         # crank pin, pressed
    dr = DETENT["y"] - CY
    for b in (0, 270):                                                     # dimples: seated at 0 and 90 deg
        x, y = kit.bearing_xy(CX, CY, dr, b)
        s = s - Pos(x, y, DETENT["z"]) * Sphere(DETENT["ball"] / 2 + 0.05)
    return s


def crank_pin():
    px, py = kit.bearing_xy(CX, CY, CRANK_R, 180)
    return cyl((px, py, PIN_Z[0]), (px, py, PIN_Z[1]), PIN_D)


def carrier():
    c, u = CARRIER, UPRIGHT
    px, _ = kit.bearing_xy(CX, CY, CRANK_R, 180)
    s = box(c["x0"], c["y0"], c["z0"], c["x1"], c["y1"], c["z1"])
    # yoke slot: the -X wall drives (0.05 running gap), 5.5 mm of lost motion on the +X side
    s = s - box(px - PIN_D / 2 - 0.05, 117.9, c["z0"] - 1, px + PIN_D / 2 + 5.75, 127.1, c["z1"] + 1)
    s = s + box(u["x0"], u["y0"], c["z1"] - 0.25, u["x1"], u["y1"], u["z1"])
    s = s - cyl((BOLT_X0, BY, BZ), (u["x1"] + 1, BY, BZ), BD)            # snap-in cradle (bolt glued)
    return s - service_pocket()


def service_pocket():
    """Slanted pocket (rest frame of the carrier) for the service rod: its -X wall is a ramp that moves the carrier
    5 mm toward -X while the rod rises SERVICE['rise'] mm above the carrier's underside."""
    sv, r, z0 = SERVICE, SERVICE["rod"] / 2, CARRIER["z0"]
    x0, x1, z1 = sv["x"] - r - 0.1, sv["x"] + 5.0 + r + 0.6, z0 + sv["rise"] + 0.4
    pts = [(x0, z0 - 1), (x1, z0 - 1), (x1, z1), (x0 + 5.0, z1), (x0 + 5.0, z0 + sv["rise"]), (x0, z0)]
    f = Face(Wire.make_polygon([(x, sv["y"] - 1.0, z) for x, z in pts], close=True))
    return extrude(f, amount=2.0, dir=(0, 1, 0))


def service_hole(z0=L.Z_SKIN - 0.5, z1=5.9):
    return cyl((SERVICE["x"], SERVICE["y"], z0), (SERVICE["x"], SERVICE["y"], z1), SERVICE["hole"])


def service_rod(h):
    """The service rod with its tip h mm above the carrier's rest underside (Z 6.0)."""
    return cyl((SERVICE["x"], SERVICE["y"], -10.0), (SERVICE["x"], SERVICE["y"], CARRIER["z0"] + h), SERVICE["rod"])


def service_bolt(h):
    return 5.0 * min(1.0, max(0.0, h / SERVICE["rise"]))


def bolt():
    s = cyl((BOLT_X0, BY, BZ), (BTIP, BY, BZ), BD)
    e = s.edges().filter_by_position(Axis.X, BTIP - 0.01, BTIP + 0.01)
    return chamfer(e, 0.5)


def guide():
    g = GUIDE
    s = box(g["x0"], g["y0"], g["z0"], g["x1"], g["y1"], Z_BRK)
    return s - box(g["x0"] - 1, BY - BD / 2 - 0.25, BZ - BD / 2 - 0.25, g["x1"] + 1, BY + BD / 2 + 0.25, Z_BRK + 1)


def _octagon(af, z0, z1, cx=CX, cy=CY):
    R = af / 2 / math.cos(math.radians(22.5))
    pts = [(cx + R * math.cos(math.radians(22.5 + 45 * k)), cy + R * math.sin(math.radians(22.5 + 45 * k))) for k in range(8)]
    return _poly_prism(pts, z0, z1)


def key():
    """The key, seated, at key_turn 0. Flat 4 mm (Y), printed flat; the outline carries every ward cut."""
    y0, y1 = CY - KEY_T / 2, CY + KEY_T / 2
    w = KEY_HALF_W
    s = box(CX - w, y0, KEY_LEG_Z1, CX + w, y1, KEY_GROOVE_Z[0])                 # band
    s = s + box(CX - KEY_GROOVE_U, y0, KEY_GROOVE_Z[0], CX + KEY_GROOVE_U, y1, KEY_GROOVE_Z[1])  # core
    s = s + box(CX - w, y0, KEY_GROOVE_Z[1], CX + w, y1, KEY_TOP_Z)             # drive (in the rotor)
    for sg in (-1, 1):                                                           # legs
        s = s + box(CX + sg * KEY_LEG_U, y0, KEY_Z0, CX + sg * w, y1, KEY_LEG_Z1)
    s = s + _octagon(KEY_T, KEY_TOP_Z - 0.6, BOW_C - 5.0)                       # shank, turns in the keyway
    bow = _star(CX, BOW_C, y0, BOW_R, 8.0, 4.5, KEY_T)
    bow = bow - cyl((CX, y0 - 1, BOW_C), (CX, y1 + 1, BOW_C), 4.0)
    return s + bow


def cap():
    z0, z1 = L.Z_FACE1 - 1.5, L.Z_FACE1
    s = cyl((CX, CY, z0), (CX, CY, z1), L.CAP_D) + cyl((PX, PY, z0), (PX, PY, z1), 5.2)
    s = s - cyl((PX, PY, z0 - 1), (PX, PY, z1 + 1), 2.4)                       # closed boss, bearing on the Ø2 pin
    s = s - _star(CX, CY, z1 - 0.4, 5.5, 4.0, 2.0, 1.0, axis="z", trunc=0.3, tip_w=0.8)  # engraved star
    return s


def cap_pin():
    return cyl((PX, PY, L.Z_FACE1 - 4.5), (PX, PY, L.Z_FACE1), 2.0)


# ----------------------------------------------------------------------------- module
def build() -> Module:
    hw = dict(color=C["steel"], material="steel", role="hardware", metal=True)
    ball_c = (CX, DETENT["y"], DETENT["z"])
    sp_end = (CX, 138.5, DETENT["z"])
    nodes = [
        Node("keylock_ball", None, "prismatic", axis=(0, 1, 0), var="keylock_ball"),
        Node("keylock_ball_spring", None, "stretch", origin=sp_end, axis=(0, 1, 0), var="keylock_ball",
             scale=(2.5 / 3.1 - 1) / 0.6, lo=0, hi=0.6),
        Node("keylock_bolt_spring", None, "stretch", origin=(46.0, 122.5, 7.6), axis=(1, 0, 0), var="bolt",
             scale=(6.0 / 11.0 - 1) / 5.0, lo=0, hi=5),
    ]
    parts = [
        Part("keylock_housing", housing(), color=C["petg"], name="Lock housing and wards", material="PETG",
             touches=("keylock_frame",)),
        Part("keylock_frame", frame(), color=C["petg"], name="Bolt carrier frame", material="PETG",
             touches=("keylock_housing",)),
        Part("keylock_rotor", rotor(), node="rotor", color=C["plaplus"], name="Lock rotor", material="PETG",
             touches=("keylock_crank_pin",)),
        Part("keylock_crank_pin", crank_pin(), node="rotor", name="Crank pin (Ø3 steel)", touches=("keylock_rotor",), **hw),
        Part("keylock_ball", Pos(*ball_c) * Sphere(DETENT["ball"] / 2), node="keylock_ball",
             name="Rotor detent ball (Ø3 steel)", **hw),
        Part("keylock_ball_spring", kit.spring((CX, DETENT["y"] + 1.5, DETENT["z"]), sp_end, od=2.6, wire=0.4, coils=5),
             node="keylock_ball_spring", color=C["steel"], material="steel spring", role="spring", metal=True,
             check=False, tol=0.2, ang=0.8, name="Detent spring"),
        Part("keylock_carrier", carrier(), node="bolt", color=C["petg"], name="Bolt carrier (scotch yoke)",
             material="PETG", touches=("keylock_bolt",)),
        Part("keylock_bolt", bolt(), node="bolt", name="Steel bolt (Ø3)", touches=("keylock_carrier",), **hw),
        Part("keylock_bolt_spring", kit.spring((46.0, 122.5, 7.6), (CARRIER["x0"], 122.5, 7.6), od=3.0, wire=0.5, coils=7),
             node="keylock_bolt_spring", color=C["steel"], material="steel spring", role="spring", metal=True,
             check=False, tol=0.2, ang=0.8, name="Bolt spring"),
        Part("keylock_guide", guide(), color=C["petg"], name="Bolt guide", material="PETG"),
        Part("keylock_key", key(), node="key_turn", color=C["bronze_lt"], name="Brass-coloured key",
             material="PETG, printed flat", visible_if={"var": "key_present", "eq": 1}),
        Part("keylock_cap", cap(), node="cap", color=C["gilt"], name="Star cap", material="PLA silk gold", metal=True),
        Part("keylock_cap_pin", cap_pin(), name="Star cap pivot pin (Ø2 steel)", **hw),
    ]
    poses = {}
    for t in (22.5, 45.0, 67.5):
        poses[f"p5_turn_{t:g}"] = {"cap": 150, "key_present": 1, "key_turn": t,
                                   "bolt": round(bolt_of(t), 4), "keylock_ball": round(ball_of(t), 4)}
    poses["p5_bolt_held"] = {"cap": 150, "key_present": 1, "key_turn": 0, "bolt": 3.0}
    poses["p5_key_lift"] = {"cap": 150, "key_present": 1, "key_lift": 20}
    poses["p5_cap_half"] = {"cap": 75}
    notes = [
        "FLAW: the bolt at Z 20 (top 21.5) leaves 0.3 mm under the bracket underside (21.8), too little for a closed "
        "bore in a guide or carrier. FIX: the guide is a U-channel whose lid is the bracket underside; its side walls "
        "take the slider's shove (along Y), and the carrier holds the bolt in a snap-in cradle (glued).",
        "FLAW: a flat 4 mm key with a rectangular shank cannot turn inside the 5 mm-wide keyway of the post and "
        "bracket. FIX: the key's shank is a 4 mm octagon (Ø4.33 across corners) from the bracket up; the 9.5 mm-wide "
        "bit lies wholly below the bracket, so it also shoulders under the bracket when turned (key out only at 0).",
        "FLAW: a 6 mm screwdriver turned 30 deg stays inside the 5 mm entry slot, so wards placed outside the slot "
        "cannot stop it. FIX: inner wards are arcs rising from the chamber floor inside the slot, and the key's bit is "
        "cut away from below (|u| < 3.5 mm) to pass over them; outer ward shelves stop wider blades.",
        "FLAW (fixed in layout): CAP_PIVOT at (CX + 6.5, CY) sat 1.5 mm from the keyway's end; layout moved it to "
        "(CX, CY + 6.5), so the cap now turns on a closed boss (Ø5.2, bore Ø2.4); at 150 deg the disc is 3.1 mm clear of the keyway and the "
        "boss, which stays at the pivot, 1.4 mm.",
        "DEVIATION: the bit is driven by the rotor slot directly above the ward chamber, and the crank pin reaches down "
        "through an arc slot in the chamber floor to the yoke under the lock; nothing of the drive sits in the key's path.",
        "DEVIATION: the yoke slot has 5.5 mm of lost motion on its +X side: the pin only pulls; the spring alone extends "
        "the bolt, so a bolt held back by the carriage never back-drives the rotor (pose p5_bolt_held).",
        "DEVIATION: extra variable keylock_ball (detent ball pushed back by the rotor rim) with relation "
        f"{BALL_REL}; it is 0 at key_turn 0 and 90.",
        "REQUEST: meridian — with the key turned back while the slider is away from 0 the bolt extends fully (tip X 103), "
        "so the keel needs ramped Y-ends (45 deg, at least 3.5 mm deep in X) that push the bolt back (tip chamfered "
        "0.5 mm) so it snaps into the Ø3.5 hole when the slider returns to 0.",
        "REQUEST: compass — keep Z 41.0..42.5 clear (dial's dished centre, post flange) where the star cap swings: the "
        "cap sweeps up to 19.1 mm from the compass centre (inside the Ø41 dish), within X 51.0..70.5, Y 118.5..143.7 about CAP_PIVOT (CX, CY + 6.5); post top flat at "
        "Z 41.0; Ø2 x 3 press-fit hole at CAP_PIVOT as in layout.",
        "REQUEST: compass — bracket underside flat over X 49..99.25, Y 111..140 (it is the lid of the bolt channel and "
        "of the rotor), with M2 screw holes at (51.3, 125), (59.6, 137.6), (68.4, 137.6) and two for the bolt guide "
        "at X 92; the 10 x 5 keyway runs through it at the compass centre.",
        "Service override (design rule 3): with the back skin unclipped, push a Ø1.5 mm steel rod (or a 1.5 mm "
        "hex key) up through the Ø2 hole in the tray floor at X 81.5, Y 120; its tip rides a ramp in the bolt carrier and withdraws the bolt 5 mm "
        "when it is 11.5 mm past the floor's outer face (Z 2.5), the bolt clearing the keel from 9 mm on, and it "
        "stops against the carrier at 11.9 mm, with or without the key; pull the rod out and the spring re-extends "
        "the bolt. The hole is returned as a tray_cut.",
        "The star cap is held down only by the closed leaf above it, as the face "
        "allows nothing above Z 42.5.",
        "Print orientations — housing floor-down (outer ward shelves stepped to 1.5 mm overhangs), rotor top-down, "
        "carrier on its plate, key flat, cap top-up; no supports.",
    ]
    return Module(name="keylock", parts=parts, nodes=nodes, poses=poses, notes=notes,
                  tray_cuts=[service_hole(L.Z_SKIN - 0.5, L.Z_FLOOR + 0.5)],
                  vars={"bolt": {"relation": BOLT_REL},
                        "keylock_ball": dict(lo=0, hi=DETENT["depth"], unit="mm", relation=BALL_REL,
                                             doc="rotor detent ball pushed back by the rotor rim (follows key_turn)")})


# ----------------------------------------------------------------------------- stand-ins and selftest
def _standins():
    kx0, kx1 = CX - L.KEYWAY[0] / 2, CX + L.KEYWAY[0] / 2
    ky0, ky1 = CY - L.KEYWAY[1] / 2, CY + L.KEYWAY[1] / 2
    keyway = box(kx0, ky0, 15.0, kx1, ky1, 50.0)
    post = cyl((CX, CY, L.BRACKET["z1"]), (CX, CY, 41.0), L.POST_D) + cyl((CX, CY, 39.5), (CX, CY, 41.0), L.POST_FLANGE_D)
    post = post - keyway - cyl((PX, PY, 38.0), (PX, PY, 41.5), 2.0)
    b = L.BRACKET
    bracket = box(b["x0"], b["y0"], b["z0"], b["x1"], b["y1"], b["z1"]) - keyway
    k = L.KEEL
    keel = box(k["x0"], 113.0, k["z0"], k["x1"], 127.0, k["z1"]) - cyl((k["x0"] - 1, BY, BZ), (k["x1"] + 1, BY, BZ), 3.5)
    return [Part("si_post", post), Part("si_bracket", bracket, touches=("keylock_housing", "keylock_guide")),
            Part("si_keel", keel, node="carriage")], keyway


def _state(t, **kw):
    s = {"cap": 150, "key_present": 1, "key_turn": t, "bolt": bolt_of(t), "keylock_ball": ball_of(t)}
    s.update(kw)
    return s


def selftest() -> list:
    m = build()
    nodes = kit.all_nodes([m])
    si, keyway = _standins()
    parts = m.parts + si
    P = {p.id: p for p in parts}
    res = []

    def hits(state, ps=None):
        return kit.interference(ps or parts, nodes, state)

    # 1. real key turns 0..90, bolt follows the relation, nothing interferes
    bad = {}
    for t in (0, 22.5, 45, 67.5, 90):
        h = hits(_state(t))
        if h:
            bad[t] = h
    res.append(("key turns 0..90 with bolt = " + BOLT_REL + ", no interference", not bad,
                f"clear at 0/22.5/45/67.5/90" if not bad else str(bad)[:400]))
    # the yoke really drives the bolt: 0.3 mm less withdrawal than the relation puts the slot wall into the pin
    pin, car = P["keylock_crank_pin"], P["keylock_carrier"]
    lag = [_vol(kit.posed(pin, nodes, _state(t)), kit.posed(car, nodes, _state(t, bolt=bolt_of(t) - 0.3)))
           for t in (22.5, 45, 67.5, 90)]
    res.append(("yoke drives the bolt (bolt 0.3 mm short of the relation collides pin/slot)", all(v > 0.5 for v in lag),
                "overlap mm3 at 22.5/45/67.5/90: " + ", ".join(f"{v:.2f}" for v in lag)))

    # 2. wrong objects: a plain 10 x 4 blade, a 6 x 1 screwdriver blade
    W = wards()
    ax = Axis((CX, CY, 0), (0, 0, -1))

    def first_hit(shape, stop=30.0):
        for t in np.arange(0.0, stop + 0.01, 2.5):
            v = _vol(shape.rotate(ax, float(t)), W)
            if v > 0.5:
                return float(t), v
        return None, 0.0

    blade_seated = box(CX - 5, CY - 2, KEY_Z0, CX + 5, CY + 2, 45.0)
    v_seat = _vol(blade_seated, W)
    blade = box(CX - 5, CY - 2, 13.55, CX + 5, CY + 2, 45.0)                 # resting on the inner wards
    t_b, v_b = first_hit(blade)
    res.append(("plain 10x4 blade is stopped by a ward before 30 deg", v_seat > 0.5 and t_b is not None and t_b < 30,
                f"cannot reach the key's depth (overlap {v_seat:.1f} mm3 with inner wards); resting on them it hits "
                f"the outer wards at {t_b} deg ({v_b:.1f} mm3)"))
    sd = box(CX - 3, CY - 0.5, FLOOR["z1"] + 0.05, CX + 3, CY + 0.5, 45.0)
    v0 = _vol(sd, W)
    t_s, v_s = first_hit(sd)
    res.append(("6 mm screwdriver blade is stopped by a ward before 30 deg", v0 < 0.01 and t_s is not None and t_s < 30,
                f"reaches the floor freely, hits the inner wards at {t_s} deg ({v_s:.1f} mm3)"))
    # also the real key against the same wards over its turn (cross-check)
    kp = P["keylock_key"]
    kv = max(_vol(kp.shape.rotate(ax, t), W) for t in (0, 22.5, 45, 67.5, 90))
    res.append(("real key passes the wards", kv < 0.01, f"max overlap {kv:.3f} mm3"))

    # 3. key removal
    lift_bad = {}
    for z in range(0, 41, 5):
        h = hits(_state(0, key_lift=z))
        if h:
            lift_bad[z] = h
    res.append(("key lifts out at key_turn 0 (0..40 mm)", not lift_bad, "clear every 5 mm" if not lift_bad else str(lift_bad)[:300]))
    h90 = [x for x in hits(_state(90, key_lift=5)) if "keylock_key" in (x["a"], x["b"])]
    res.append(("key cannot lift at key_turn 90 (5 mm)", bool(h90), str(h90)[:300]))

    # 4. bolt holds the slider
    bp, kl = P["keylock_bolt"], P["si_keel"]
    vy = [_vol(kit.posed(bp, nodes, {"bolt": 0}), kit.posed(kl, nodes, {"slider": d})) for d in (3.0, -3.0)]
    res.append(("bolt at 0 blocks the keel moved 3 mm along Y", all(v > 0.5 for v in vy),
                f"overlap {vy[0]:.2f} / {vy[1]:.2f} mm3 (+3 / -3 mm)"))
    free = []
    for d in np.arange(-36, 54.01, 3.0):
        st = {**_state(90), "slider": float(d)}
        free += [h for h in hits(st) if "si_keel" in (h["a"], h["b"])]
    res.append(("bolt at 5 frees the keel over -36..+54", not free, "clear every 3 mm" if not free else str(free)[:300]))
    v00 = _vol(kit.posed(bp, nodes, {"bolt": 0}), kit.posed(kl, nodes, {"slider": 0}))
    res.append(("bolt sits in the keel hole at slider 0, bolt 0", v00 < 0.01, f"overlap {v00:.3f} mm3"))

    # 5. star cap
    cp = P["keylock_cap"]
    kw_face = box(CX - 5, CY - 2.5, 41.0, CX + 5, CY + 2.5, 41.5)
    cov = _vol(kit.posed(cp, nodes, {"cap": 0}), kw_face)
    kw_full = box(CX - 5, CY - 2.5, 41.0, CX + 5, CY + 2.5, 42.5)
    unc = _vol(kit.posed(cp, nodes, {"cap": 150}), kw_full)
    gap = kit.posed(cp, nodes, {"cap": 150}).distance_to(kw_full)
    res.append(("cap covers the keyway at 0 and uncovers it at 150", abs(cov - 25.0) < 0.05 and unc < 1e-6,
                f"covered {cov:.2f} of 25 mm3 (lower 0.5 mm of the keyway mouth); open: overlap {unc:.4f}, "
                f"{gap:.2f} mm clear of the keyway"))
    sw_bad, zmax = [], 0.0
    for a in range(0, 151, 10):
        st = {"cap": a}
        sw_bad += hits(st, [cp, P["si_post"], P["keylock_cap_pin"]])
        zmax = max(zmax, kit.posed(cp, nodes, st).bounding_box().max.Z)
    res.append(("cap swings 0..150 clear of post, flange and pin, never above Z 42.5", not sw_bad and zmax <= 42.5 + 1e-6,
                f"max Z {zmax:.3f}" + ("" if not sw_bad else " " + str(sw_bad)[:300])))
    blocked = None
    for a in range(150, -1, -5):
        v = _vol(kit.posed(cp, nodes, {"cap": a}), kit.posed(kp, nodes, _state(0, cap=a)))
        if v > 0.5:
            blocked = (a, v); break
    res.append(("with the key seated the cap cannot swing back", blocked is not None,
                f"hits the key's neck at cap = {blocked[0]} deg ({blocked[1]:.1f} mm3)" if blocked else "never hits"))

    # 6. bolt under the bracket
    br = P["si_bracket"]
    vb = max(_vol(kit.posed(bp, nodes, {"bolt": b}), br.shape) for b in (0, 2.5, 5))
    zt = bp.shape.bounding_box().max.Z
    res.append(("bolt clears the bracket underside", vb < 1e-6 and zt < Z_BRK,
                f"bolt top Z {zt:.3f}, gap {Z_BRK - zt:.3f} mm, overlap {vb:.4f}"))
    # 8. service override: the rod rides the carrier's ramp and withdraws the bolt without the key
    rod_parts = [p for p in m.parts if p.check and p.node in ("fixed", "bolt")] + [P["si_keel"]]
    sbad = []
    for h in np.arange(0.0, SERVICE["rise"] + 0.01, 1.0):
        rod = Part("si_rod", service_rod(float(h)))
        sbad += kit.interference(rod_parts + [rod], nodes, {"bolt": service_bolt(float(h))})
    rod3 = Part("si_rod", service_rod(3.0))
    forced = kit.interference([P["keylock_carrier"], rod3], nodes, {"bolt": 0.0})
    keel_free = not kit.interference([P["keylock_bolt"], P["si_keel"]], nodes, {"bolt": service_bolt(SERVICE["rise"]), "slider": 20.0})
    res.append(("service rod through the tray floor withdraws the bolt 5 mm, no key", not sbad and bool(forced) and keel_free,
                f"rod tip 0..{SERVICE['rise']:g} mm above the carrier underside with bolt = 5*h/{SERVICE['rise']:g}: "
                + ("clear" if not sbad else str(sbad)[:300])
                + f"; a carrier that did not move would overlap the rod {forced[0]['overlap_mm3'] if forced else 0} mm3"
                + f"; keel free at slider +20: {keel_free}"))
    # 7. detent: ball seated at 0 and 90, pushed back between
    bl, ro = P["keylock_ball"], P["keylock_rotor"]
    seat = [_vol(kit.posed(bl, nodes, {"key_turn": t}), kit.posed(ro, nodes, {"key_turn": t})) for t in (0, 90)]
    mid = _vol(kit.posed(bl, nodes, {"key_turn": 45}), kit.posed(ro, nodes, {"key_turn": 45}))
    res.append(("detent ball seats at 0 and 90, must ride out between", max(seat) < 0.01 and mid > 0.5,
                f"seated overlap {seat[0]:.3f}/{seat[1]:.3f}; at 45 deg unretracted ball overlaps rim {mid:.2f} mm3"))
    return res


if __name__ == "__main__":
    for n, ok, d in selftest():
        print("PASS" if ok else "FAIL", n, "-", d)
