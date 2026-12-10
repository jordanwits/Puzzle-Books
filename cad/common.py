"""Shared helpers: labels, export, checks and preview renders."""
from __future__ import annotations

import itertools
import json
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
from build123d import (
    Align, BuildPart, BuildSketch, Mesher, Mode, Plane, Text, extrude,
    export_step,
)

import params as P

OUT_ROOT = Path(__file__).parent / "out"


@dataclass
class PrintPart:
    """A printable part plus the metadata the checks and exports need."""
    name: str
    shape: object                 # build123d Part / Solid
    material: str = "PLA"
    color: str = "any"
    notes: str = ""
    qty: int = 1
    plate: str = "main"           # parts sharing print settings share plates
    extra: dict = field(default_factory=dict)


# --- Modelling helpers --------------------------------------------------------

def engrave(builder: BuildPart, text: str, plane: Plane, size: float = 3.5,
            depth: float = P.LABEL_DEPTH, font: str = P.LABEL_FONT,
            align=(Align.CENTER, Align.CENTER), rotation: float = 0) -> None:
    """Cut text `depth` into the part below `plane` (plane normal points out of the face)."""
    face = _text(text, plane, size, font, align, rotation)
    extrude(face, amount=-depth, mode=Mode.SUBTRACT)


def emboss(builder: BuildPart, text: str, plane: Plane, size: float, height: float,
           font: str = P.LABEL_FONT, align=(Align.CENTER, Align.CENTER),
           rotation: float = 0) -> None:
    """Raise text `height` above `plane`."""
    face = _text(text, plane, size, font, align, rotation)
    extrude(face, amount=height, mode=Mode.ADD)


def _text(text, plane, size, font, align, rotation):
    # Built privately and passed explicitly: a sketch opened inside a helper
    # function is not handed to the caller's BuildPart automatically.
    # A font given as a file path is loaded from that file. By name, OCCT silently
    # substitutes Arial when it cannot find the font, so a missing file must fail loudly.
    if font.lower().endswith((".ttf", ".ttc", ".otf")):
        if not Path(font).exists():
            raise FileNotFoundError(f"font file not found: {font}")
        kw = dict(font_path=font)
    else:
        kw = dict(font=font)
    with BuildSketch(plane, mode=Mode.PRIVATE) as sk:
        Text(text, font_size=size, align=align, rotation=rotation, **kw)
    return sk.sketch


# --- Checks -------------------------------------------------------------------

def check_part(pp: PrintPart) -> dict:
    s = pp.shape
    bb = s.bounding_box()
    size = (bb.size.X, bb.size.Y, bb.size.Z)
    vol_cm3 = s.volume / 1000.0
    density = P.DENSITY.get(pp.material, 1.24)
    footprint = sorted(size[:2])
    bed = sorted((P.BED_X - 2 * P.BED_MARGIN, P.BED_Y - 2 * P.BED_MARGIN))
    fits = footprint[0] <= bed[0] and footprint[1] <= bed[1] and size[2] <= P.BED_Z
    issues = []
    if not s.is_valid:
        issues.append("geometry is not a valid solid")
    if not fits:
        issues.append("does not fit the print bed in this orientation")
    if bb.min.Z < -1e-6 or bb.min.Z > 1e-6:
        issues.append(f"not sitting on the bed (min Z = {bb.min.Z:.3f})")
    return {
        "name": pp.name,
        "qty": pp.qty,
        "material": pp.material,
        "color": pp.color,
        "size_mm": [round(v, 2) for v in size],
        "solid_volume_cm3": round(vol_cm3, 2),
        "solid_mass_g": round(vol_cm3 * density, 1),
        "fits_bed": fits,
        "valid": s.is_valid,
        "issues": issues,
        "notes": pp.notes,
    }


def interference(parts: list[PrintPart], min_volume: float = 0.01) -> list[dict]:
    """Report every pair of parts (in assembled position) that overlap."""
    hits = []
    for a, b in itertools.combinations(parts, 2):
        common = a.shape.intersect(b.shape)
        vol = common.volume if common is not None else 0.0
        if vol > min_volume:
            hits.append({"a": a.name, "b": b.name, "overlap_mm3": round(vol, 3)})
    return hits


# --- Preview ------------------------------------------------------------------

def render_png(shape, path: Path, title: str = "", elev: float = 35, azim: float = -60,
               color=(0.80, 0.72, 0.55)) -> None:
    """Shaded off-screen preview (VTK via PyVista) from the tessellated solid."""
    import pyvista as pv

    verts, tris = shape.tessellate(0.02, 0.2)
    v = np.array([(p.X, p.Y, p.Z) for p in verts])
    faces = np.hstack([np.full((len(tris), 1), 3), np.array(tris)]).ravel()
    mesh = pv.PolyData(v, faces).compute_normals(feature_angle=30, split_vertices=True)

    pl = pv.Plotter(off_screen=True, window_size=(1100, 800))
    pl.set_background("white")
    pl.add_mesh(mesh, color=color, smooth_shading=True, specular=0.2)
    pl.add_mesh(mesh.extract_feature_edges(30), color=(0.25, 0.2, 0.15), line_width=1)
    pl.enable_parallel_projection()
    pl.view_isometric()
    pl.camera.elevation = elev - 35
    pl.camera.azimuth = azim + 45
    pl.reset_camera()
    if title:
        pl.add_text(title, font_size=12, color="black")
    pl.screenshot(str(path))
    pl.close()


# --- Layout -------------------------------------------------------------------

def arrange(shapes: list, gap: float = 6.0) -> list[list]:
    """Shelf-pack shapes onto as many beds as needed. Returns a list of plates,
    each a list of moved copies. Simple, not optimal; Bambu's Arrange can refine."""
    from build123d import Pos
    usable_x = P.BED_X - 2 * P.BED_MARGIN
    usable_y = P.BED_Y - 2 * P.BED_MARGIN
    items = sorted(shapes, key=lambda s: -s.bounding_box().size.Y)
    plates, cur = [], []
    x = y = shelf_h = 0.0
    for s in items:
        bb = s.bounding_box()
        w, d = bb.size.X, bb.size.Y
        if x + w > usable_x:
            x, y, shelf_h = 0.0, y + shelf_h + gap, 0.0
        if y + d > usable_y:
            plates.append(cur)
            cur, x, y, shelf_h = [], 0.0, 0.0, 0.0
        dx = P.BED_MARGIN + x - bb.min.X
        dy = P.BED_MARGIN + y - bb.min.Y
        cur.append(Pos(dx, dy, 0) * s)
        x += w + gap
        shelf_h = max(shelf_h, d)
    if cur:
        plates.append(cur)
    return plates


# --- Export -------------------------------------------------------------------

def build_outputs(group: str, parts: list[PrintPart], assembly: list[PrintPart] | None = None,
                  previews: bool = True) -> dict:
    """Write STEP + 3MF per part, a combined 3MF, previews and a check report."""
    out = OUT_ROOT / group
    out.mkdir(parents=True, exist_ok=True)
    report = {"group": group, "parts": [], "interference": []}

    for pp in parts:
        export_step(pp.shape, str(out / f"{pp.name}.step"))
        m = Mesher()
        m.add_shape(pp.shape, part_number=pp.name)
        m.write(str(out / f"{pp.name}.3mf"))
        if previews:
            render_png(pp.shape, out / f"{pp.name}.png", title=pp.name)
        report["parts"].append(check_part(pp))

    # Plates: parts grouped by print setting, every copy (qty) packed onto as few beds as needed.
    report["plates"] = {}
    for pg in dict.fromkeys(pp.plate for pp in parts):
        copies = [pp.shape for pp in parts if pp.plate == pg for _ in range(pp.qty)]
        plates = arrange(copies)
        for i, plate in enumerate(plates, 1):
            m = Mesher()
            for s in plate:
                m.add_shape(s)
            m.write(str(out / f"plate_{pg}_{i}.3mf"))
        report["plates"][pg] = len(plates)

    if assembly:
        report["interference"] = interference(assembly)

    report["total_solid_mass_g"] = round(sum(p["solid_mass_g"] * p["qty"] for p in report["parts"]), 1)
    (out / "report.json").write_text(json.dumps(report, indent=2))
    return report


def print_report(report: dict) -> None:
    print(f"\n== {report['group']} ==")
    for p in report["parts"]:
        flag = "OK " if not p["issues"] else "!! "
        sx, sy, sz = p["size_mm"]
        print(f"{flag}{p['name']:<28} {sx:6.1f} x {sy:6.1f} x {sz:5.1f} mm  "
              f"{p['solid_mass_g']:6.1f} g solid  {p['material']}"
              + (f"  ISSUES: {'; '.join(p['issues'])}" if p["issues"] else ""))
    if report["interference"]:
        print("Interference:")
        for h in report["interference"]:
            print(f"  {h['a']} x {h['b']}: {h['overlap_mm3']} mm^3")
    print("Plates: " + ", ".join(f"{k} x{v}" for k, v in report["plates"].items()))
    print(f"Total solid mass: {report['total_solid_mass_g']} g "
          "(upper bound; the slicer's infill estimate will be lower)")
