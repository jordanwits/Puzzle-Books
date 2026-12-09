"""Build the whole book: every module, whole-book collision checks, previews and the web export.

    .venv/Scripts/python cad/book/assemble.py              # build, check all poses, export for the viewer
    .venv/Scripts/python cad/book/assemble.py --no-check   # export only
    .venv/Scripts/python cad/book/assemble.py --mock       # placeholders only (viewer development)
"""
from __future__ import annotations

import importlib
import re
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import kit  # noqa: E402
import layout as L  # noqa: E402
import mock  # noqa: E402

MECH = ["leaf", "compass", "keylock", "reels", "meridian", "compartments"]


def build_modules(force_mock: bool = False) -> list:
    mocks = mock.build_all()
    here = Path(__file__).parent
    mods, used_mock = [], []
    for name in MECH:
        if not force_mock and (here / f"{name}.py").exists():
            mods.append(importlib.import_module(name).build())
        else:
            mods.append(mocks[name]); used_mock.append(name)
    if not force_mock and (here / "shell.py").exists():
        shell = importlib.import_module("shell").build(
            face_cuts=[c for m in mods for c in m.face_cuts], tray_cuts=[c for m in mods for c in m.tray_cuts])
    else:
        shell = mocks["shell"]; used_mock.append("shell")
    if used_mock:
        print("using placeholders for:", ", ".join(used_mock))
    # The maker's plate on the instrument face: below the leaf's keeper (Y 47..62) and clear of the DRAW slot above it.
    for i, (text, y, size, font) in enumerate([("WRENFIELD OBSERVATORY", 31.0, 2.9, "caps"),
                                               ("For the private use of", 23.5, 3.1, "serif"),
                                               ("Professor E. Harrow", 16.0, 3.1, "serif")]):
        shell.labels.append(kit.Label(f"face_plate_name{i}", text, (80.0, y, L.Z_FACE1), (0, 0, 1), (0, 1, 0), size, font=font))
    return [shell, *mods]


FACE_VARS = ("dial", "wheel1", "wheel2", "lever", "slide", "reel", "door", "cap", "key_", "bolt", "slider",
             "plunger", "rock", "tail_drawer", "spine_drawer")


def complete(pose: dict) -> dict:
    """A module's own pose only sets its own variables. Add what must also be true in the real book for that
    state to exist: the cover and leaf open, and the lock that holds a compartment released before it moves."""
    st = dict(pose)
    def default(d):
        for k, v in d.items():
            st.setdefault(k, v)
    if any(k.startswith(FACE_VARS) for k in st):
        default(L._OPEN)
    if st.get("door", 0):
        default({**{f"reel{i}": L._T[i] for i in range(5)}, "reel_bar": 4, "door_pawl": "hi"})
    if st.get("tail_drawer", 0):
        default({"dial": 270, "wheel1": 350, "wheel2": 65, "lever": "hi", "slide": 5})
    if st.get("spine_drawer", 0):
        default({**L._KEY, "slider": 21.6, "plunger": 7, "rock": "hi"})
    if st.get("key_present", 0):
        default({"cap": 150})
    return st


# Parts that enclose the mechanisms. The viewer's "see-through body" makes these translucent and leaves
# every working part solid, so a lock can be watched through the book.
BODY = re.compile(r"^(shell_(back|skin|tray|face|cover|cover_gilt|onlay|onlay_gilt|cover_cap\d)"
                  r"|leaf_(back|frame|floor|rail|gutter|tile\d|paper\d|tile\d_cap|closure_cap\d)"
                  r"|comp_(tail_drawer|spine_drawer|door))$")


def main() -> int:
    t0 = time.time()
    mods = build_modules("--mock" in sys.argv)
    nodes, vars_ = kit.all_nodes(mods), kit.all_vars(mods)
    parts = [p for m in mods for p in m.parts]
    print(f"{len(parts)} parts in {len(mods)} modules, built in {time.time() - t0:.0f} s")
    ok = True
    if "--no-check" not in sys.argv:
        report = {}
        poses = dict(L.POSES)
        for m in mods:
            poses.update(m.poses)
        for name, pose in poses.items():
            hits = kit.interference(parts, nodes, kit.resolve_pose(complete(pose), vars_))
            report[name] = hits
            print(f"pose {name}: " + ("clear" if not hits else f"{len(hits)} interference(s)"))
            for h in hits[:60]:
                ok = False; print("    ", h)
        (kit.OUT).mkdir(parents=True, exist_ok=True)
        (kit.OUT / "assembly_report.json").write_text(json.dumps(report, indent=1))
    stats = kit.export_web(mods)
    man = json.loads((kit.WEB / "book.json").read_text())
    for part in man["parts"]:
        part["body"] = bool(BODY.match(part["id"]))
    (kit.WEB / "book.json").write_text(json.dumps(man))
    for k, v in stats.items():
        print(f"  {k:<13} {v['parts']:>3} parts  {v['verts']:>7} verts  {v['kB']:>6} kB")
    print("web data:", kit.WEB, "| total", round(time.time() - t0), "s")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
