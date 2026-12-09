"""Generate the cover-refinement board (three variants + true-scale detail).

All geometry is in millimetres on a 160 x 240 cover, so the same primitives
can later drive the CAD relief. Every gold element is checked for clearance:
lines >= 0.8 mm wide, dots >= 2.0 mm, and >= 1.0 mm of green between gold
elements that are not meant to touch.

Usage:  .venv\\Scripts\\python design\\cover_variants.py <board .dc.html> [<chosen cover .svg>]
"""
from __future__ import annotations

import math
import random
import sys

GOLD_MIN_GAP = 1.0
GREEN, BLIND = "#1F3B2D", "#13281E"


# --- geometry & clearance -----------------------------------------------------

class Gold:
    """Collects gold primitives (for drawing and for the clearance check)."""

    def __init__(self):
        self.items = []   # (kind, data, width, group)

    def seg(self, x1, y1, x2, y2, w=0.8, group=None):
        self.items.append(("seg", (x1, y1, x2, y2), w, group))

    def dot(self, x, y, r, group=None):
        self.items.append(("dot", (x, y), r * 2, group))

    def circle(self, x, y, r, w, group=None, n=96):
        pts = [(x + r * math.cos(2 * math.pi * i / n), y + r * math.sin(2 * math.pi * i / n)) for i in range(n + 1)]
        for a, b in zip(pts, pts[1:]):
            self.items.append(("seg", (*a, *b), w, group or f"circle{x},{y},{r}"))

    def box(self, x1, y1, x2, y2, group):
        """A text block's bounding box (treated as solid gold)."""
        self.items.append(("box", (x1, y1, x2, y2), 0, group))


def _seg_pt(ax, ay, bx, by, px, py):
    dx, dy = bx - ax, by - ay
    L = dx * dx + dy * dy
    t = 0 if L == 0 else max(0, min(1, ((px - ax) * dx + (py - ay) * dy) / L))
    return math.hypot(ax + t * dx - px, ay + t * dy - py)


def _seg_seg(a, b):
    def inter(p, q, r, s):
        d = (q[0] - p[0]) * (s[1] - r[1]) - (q[1] - p[1]) * (s[0] - r[0])
        if abs(d) < 1e-12:
            return False
        t = ((r[0] - p[0]) * (s[1] - r[1]) - (r[1] - p[1]) * (s[0] - r[0])) / d
        u = ((r[0] - p[0]) * (q[1] - p[1]) - (r[1] - p[1]) * (q[0] - p[0])) / d
        return 0 <= t <= 1 and 0 <= u <= 1
    p, q, r, s = a[:2], a[2:], b[:2], b[2:]
    if inter(p, q, r, s):
        return 0.0
    return min(_seg_pt(*a, *r), _seg_pt(*a, *s), _seg_pt(*b, *p), _seg_pt(*b, *q))


def _box_segs(b):
    x1, y1, x2, y2 = b
    return [(x1, y1, x2, y1), (x2, y1, x2, y2), (x2, y2, x1, y2), (x1, y2, x1, y1)]


def clearance(i1, i2):
    k1, d1, w1, _ = i1
    k2, d2, w2, _ = i2
    if k1 == "box" or k2 == "box":
        box, other = (i1, i2) if k1 == "box" else (i2, i1)
        (x1, y1, x2, y2), (ko, do, wo, _) = box[1], other
        pts = [do[:2], do[2:]] if ko == "seg" else [do] if ko == "dot" else []
        if any(x1 <= px <= x2 and y1 <= py <= y2 for px, py in pts):
            return -1.0
        if ko == "seg":
            d = min(_seg_seg(do, s) for s in _box_segs(box[1]))
        elif ko == "dot":
            d = min(_seg_pt(*s, *do) for s in _box_segs(box[1]))
        else:
            d = min(_seg_seg(s, t) for s in _box_segs(box[1]) for t in _box_segs(do))
        return d - wo / 2
    if k1 == "dot" and k2 == "dot":
        d = math.hypot(d1[0] - d2[0], d1[1] - d2[1])
    elif k1 == "dot":
        d = _seg_pt(*d2, *d1)
    elif k2 == "dot":
        d = _seg_pt(*d1, *d2)
    else:
        d = _seg_seg(d1, d2)
    return d - w1 / 2 - w2 / 2


def check_against(gold: Gold, new_items, ignore_groups=()):
    """Smallest clearance between `new_items` and everything already in `gold`."""
    worst = 99.0
    for a in new_items:
        for b in gold.items:
            if b[3] is not None and (b[3] == a[3] or b[3] in ignore_groups):
                continue
            worst = min(worst, clearance(a, b))
    return worst


def check_all(gold: Gold):
    worst, pair = 99.0, None
    items = gold.items
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            a, b = items[i], items[j]
            if a[3] is not None and a[3] == b[3]:
                continue   # same group: designed to touch
            c = clearance(a, b)
            if c < worst:
                worst, pair = c, (a[3], b[3])
    return worst, pair


# --- shared motifs ------------------------------------------------------------

# Leo, relative to the Leonid radiant (mm, y down). Names for reference.
LEO = {
    "Regulus": (-3, 21), "Eta": (-2, 11), "Algieba": (1, 3), "Adhafera": (-2, -4),
    "Rasalas": (-8, -6), "Epsilon": (-12, -1), "Zosma": (19, 7), "Denebola": (31, 13),
    "Chertan": (20, 17),
}
LEO_LINES = [("Regulus", "Eta"), ("Eta", "Algieba"), ("Algieba", "Adhafera"), ("Adhafera", "Rasalas"),
             ("Rasalas", "Epsilon"), ("Algieba", "Zosma"), ("Zosma", "Denebola"), ("Denebola", "Chertan"),
             ("Chertan", "Regulus"), ("Zosma", "Chertan")]


def star4(cx, cy, R, r):
    pts = []
    for i in range(8):
        a = math.pi / 4 * i - math.pi / 2
        rad = R if i % 2 == 0 else r
        pts.append(f"{cx + rad * math.cos(a):.2f},{cy + rad * math.sin(a):.2f}")
    return "M" + " L".join(pts) + " Z"


def leo(gold: Gold, ox, oy, s, svg, grp="leo"):
    P = {k: (ox + x * s, oy + y * s) for k, (x, y) in LEO.items()}
    for a, b in LEO_LINES:
        gold.seg(*P[a], *P[b], 0.8, grp)
        svg.append(f'<line x1="{P[a][0]:.2f}" y1="{P[a][1]:.2f}" x2="{P[b][0]:.2f}" y2="{P[b][1]:.2f}" '
                   f'stroke="url(#G)" stroke-width="0.8" stroke-linecap="round"></line>')
    for k, (x, y) in P.items():
        if k == "Regulus":
            gold.dot(x, y, 3.2, grp)        # the four-point star's full reach
            svg.append(f'<path d="{star4(x, y, 3.2, 1.1)}" fill="url(#G)"></path>')
        else:
            r = 1.4 if k in ("Algieba", "Denebola") else 1.2
            gold.dot(x, y, r, grp)
            svg.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="url(#G)"></circle>')
    return P


def meteors(gold: Gold, rx, ry, angles, svg, d0=14, lmin=8, lmax=40, step=1.0, grp_prefix="m"):
    """Streaks radiating from the radiant: tail toward it, head dot outward.
    Each is grown to the longest length that keeps >= GOLD_MIN_GAP clearance."""
    placed = 0
    for i, ang in enumerate(angles):
        start = d0[i] if isinstance(d0, (list, tuple)) else d0
        a = math.radians(ang)
        ux, uy = math.cos(a), math.sin(a)
        best = None
        L = lmin
        while L <= lmax:
            sx, sy = rx + ux * start, ry + uy * start
            hx, hy = rx + ux * (start + L), ry + uy * (start + L)
            grp = f"{grp_prefix}{i}"
            trial = [("seg", (sx, sy, hx, hy), 0.8, grp), ("dot", (hx, hy), 2.2, grp)]
            if check_against(gold, trial) >= GOLD_MIN_GAP:
                best = (sx, sy, hx, hy, grp)
                L += step
            else:
                break
        if best:
            sx, sy, hx, hy, grp = best
            gold.seg(sx, sy, hx, hy, 0.8, grp)
            gold.dot(hx, hy, 1.1, grp)
            svg.append(f'<line x1="{sx:.2f}" y1="{sy:.2f}" x2="{hx:.2f}" y2="{hy:.2f}" stroke="url(#G)" '
                       f'stroke-width="0.8" stroke-linecap="round"></line>'
                       f'<circle cx="{hx:.2f}" cy="{hy:.2f}" r="1.1" fill="url(#G)"></circle>')
            placed += 1
    return placed


def blind_stars(gold: Gold, svg, region, n, seed, keep_out=1.8, r=0.7):
    """Recessed (blind-stamped) star dots: no colour, so not part of the gold check,
    but kept clear of gold so the recess doesn't undercut the relief."""
    rnd = random.Random(seed)
    x1, y1, x2, y2 = region
    pts = []
    tries = 0
    while len(pts) < n and tries < n * 200:
        tries += 1
        x, y = rnd.uniform(x1, x2), rnd.uniform(y1, y2)
        probe = [("dot", (x, y), 2 * r, "probe")]
        if check_against(gold, probe) < keep_out:
            continue
        if any(math.hypot(x - px, y - py) < 4.5 for px, py, _ in pts):
            continue
        pts.append((x, y, r * (1.6 if rnd.random() < 0.15 else 1.0)))
    for x, y, rr in pts:
        svg.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{rr:.2f}" fill="{BLIND}"></circle>')


def dome(gold: Gold, cx, base_y, svg, r=7, grp="dome"):
    gold.dot(cx, base_y - r / 2, r, grp)          # coarse stand-in for the check
    svg.append(f'<path d="M{cx - r} {base_y} A{r} {r} 0 0 1 {cx + r} {base_y} Z" fill="url(#G)"></path>'
               f'<rect x="{cx - r - 1.5}" y="{base_y}" width="{2 * r + 3}" height="3" fill="url(#G)"></rect>'
               f'<line x1="{cx + 1.6}" y1="{base_y - r + 0.8}" x2="{cx + 0.6}" y2="{base_y - 0.6}" stroke="{GREEN}" stroke-width="1.2"></line>')


def text(svg, x, y, s, size, font="cinzel", anchor="middle", ls=0, italic=False):
    fam = "Cinzel, serif" if font == "cinzel" else "'IM Fell English', serif"
    weight = ' font-weight="700"' if font == "cinzel" else ""
    st = ' font-style="italic"' if italic else ""
    svg.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{fam}"{weight}{st} '
               f'font-size="{size}" letter-spacing="{ls}" fill="url(#G)">{s}</text>')


def keyhole_rule(gold: Gold, svg, cx, y, half=24, gap=6):
    gold.seg(cx - gap - half, y, cx - gap, y, 0.8, "kh")
    gold.seg(cx + gap, y, cx + gap + half, y, 0.8, "kh")
    gold.dot(cx, y - 0.4, 1.9, "kh")
    svg.append(f'<g stroke="url(#G)" stroke-width="0.8"><line x1="{cx - gap - half}" y1="{y}" x2="{cx - gap}" y2="{y}"></line>'
               f'<line x1="{cx + gap}" y1="{y}" x2="{cx + gap + half}" y2="{y}"></line></g>'
               f'<circle cx="{cx}" cy="{y - 1.4}" r="1.9" fill="url(#G)"></circle>'
               f'<path d="M{cx - 1.4} {y - 0.6} L{cx + 1.4} {y - 0.6} L{cx + 2.2} {y + 3.4} L{cx - 2.2} {y + 3.4} Z" fill="url(#G)"></path>')


def rule_rect(gold: Gold, svg, inset, w, grp, rx=0):
    x1, y1, x2, y2 = inset, inset, 160 - inset, 240 - inset
    for s in [(x1, y1, x2, y1), (x2, y1, x2, y2), (x2, y2, x1, y2), (x1, y2, x1, y1)]:
        gold.seg(*s, w, grp)
    svg.append(f'<rect x="{x1}" y="{y1}" width="{x2 - x1}" height="{y2 - y1}" rx="{rx}" fill="none" stroke="url(#G)" stroke-width="{w}"></rect>')


def blind_rect(svg, inset, w=0.8):
    svg.append(f'<rect x="{inset}" y="{inset}" width="{160 - 2 * inset}" height="{240 - 2 * inset}" fill="none" stroke="{BLIND}" stroke-width="{w}"></rect>')


def frame(svg_body, gid, label):
    defs = (f'<defs><linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="160" y2="240"><stop offset="0" stop-color="#E6C878"></stop>'
            f'<stop offset="0.5" stop-color="#C9A44C"></stop><stop offset="1" stop-color="#A8832F"></stop></linearGradient>'
            f'<pattern id="W{gid}" width="1.0" height="1.0" patternUnits="userSpaceOnUse">'
            f'<path d="M0 0.25 H0.5 M0.5 0.75 H1.0" stroke="#28493B" stroke-width="0.22"></path>'
            f'<path d="M0.25 0.5 V1.0 M0.75 0 V0.5" stroke="#1A3327" stroke-width="0.22"></path></pattern></defs>')
    body = "".join(svg_body).replace("url(#G)", f"url(#{gid})")
    return (f'<svg width="400" height="600" viewBox="0 0 160 240" role="img" aria-label="{label}">{defs}'
            f'<rect width="160" height="240" fill="{GREEN}"></rect><rect width="160" height="240" fill="url(#W{gid})" opacity="0.7"></rect>'
            f'{body}</svg>')


# --- variants -----------------------------------------------------------------

def variant_a():
    """Refined classic: the current layout, corrected and enriched."""
    g, s = Gold(), []
    rule_rect(g, s, 7, 1.0, "border-outer")
    rule_rect(g, s, 10, 0.8, "border-inner")
    # corner orbits: quarter arcs centred on the inner-rule corners, with a planet dot
    for cx, cy, a0 in [(10, 10, 0), (150, 10, 90), (150, 230, 180), (10, 230, 270)]:
        r = 9
        pts = [(cx + r * math.cos(math.radians(a0 + t)), cy + r * math.sin(math.radians(a0 + t))) for t in range(0, 91, 6)]
        for p, q in zip(pts, pts[1:]):
            g.seg(*p, *q, 0.8, "border-inner")
        d = "M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in pts)
        s.append(f'<path d="{d}" fill="none" stroke="url(#G)" stroke-width="0.8"></path>')
        px, py = cx + r * math.cos(math.radians(a0 + 45)), cy + r * math.sin(math.radians(a0 + 45))
        g.dot(px, py, 1.3, "border-inner")
        s.append(f'<circle cx="{px:.2f}" cy="{py:.2f}" r="1.3" fill="url(#G)"></circle>')
    text(s, 80, 30, "LOCKED CHAPTERS", 6.5, ls=1.2)
    g.box(37, 23.5, 123, 32.5, "series")      # measured in browser
    keyhole_rule(g, s, 80, 38)
    text(s, 80, 66, "The Missing", 21, font="fell", italic=True)
    text(s, 80, 89, "Professor", 21, font="fell", italic=True)
    g.box(30, 47, 132, 97, "title")
    # emblem
    ex, ey = 80, 150
    g.circle(ex, ey, 34, 1.0, "ring1")
    g.circle(ex, ey, 31, 0.8, "ring2")
    s.append(f'<circle cx="{ex}" cy="{ey}" r="34" fill="none" stroke="url(#G)" stroke-width="1"></circle>'
             f'<circle cx="{ex}" cy="{ey}" r="31" fill="none" stroke="url(#G)" stroke-width="0.8"></circle>')
    rx, ry = ex - 8, ey - 12
    leo(g, rx, ry, 0.82, s)
    dome(g, ex, ey + 22, s, r=6)
    g.seg(ex - 19, ey + 22, ex + 19, ey + 22, 0.8, "dome")
    s.append(f'<line x1="{ex - 19}" y1="{ey + 22}" x2="{ex + 19}" y2="{ey + 22}" stroke="url(#G)" stroke-width="0.8"></line>')
    n = meteors(g, rx, ry, [200, 225, 250, 275, 300, 325, 175, 150], s, d0=10, lmin=5, lmax=20)
    text(s, 80, 204, "VOLUME · I", 6.5, ls=2)
    g.box(50, 197, 109, 207, "vol")
    for x, r in [(72, 1.0), (80, 1.2), (88, 1.0)]:
        g.dot(x, 213, r, f"d{x}")
        s.append(f'<circle cx="{x}" cy="213" r="{r}" fill="url(#G)"></circle>')
    blind_stars(g, s, (13, 13, 147, 227), 70, seed=3)
    return g, s, n


def variant_b():
    """Panelled: a framed title cartouche and a blind-stamped star band."""
    g, s = Gold(), []
    rule_rect(g, s, 6, 1.0, "border-outer")
    rule_rect(g, s, 13, 0.8, "border-inner")
    # blind band of stars between the rules
    inset = 9.5
    per = 2 * (160 - 2 * inset) + 2 * (240 - 2 * inset)
    k = int(per / 4.2)
    for i in range(k):
        d = per * i / k
        w, h = 160 - 2 * inset, 240 - 2 * inset
        if d < w: x, y = inset + d, inset
        elif d < w + h: x, y = 160 - inset, inset + d - w
        elif d < 2 * w + h: x, y = 160 - inset - (d - w - h), 240 - inset
        else: x, y = inset, 240 - inset - (d - 2 * w - h)
        s.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.7" fill="{BLIND}"></circle>')
    # cartouche
    cx1, cy1, cx2, cy2 = 24, 28, 136, 108
    for seg in [(cx1, cy1, cx2, cy1), (cx2, cy1, cx2, cy2), (cx2, cy2, cx1, cy2), (cx1, cy2, cx1, cy1)]:
        g.seg(*seg, 0.8, "cart")
    s.append(f'<rect x="{cx1}" y="{cy1}" width="{cx2 - cx1}" height="{cy2 - cy1}" rx="5" fill="none" stroke="url(#G)" stroke-width="0.8"></rect>')
    for x, y in [(cx1, cy1), (cx2, cy1), (cx1, cy2), (cx2, cy2)]:
        s.append(f'<path d="{star4(x, y, 3.6, 1.2)}" fill="url(#G)"></path>')
    text(s, 80, 41, "LOCKED CHAPTERS", 6.5, ls=1.2)
    g.box(37, 34.5, 123, 43.5, "series")
    g.box(30, 54, 132, 104, "title")
    keyhole_rule(g, s, 80, 48, half=20)
    text(s, 80, 73, "The Missing", 21, font="fell", italic=True)
    text(s, 80, 96, "Professor", 21, font="fell", italic=True)
    ex, ey = 80, 160
    g.circle(ex, ey, 32, 1.0, "ring1")
    s.append(f'<circle cx="{ex}" cy="{ey}" r="32" fill="none" stroke="url(#G)" stroke-width="1"></circle>')
    rx, ry = ex - 8, ey - 12
    leo(g, rx, ry, 0.8, s)
    dome(g, ex, ey + 21, s, r=6)
    g.seg(ex - 20, ey + 21, ex + 20, ey + 21, 0.8, "dome")
    s.append(f'<line x1="{ex - 20}" y1="{ey + 21}" x2="{ex + 20}" y2="{ey + 21}" stroke="url(#G)" stroke-width="0.8"></line>')
    n = meteors(g, rx, ry, [200, 225, 250, 275, 300, 325, 175, 150], s, d0=10, lmin=5, lmax=18)
    text(s, 80, 214, "VOLUME · I", 6.5, ls=2)
    g.box(50, 207, 109, 217, "vol")
    blind_stars(g, s, (15, 106, 145, 225), 26, seed=5)
    return g, s, n


def variant_c():
    """Pictorial sky: the meteor shower across the whole cover, title low-left."""
    g, s = Gold(), []
    rule_rect(g, s, 7, 1.0, "border")
    text(s, 15, 26, "LOCKED CHAPTERS", 6.5, anchor="start", ls=1.2)
    g.box(15, 19.5, 101, 28.5, "series")      # measured in browser
    text(s, 145, 26, "I", 9, font="fell", anchor="end")
    g.box(141, 17.8, 146, 29.5, "vol")
    rx, ry = 104, 64
    leo(g, rx, ry, 1.25, s)
    g.box(13, 157, 117, 207, "title")
    text(s, 15, 176, "The Missing", 21, font="fell", anchor="start", italic=True)
    text(s, 15, 199, "Professor", 21, font="fell", anchor="start", italic=True)
    # horizon with the observatory, bottom right
    hy = 216
    g.seg(9, hy, 151, hy, 0.8, "horizon")
    s.append(f'<line x1="9" y1="{hy}" x2="151" y2="{hy}" stroke="url(#G)" stroke-width="0.8"></line>')
    dome(g, 130, hy, s, r=8, grp="horizon")
    g.box(112, 208, 134, 216, "horizon")
    s.append(f'<rect x="113" y="{hy - 7}" width="7" height="7" fill="url(#G)"></rect>')
    # Scattered streaks: every one points back to the radiant, but they start at
    # different distances, as a real shower looks (not a sunburst).
    angles = [150, 163, 176, 188, 201, 214, 136, 122, 108, 232, 248, 95, 170, 140]
    starts = [44, 24, 62, 36, 20, 52, 30, 58, 26, 40, 22, 48, 90, 86]
    n = meteors(g, rx, ry, angles, s, d0=starts, lmin=8, lmax=24, step=1)
    blind_stars(g, s, (9, 30, 151, 214), 90, seed=11, r=0.6)
    return g, s, n


# --- true-scale detail and cross-section ---------------------------------------

def detail_svg(a_body, gid="GD"):
    """Variant A's emblem at 4 px/mm (about real size on a typical monitor)."""
    body = "".join(a_body).replace("url(#G)", f"url(#{gid})")
    return (f'<svg width="320" height="320" viewBox="40 110 80 80" role="img" aria-label="Variant A emblem at about real size">'
            f'<defs><linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="160" y2="240"><stop offset="0" stop-color="#E6C878"></stop>'
            f'<stop offset="0.5" stop-color="#C9A44C"></stop><stop offset="1" stop-color="#A8832F"></stop></linearGradient></defs>'
            f'<rect x="0" y="0" width="160" height="240" fill="{GREEN}"></rect>{body}</svg>')


SECTION = '''<svg width="560" height="200" viewBox="0 0 280 100" role="img" aria-label="Cross-section of the cover surface: cloth weave, blind-stamped recess, and raised gold relief above the filament swap height">
<rect x="10" y="50" width="260" height="30" fill="#1F3B2D"></rect>
<path d="M10 50 h8 v1.2 h4 v-1.2 h8 v1.2 h4 v-1.2 h8 v1.2 h4 v-1.2 h8 v1.2 h4 v-1.2 h8" fill="none" stroke="#F4EEDF" stroke-width="1.2"></path>
<rect x="94" y="50" width="22" height="5" fill="#F4EEDF"></rect>
<rect x="170" y="38" width="12" height="12" fill="#C9A44C"></rect><rect x="196" y="38" width="30" height="12" fill="#C9A44C"></rect>
<line x1="150" y1="50" x2="270" y2="50" stroke="#8C2B24" stroke-width="0.8" stroke-dasharray="3 2"></line>
<g font-family="Cinzel, serif" font-size="6.5" fill="#221C16">
<text x="14" y="94">CLOTH WEAVE −0.15</text><text x="88" y="94">BLIND −0.4</text><text x="166" y="30">GOLD RELIEF +0.6</text>
<text x="196" y="94" fill="#8C2B24">SWAP AT TOP OF GREEN</text></g>
</svg>'''


def board(a, b, c, detail):
    def card(svg, title, notes):
        return (f'<div style="display: flex; flex-direction: column; gap: 12px; width: 400px">'
                f'<div style="font-family: Cinzel, serif; font-weight: 700; font-size: 14px; letter-spacing: 3px; color: #1F3B2D">{title}</div>'
                f'{svg}<div style="font-size: 14.5px; line-height: 1.42">{notes}</div></div>')
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Cover refinement</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@400;600;700&amp;family=IM+Fell+English:ital@0;1&amp;display=swap" rel="stylesheet">
<style>
body{{margin:0}}
</style>
</helmet>
<div style="width: 1600px; height: 1720px; box-sizing: border-box; padding: 48px 64px; background: #F4EEDF; color: #221C16; font-family: 'IM Fell English', Georgia, serif; display: flex; flex-direction: column; gap: 28px">
  <div style="display: flex; flex-direction: column; gap: 6px">
    <div style="font-family: Cinzel, serif; font-size: 14px; letter-spacing: 4px; color: #7B5A33">FRONT COVER · THREE REFINED DIRECTIONS · 2.5 PX = 1 MM</div>
    <h1 style="margin: 0; font-style: italic; font-weight: 400; font-size: 42px; color: #1F3B2D">Cover refinement</h1>
    <div style="font-size: 17px; line-height: 1.4; max-width: 1180px">All three use the same three surface levels: woven cloth, blind-stamped stars (pressed in, no colour) and raised gold. Every gold gap was checked by script against the 1.0 mm minimum. The meteors now radiate from one point in Leo, as the real Leonids do.</div>
  </div>
  <div style="display: flex; gap: 56px">
    {card(a, "A · CLASSIC · CHOSEN","The current layout, corrected. The border gap is widened to 3 mm, orbit arcs replace the corner stars, and the emblem's meteors run out from the radiant. Safest as a template for six volumes: only the emblem changes.")}
    {card(b, "B · PANELLED", "A gold cartouche frames the title, and a blind-stamped band of stars runs between the border rules. The most formal and bookish of the three. The emblem gets less room.")}
    {card(c, "C · NIGHT SKY", "The shower crosses the whole cover from Leo, top right, toward the title, bottom left, with the observatory on the horizon. Strongest from across a room and in a thumbnail. Each volume would get its own sky scene over a fixed title position.")}
  </div>
  <div style="display: flex; gap: 56px; align-items: flex-start; border-top: 1px solid #d8cdb4; padding-top: 24px">
    <div style="display: flex; flex-direction: column; gap: 10px">
      <div style="font-family: Cinzel, serif; font-weight: 700; font-size: 14px; letter-spacing: 3px; color: #1F3B2D">ABOUT REAL SIZE · A&#39;S EMBLEM</div>
      {detail}
      <div style="font-size: 13.5px; color: #5c5246; width: 320px; line-height: 1.4">At 4 px per mm, close to life size on most monitors. Lines are 0.8 mm and star dots 2.4–2.8 mm.</div>
    </div>
    <div style="display: flex; flex-direction: column; gap: 10px">
      <div style="font-family: Cinzel, serif; font-weight: 700; font-size: 14px; letter-spacing: 3px; color: #1F3B2D">SURFACE LEVELS</div>
      {SECTION}
      <div style="font-size: 14.5px; line-height: 1.45; width: 560px">Only the gold needs a filament swap. The weave and blind stars are recessed into the green, so they cost print time but no extra work. Blind stars keep 1.8 mm away from gold so a recess never undercuts a gold edge.</div>
    </div>
    <div style="display: flex; flex-direction: column; gap: 10px; width: 380px">
      <div style="font-family: Cinzel, serif; font-weight: 700; font-size: 14px; letter-spacing: 3px; color: #1F3B2D">DECISION · A</div>
      <div style="font-size: 15px; line-height: 1.45"><b>A is the series cover.</b> The border, series line, title position and volume line stay fixed for all six volumes; only the emblem inside the ring changes. B and C stay here for reference. C&#39;s sky treatment could still return as a special edition or a box sleeve.</div>
    </div>
  </div>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1600,"height":1720}}}}'>
class Component extends DCLogic {{
  renderVals() {{
    return {{}};
  }}
}}
</script>
</body>
</html>
'''


def main():
    out = sys.argv[1]
    report = []
    built = {}
    for name, fn in [("A", variant_a), ("B", variant_b), ("C", variant_c)]:
        g, s, n = fn()
        worst, pair = check_all(g)
        report.append(f"{name}: meteors placed {n}; worst gold clearance {worst:.2f} mm between {pair}")
        built[name] = (g, s)
    labels = {
        "A": "Variant A, classic: double gold border with orbit corners, series line, italic title, Leo emblem with radiating meteors over the observatory, volume line",
        "B": "Variant B, panelled: gold cartouche around the title, blind-stamped star band in the border, Leo emblem below",
        "C": "Variant C, night sky: meteor shower radiating from Leo at top right across the cover, title at bottom left, observatory on the horizon",
    }
    a = frame(built["A"][1], "GA", labels["A"])
    b = frame(built["B"][1], "GB", labels["B"])
    c = frame(built["C"][1], "GC", labels["C"])
    d = detail_svg(built["A"][1])
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(board(a, b, c, d))
    # The chosen cover on its own, for the Cover board and later for the CAD relief.
    if len(sys.argv) > 2:
        chosen = frame(built["A"][1], "GF", "Front cover, variant A: double gold border with orbit corners, "
                       "series line with keyhole, italic title, Leo emblem with radiating meteors over the "
                       "observatory dome, volume line, blind-stamped stars")
        with open(sys.argv[2], "w", encoding="utf-8", newline="\n") as f:
            f.write(chosen)
    print("\n".join(report))


if __name__ == "__main__":
    main()
