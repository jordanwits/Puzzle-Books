"""Shared types and tools for the 3D book model: parts, kinematic nodes, posing, checks, export.

Every module (shell, leaf, compass, ...) exposes   build() -> Module   and nothing else is required.
Run   .venv/Scripts/python cad/book/check.py <module>   to check and preview a module.
"""
from __future__ import annotations

import base64
import itertools
import json
import math
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
from build123d import Axis, Box, Cylinder, Helix, Circle, BuildPart, BuildSketch, BuildLine, Plane, Pos, Rot, sweep

import layout as L

OUT = Path(__file__).resolve().parents[1] / "out" / "book"
WEB = Path(__file__).resolve().parents[2] / "design" / "demo3d" / "data"


# ----------------------------------------------------------------------------- data types
@dataclass
class Node:
    """A kinematic node. Motion is defined in the REST frame (world coordinates, all vars = 0).

    kind:
      fixed      never moves
      revolute   rotates `scale * value` degrees about `axis` through `origin` (right-hand rule)
      prismatic  translates `scale * value` mm along `axis`
      stretch    scales along `axis` about `origin` by (1 + scale * clamp(value, lo, hi)); for springs.
                 Ignored by the collision checks.
    """
    id: str
    parent: str | None = None
    kind: str = "fixed"
    origin: tuple = (0.0, 0.0, 0.0)
    axis: tuple = (0.0, 0.0, 1.0)
    var: str | None = None
    scale: float = 1.0
    lo: float | None = None      # stretch only
    hi: float | None = None


@dataclass
class Part:
    id: str                      # unique, snake_case, prefixed by the module: "compass_wheel1"
    shape: object                # build123d solid/compound in WORLD coordinates, REST pose
    node: str = "fixed"          # kinematic node it rides on
    color: str = "#888888"       # use layout.C[...]
    name: str = ""               # human name for the viewer's part list
    material: str = ""           # e.g. "PLA matte, parchment", "PETG", "steel", "N52 magnet", "paper"
    role: str = "printed"        # printed | hardware | spring | paper | object
    metal: bool = False          # viewer shading hint (steel, magnets, silk bronze/gold)
    visible_if: dict | None = None   # e.g. {"var": "key_present", "eq": 1}; also skipped by checks when false
    tol: float = 0.08            # tessellation: linear deflection (mm)
    ang: float = 0.35            # tessellation: angular deflection (rad)
    check: bool = True           # include in collision checks (set False for springs and paper)
    touches: tuple = ()          # ids of parts this one is press-fitted or glued into (overlap there is allowed)


@dataclass
class Label:
    """Text drawn by the viewer as a decal. Modelled lettering is not needed anywhere."""
    id: str
    text: str
    pos: tuple                   # centre, world rest coords
    normal: tuple                # facing direction
    up: tuple                    # direction of the top of the text
    size: float                  # cap height, mm
    node: str = "fixed"
    color: str = "#2E2318"
    font: str = "serif"          # serif | caps | hand


@dataclass
class Module:
    name: str
    parts: list = field(default_factory=list)
    nodes: list = field(default_factory=list)       # extra Nodes this module defines
    face_cuts: list = field(default_factory=list)   # solids to subtract from the face plate (world coords)
    tray_cuts: list = field(default_factory=list)   # solids to subtract from the tray
    labels: list = field(default_factory=list)
    vars: dict = field(default_factory=dict)        # overrides/additions to layout.VARS, e.g. {"lever": {"hi": 9.5}}
    poses: dict = field(default_factory=dict)       # extra named poses to check, {name: {var: value}}
    notes: list = field(default_factory=list)       # engineering flaws / deviations found, plain sentences


# ----------------------------------------------------------------------------- small modelling helpers
def box(x0, y0, z0, x1, y1, z1):
    """Axis-aligned box from two corners."""
    return Pos((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2) * Box(abs(x1 - x0), abs(y1 - y0), abs(z1 - z0))


def cyl(p0, p1, d):
    """Cylinder of diameter d from point p0 to point p1 (any direction)."""
    v = np.array(p1, float) - np.array(p0, float)
    h = float(np.linalg.norm(v))
    c = Cylinder(d / 2, h)
    z = np.array([0.0, 0.0, 1.0]); u = v / h
    axis = np.cross(z, u); s = float(np.linalg.norm(axis)); cth = float(np.dot(z, u))
    mid = tuple((np.array(p0, float) + np.array(p1, float)) / 2)
    if s < 1e-9:
        return Pos(*mid) * (c if cth > 0 else Rot(180, 0, 0) * c)
    ang = math.degrees(math.atan2(s, cth))
    return Pos(*mid) * c.rotate(Axis((0, 0, 0), tuple(axis / s)), ang)


def spring(p0, p1, od, wire=0.6, coils=8):
    """Visual compression spring from p0 to p1 (true helix; keep coils modest). Use role='spring', check=False."""
    v = np.array(p1, float) - np.array(p0, float)
    h = float(np.linalg.norm(v))
    r = od / 2 - wire / 2
    with BuildPart() as bp:
        with BuildLine() as ln:
            Helix(pitch=h / coils, height=h, radius=r)
        with BuildSketch(Plane(origin=(r, 0, 0), z_dir=(0, 1, 0))) as sk:
            Circle(wire / 2)
        sweep(is_frenet=True)
    s = bp.part
    z = np.array([0.0, 0.0, 1.0]); u = v / h
    axis = np.cross(z, u); sn = float(np.linalg.norm(axis)); cth = float(np.dot(z, u))
    if sn > 1e-9:
        s = s.rotate(Axis((0, 0, 0), tuple(axis / sn)), math.degrees(math.atan2(sn, cth)))
    elif cth < 0:
        s = Rot(180, 0, 0) * s
    return Pos(*p0) * s


def bearing_xy(cx, cy, r, bearing_deg):
    """Point at compass bearing (0 = +Y/head, clockwise seen from the front) and radius r from (cx, cy)."""
    a = math.radians(bearing_deg)
    return (cx + r * math.sin(a), cy + r * math.cos(a))


# ----------------------------------------------------------------------------- posing
def all_nodes(modules) -> dict:
    nodes = {n["id"]: Node(**n) for n in L.NODES}
    for m in modules:
        for n in m.nodes:
            nodes[n.id] = n
    return nodes


def all_vars(modules) -> dict:
    v = {k: dict(d) for k, d in L.VARS.items()}
    for m in modules:
        for k, d in m.vars.items():
            v.setdefault(k, {}).update(d)
    return v


def resolve_pose(pose: dict, vars_: dict) -> dict:
    return {k: (vars_[k]["hi"] if v == "hi" else v) for k, v in pose.items()}


def posed(part: Part, nodes: dict, state: dict):
    """The part's shape moved to the given state."""
    s = part.shape
    nid = part.node
    while nid:
        n = nodes[nid]
        val = state.get(n.var, 0.0) if n.var else 0.0
        if n.kind == "revolute" and val:
            s = s.rotate(Axis(tuple(n.origin), tuple(n.axis)), n.scale * val)
        elif n.kind == "prismatic" and val:
            a = np.array(n.axis, float); a = a / np.linalg.norm(a) * n.scale * val
            s = Pos(*a) * s
        nid = n.parent
    return s


def present(part: Part, state: dict) -> bool:
    c = part.visible_if
    return True if not c else state.get(c["var"], 0) == c.get("eq", 1)


# ----------------------------------------------------------------------------- checks
def _bb_overlap(a, b, pad=0.0):
    return not (a.max.X < b.min.X - pad or b.max.X < a.min.X - pad or a.max.Y < b.min.Y - pad or
                b.max.Y < a.min.Y - pad or a.max.Z < b.min.Z - pad or b.max.Z < a.min.Z - pad)


def interference(parts: list, nodes: dict, state: dict, min_volume: float = 0.5) -> list:
    """Every pair of parts overlapping by more than min_volume mm^3 in this state."""
    live = [(p, posed(p, nodes, state)) for p in parts if p.check and present(p, state)]
    boxes = [s.bounding_box() for _, s in live]
    hits = []
    for (i, (pa, sa)), (j, (pb, sb)) in itertools.combinations(enumerate(live), 2):
        if pb.id in pa.touches or pa.id in pb.touches:
            continue
        if not _bb_overlap(boxes[i], boxes[j]):
            continue
        try:
            common = sa.intersect(sb)
            vol = 0.0
            if common is not None:
                vol = sum(c.volume for c in common) if isinstance(common, (list, tuple)) else common.volume
        except Exception as e:  # a failed boolean is itself worth reporting
            hits.append({"a": pa.id, "b": pb.id, "error": str(e)[:120]})
            continue
        if vol > min_volume:
            hits.append({"a": pa.id, "b": pb.id, "overlap_mm3": round(vol, 2)})
    return hits


def in_envelope(part: Part, shape, boxes: list, pad: float = 0.05) -> bool:
    bb = shape.bounding_box()
    # inside the bounding box of ANY single envelope box, or fully inside their union approximated by corners
    for (x0, y0, z0, x1, y1, z1) in boxes:
        if (bb.min.X >= x0 - pad and bb.max.X <= x1 + pad and bb.min.Y >= y0 - pad and bb.max.Y <= y1 + pad
                and bb.min.Z >= z0 - pad and bb.max.Z <= z1 + pad):
            return True
    # fall back: volume outside the union
    env = None
    for (x0, y0, z0, x1, y1, z1) in boxes:
        b = box(x0 - pad, y0 - pad, z0 - pad, x1 + pad, y1 + pad, z1 + pad)
        env = b if env is None else env.fuse(b)
    try:
        outside = shape.cut(env)
        vol = sum(c.volume for c in outside) if isinstance(outside, (list, tuple)) else outside.volume
    except Exception:
        return False
    return vol < 0.5


def check_module(m: Module, extra_modules=(), poses: dict | None = None) -> dict:
    mods = [m, *extra_modules]
    nodes, vars_ = all_nodes(mods), all_vars(mods)
    report = {"module": m.name, "parts": [], "invalid": [], "outside_envelope": [], "poses": {}, "notes": m.notes}
    ids = [p.id for p in m.parts]
    dup = {i for i in ids if ids.count(i) > 1}
    if dup:
        report["invalid"].append(f"duplicate part ids: {sorted(dup)}")
    for p in m.parts:
        if p.node not in nodes:
            report["invalid"].append(f"{p.id}: unknown node {p.node}")
            continue
        bb = p.shape.bounding_box()
        ok = bool(p.shape.is_valid) if hasattr(p.shape, "is_valid") else True
        if not ok:
            report["invalid"].append(f"{p.id}: not a valid solid")
        report["parts"].append({"id": p.id, "node": p.node, "role": p.role,
                                "bbox": [round(v, 2) for v in (bb.min.X, bb.min.Y, bb.min.Z, bb.max.X, bb.max.Y, bb.max.Z)],
                                "volume_mm3": round(p.shape.volume, 1)})
        if m.name in L.ENVELOPE and p.node == "fixed" and p.check:
            if not in_envelope(p, p.shape, L.ENVELOPE[m.name]):
                report["outside_envelope"].append(p.id)
    todo = {**L.POSES, **m.poses, **(poses or {})}
    for name, pose in todo.items():
        try:
            state = resolve_pose(pose, vars_)
        except KeyError as e:
            report["poses"][name] = [{"error": f"unknown var {e}"}]
            continue
        report["poses"][name] = interference([p for mm in mods for p in mm.parts], nodes, state)
    return report


def print_report(r: dict) -> bool:
    ok = True
    print(f"\n== {r['module']} : {len(r['parts'])} parts ==")
    for line in r["invalid"]:
        ok = False; print("  INVALID  ", line)
    for pid in r["outside_envelope"]:
        ok = False; print("  OUTSIDE ENVELOPE  ", pid)
    for name, hits in r["poses"].items():
        if hits:
            ok = False
            print(f"  pose {name}: {len(hits)} interference(s)")
            for h in hits[:40]:
                print("     ", h)
        else:
            print(f"  pose {name}: clear")
    for n in r["notes"]:
        print("  NOTE:", n)
    print("  RESULT:", "PASS" if ok else "FAIL")
    return ok


# ----------------------------------------------------------------------------- previews
def render(parts: list, nodes: dict, state: dict, path: Path, title: str = "", view=(35, -60),
           clip: tuple | None = None, hide: tuple = ()) -> None:
    """Shaded PNG of the parts in a state. clip=("z", 30) hides everything above Z 30 (also "x"/"y");
    hide = part ids to leave out. Use it to LOOK at your work."""
    import pyvista as pv
    pl = pv.Plotter(off_screen=True, window_size=(1400, 1000))
    pl.set_background("white")
    for p in parts:
        if p.id in hide or not present(p, state):
            continue
        s = posed(p, nodes, state)
        verts, tris = s.tessellate(max(p.tol, 0.1), 0.4)
        if not tris:
            continue
        v = np.array([(q.X, q.Y, q.Z) for q in verts])
        f = np.hstack([np.full((len(tris), 1), 3), np.array(tris)]).ravel()
        mesh = pv.PolyData(v, f)
        if clip:
            ax = "xyz".index(clip[0]); normal = [0, 0, 0]; normal[ax] = 1
            origin = [0, 0, 0]; origin[ax] = clip[1]
            mesh = mesh.clip(normal=normal, origin=origin, invert=True)
            if mesh.n_points == 0:
                continue
        pl.add_mesh(mesh, color=p.color, smooth_shading=False, specular=0.15)
    pl.enable_parallel_projection()
    pl.view_isometric()
    pl.camera.elevation = view[0] - 35
    pl.camera.azimuth = view[1] + 45
    pl.reset_camera()
    if title:
        pl.add_text(title, font_size=11, color="black")
    path.parent.mkdir(parents=True, exist_ok=True)
    pl.screenshot(str(path))
    pl.close()


# ----------------------------------------------------------------------------- web export
def _b64(a: np.ndarray) -> str:
    return base64.b64encode(a.tobytes()).decode("ascii")


def mesh_record(p: Part) -> dict:
    verts, tris = p.shape.tessellate(p.tol, p.ang)
    v = np.array([(q.X, q.Y, q.Z) for q in verts], dtype=np.float64).reshape(-1, 3)
    t = np.array(tris, dtype=np.int64).reshape(-1, 3)
    # weld identical vertices (tessellation repeats them per face)
    q = np.round(v * 100).astype(np.int32)                  # 0.01 mm grid
    uniq, inv = np.unique(q, axis=0, return_inverse=True)
    t = inv[t]
    t = t[(t[:, 0] != t[:, 1]) & (t[:, 1] != t[:, 2]) & (t[:, 0] != t[:, 2])]
    assert np.abs(uniq).max() < 32767, f"{p.id}: coordinate out of int16 range"
    rec = {"n": int(len(uniq)), "pos": _b64(uniq.astype("<i2"))}
    if len(uniq) < 65536:
        rec["idx16"] = _b64(t.astype("<u2"))
    else:
        rec["idx32"] = _b64(t.astype("<u4"))
    return rec


def export_web(modules: list, out_dir: Path = WEB, extra: dict | None = None) -> dict:
    """Write book.json (manifest) and mesh_<module>.json files for the 3D viewer.

    Mesh format: positions are little-endian int16 triples in units of 0.01 mm (base64),
    indices little-endian uint16 (idx16) or uint32 (idx32) triangles (base64).
    """
    out_dir.mkdir(parents=True, exist_ok=True)
    nodes, vars_ = all_nodes(modules), all_vars(modules)
    manifest = {"version": 1, "units": "mm", "scale": 0.01,
                "vars": vars_, "nodes": [vars(n) for n in nodes.values()], "parts": [], "labels": [],
                "poses": {}, "groups": [m.name for m in modules]}
    stats = {}
    for m in modules:
        meshes = {}
        for p in m.parts:
            rec = mesh_record(p)
            meshes[p.id] = rec
            bb = p.shape.bounding_box()
            manifest["parts"].append({
                "id": p.id, "name": p.name or p.id, "group": m.name, "node": p.node, "color": p.color,
                "material": p.material, "role": p.role, "metal": p.metal, "visible_if": p.visible_if,
                "bbox": [round(v, 2) for v in (bb.min.X, bb.min.Y, bb.min.Z, bb.max.X, bb.max.Y, bb.max.Z)]})
        (out_dir / f"mesh_{m.name}.json").write_text(json.dumps(meshes))
        stats[m.name] = {"parts": len(m.parts), "verts": sum(r["n"] for r in meshes.values()),
                         "kB": round((out_dir / f"mesh_{m.name}.json").stat().st_size / 1024)}
        manifest["labels"] += [vars(l) for l in m.labels]
        for name, pose in m.poses.items():
            manifest["poses"][name] = resolve_pose(pose, vars_)
    for name, pose in L.POSES.items():
        manifest["poses"][name] = resolve_pose(pose, vars_)
    manifest.update(extra or {})
    (out_dir / "book.json").write_text(json.dumps(manifest))
    return stats
