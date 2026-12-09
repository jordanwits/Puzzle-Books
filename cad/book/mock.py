"""Placeholder geometry for every module, so the viewer can be built before the real CAD lands.
assemble.py uses a module's mock only while cad/book/<module>.py does not exist."""
from __future__ import annotations

import math

from build123d import Pos, RegularPolygon, BuildPart, BuildSketch, Plane, extrude, Cylinder

import kit
import layout as L
from kit import Module, Node, Part, box, cyl

C = L.C


def _prism(cx, cy, cz, width):
    with BuildPart() as bp:
        with BuildSketch(Plane(origin=(cx - width / 2, cy, cz), x_dir=(0, 1, 0), z_dir=(1, 0, 0))):
            RegularPolygon(radius=L.REEL_AF / 2, side_count=L.REEL_N, major_radius=False, rotation=90 + 18)
        extrude(amount=width)
    return bp.part


def build_all() -> dict:
    m = {}
    # shell
    tray = box(3, 3, 2.5, 157, 237, 40).cut(box(5.5, 5.5, 4, 154.5, 234.5, 40))
    face = box(3, 3, 40, 157, 237, 42.5)
    face = face.cut(Pos(L.CX, L.CY, 41.25) * Cylinder(L.DIAL_HOLE_D / 2, 4))
    w, s = L.REEL_WINDOW, L.SL_SLOT
    face = face.cut(box(w["x0"], w["y0"], 39, w["x1"], w["y1"], 43)).cut(box(s["x0"], s["y0"], 39, s["x1"], s["y1"], 43))
    m["shell"] = Module("shell", parts=[
        Part("shell_back", box(0, 0, 0, 160, 240, 2.5).fuse(box(0, 0, 0, 3, 240, 52.25)), color=C["green"], name="Back cover and spine"),
        Part("shell_tray", tray, color=C["page"], name="Tray (page block)"),
        Part("shell_face", face, color=C["parchment"], name="Face plate"),
        Part("shell_cover", box(0, 0, 52.5, 160, 240, 56), node="cover", color=C["green"], name="Front cover"),
    ])
    # leaf
    parts = [Part("leaf_body", box(15, 3, 42.5, 157, 237, 48.1).fuse(box(5, 3, 46, 15, 237, 52.5)), node="leaf", color=C["parchment"], name="Map leaf")]
    for t in range(1, 9):
        cx, cy = L.cell_centre(t % 3, t // 3)
        parts.append(Part(f"leaf_tile{t}", box(cx - 21.35, cy - 21.35, 48.3, cx + 21.35, cy + 21.35, 52.3), node=f"tile{t}", color=C["ivory"], name=f"Map tile {t}"))
    for k in range(3):
        px, py = L.magnet_xy(6 + k)
        parts.append(Part(f"leaf_plug{k}", cyl((px, py, 43.3), (px, py, 45.7), 6), node=f"plug{k}", color=C["petg"], name=f"Plug {k + 1}"))
    parts.append(Part("leaf_draw", box(69, 45, 52.5 - 3, 95, 57, 52.5).fuse(box(76, 57, 43.3, 88, 110, 44.7)), node="draw", color=C["bronze"], name="DRAW bar and tab"))
    m["leaf"] = Module("leaf", parts=parts)
    # compass
    lever = Node("lever", "slide", "revolute", (L.CX - 12, L.CY - 30, 0), (0, 0, 1), "lever")
    dial = cyl((L.CX, L.CY, 38.5), (L.CX, L.CY, 42.5), 64).cut(cyl((L.CX, L.CY, 30), (L.CX, L.CY, 50), 16.4)).fuse(box(L.CX - 1.5, L.CY + 10, 42.5, L.CX + 1.5, L.CY + 30, 42.9))
    def wheel(z0, z1, notch_bearing):
        nx, ny = kit.bearing_xy(L.CX, L.CY, 24, notch_bearing)
        return cyl((L.CX, L.CY, z0), (L.CX, L.CY, z1), 50).cut(cyl((L.CX, L.CY, z0 - 1), (L.CX, L.CY, z1 + 1), 16.4)).cut(cyl((nx, ny, z0 - 1), (nx, ny, z1 + 1), 5))
    m["compass"] = Module("compass", nodes=[lever], vars={"lever": {"hi": 8.0}}, parts=[
        Part("compass_post", cyl((L.CX, L.CY, 24.8), (L.CX, L.CY, 41), 16).cut(box(L.CX - 5, L.CY - 2.5, 20, L.CX + 5, L.CY + 2.5, 45)), color=C["plaplus"], name="Hollow post"),
        Part("compass_dial", dial, node="dial", color=C["bronze"], metal=True, name="Dial"),
        Part("compass_cam", wheel(34.5, 38.3, 270), node="dial", color=C["bronze_lt"], name="Drive cam"),
        Part("compass_wheel1", wheel(29.9, 33.9, 190), node="wheel1", color=C["plaplus"], name="Front wheel"),
        Part("compass_wheel2", wheel(25.3, 29.3, 115), node="wheel2", color=C["plaplus"], name="Back wheel"),
        Part("compass_bracket", box(34, 92, 21.8, 94, 158, 24.8), color=C["petg"], name="Carrier bracket"),
        Part("compass_slide", box(46, 66, 35, 78, 96, 37.5), node="slide", color=C["petg"], name="Release slide"),
        Part("compass_lever", box(L.CX - 14, L.CY - 32, 26, L.CX + 8, L.CY - 27, 34.4), node="lever", color=C["petg"], name="Fence lever"),
    ])
    # keylock
    m["keylock"] = Module("keylock", parts=[
        Part("keylock_body", box(50, 111, 8, 78, 139, 21.8).cut(cyl((L.CX, L.CY, 9), (L.CX, L.CY, 23), 18)), color=C["petg"], name="Lock body"),
        Part("keylock_rotor", cyl((L.CX, L.CY, 10), (L.CX, L.CY, 18), 14), node="rotor", color=C["plaplus"], name="Rotor"),
        Part("keylock_bolt", cyl((72, 120, 20), (103, 120, 20), 3), node="bolt", color=C["steel"], metal=True, role="hardware", name="Steel bolt"),
        Part("keylock_cap", cyl((L.CX, L.CY, 41), (L.CX, L.CY, 42.5), 13), node="cap", color=C["gilt"], metal=True, name="Star cap"),
        Part("keylock_key", box(L.CX - 2.5, L.CY - 2, 12, L.CX + 2.5, L.CY + 2, 44).fuse(cyl((L.CX, L.CY, 44), (L.CX, L.CY, 48), 16)), node="key_turn", color=C["bronze_lt"], name="Brass key", visible_if={"var": "key_present", "eq": 1}),
    ])
    # reels
    pawl = Node("door_pawl", None, "revolute", (140, 208, 0), (0, 0, 1), "door_pawl")
    parts = [Part("reels_axle", cyl((36, L.REEL_Y, L.REEL_Z), (120, L.REEL_Y, L.REEL_Z), 6), color=C["steel"], metal=True, role="hardware", name="Reel axle")]
    for i in range(5):
        parts.append(Part(f"reels_reel{i}", _prism(L.REEL_X[i], L.REEL_Y, L.REEL_Z, L.REEL_W), node=f"reel{i}", color=C["bronze"], metal=True, name=f"Letter reel {i + 1}"))
    parts.append(Part("reels_bar", box(38, L.REEL_Y - 1.5, 14, 128, L.REEL_Y + 1.5, 16), node="reel_bar", color=C["petg"], name="Locking bar"))
    parts.append(Part("reels_pawl", box(128, 206, 32, 150, 210, 36), node="door_pawl", color=C["petg"], name="Door pawl"))
    m["reels"] = Module("reels", parts=parts, nodes=[pawl], vars={"door_pawl": {"hi": 12.0}})
    # meridian
    r = L.ROCK
    m["meridian"] = Module("meridian", vars={"rock": {"hi": 6.7}}, parts=[
        Part("meridian_carriage", box(104, 113, 34, 120, 127, 40).fuse(box(99.5, 113, 18, 102.5, 127, 40)).fuse(box(99.5, 113, 36, 104, 127, 40)), node="carriage", color=C["petg"], name="Slider carriage"),
        Part("meridian_knob", box(105, 114, 38, 119, 126, 42.5).fuse(cyl((112, 120, 30.5), (112, 120, 38), 2)), node="plunger", color=C["bronze"], metal=True, name="Slider knob and pin"),
        Part("meridian_plate", box(104, 78, 26, 120, 180, 30), color=C["petg"], name="Latch plate"),
        Part("meridian_rock", box(r["x0"], r["y"] - 5, 6, r["x1"], r["y"] + 5, 16).fuse(box(107, 141.6 - 4, 6, 117, r["y"], 16)).fuse(box(28.5, 141.5, 6, 34.5, r["y"], 16)).fuse(box(28.5, 141.5, 16, 32, 145, 30.5)).fuse(box(110, 139.6, 16, 114, 143.6, 25.5)), node="rock", color=C["petg"], name="Rock shaft"),
    ])
    # compartments
    sd, td, d = L.SPINE_DRAWER, L.TAIL_DRAWER, L.DOOR
    def tub(b, t=1.2, top=True):
        o = box(b["x0"], b["y0"], b["z0"], b["x1"], b["y1"], b["z1"])
        return o.cut(box(b["x0"] + t, b["y0"] + 2.5, b["z0"] + t, b["x1"] - t, b["y1"] - 2.5, b["z1"] + 1))
    m["compartments"] = Module("compartments", parts=[
        Part("comp_tail_drawer", tub(td), node="tail_drawer", color=C["page"], name="Tail drawer"),
        Part("comp_spine_drawer", tub(sd), node="spine_drawer", color=C["page"], name="Spine drawer"),
        Part("comp_door", box(d["x0"], d["y0"], d["z0"], d["x1"], d["y1"], d["z1"]), node="door", color=C["page"], name="Fore-edge door"),
        Part("comp_obj_disc", cyl((40, 37, 6), (40, 37, 10), 56), node="tail_drawer", color=C["bronze"], role="object", name="Cipher disc", visible_if={"var": "tail_taken", "eq": 0}),
        Part("comp_obj_letter", box(75, 15, 6, 140, 60, 7.5), node="tail_drawer", color=C["paper"], role="paper", name="Sealed letter", visible_if={"var": "tail_taken", "eq": 0}),
        Part("comp_obj_key", box(140, 115, 6, 145, 195, 10), color=C["bronze_lt"], role="object", name="Brass key (stored)", visible_if={"var": "door_taken", "eq": 0}),
        Part("comp_obj_medallion", cyl((13.5, 200, 20.5), (17.5, 200, 20.5), 30), node="spine_drawer", color=C["bronze"], metal=True, role="object", name="Society medallion", visible_if={"var": "spine_taken", "eq": 0}),
    ])
    return m
