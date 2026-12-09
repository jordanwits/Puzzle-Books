"""Check and preview one module, or several together.

    .venv/Scripts/python cad/book/check.py compass            # checks cad/book/compass.py
    .venv/Scripts/python cad/book/check.py compass keylock    # checks compass, with keylock's parts present too
    .venv/Scripts/python cad/book/check.py compass --no-png
"""
from __future__ import annotations

import importlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import kit  # noqa: E402
import layout as L  # noqa: E402


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    png = "--no-png" not in sys.argv
    if not args:
        print(__doc__); return 2
    mods = [importlib.import_module(a).build() for a in args]
    m, extra = mods[0], mods[1:]
    r = kit.check_module(m, extra)
    ok = kit.print_report(r)
    out = kit.OUT / m.name
    out.mkdir(parents=True, exist_ok=True)
    (out / "report.json").write_text(json.dumps(r, indent=1))
    if png:
        nodes, vars_ = kit.all_nodes(mods), kit.all_vars(mods)
        parts = [p for mm in mods for p in mm.parts]
        for name, pose in {**L.POSES, **m.poses}.items():
            state = kit.resolve_pose(pose, vars_)
            # only render poses that move something in this module
            used = {nodes[p.node].var for p in m.parts} | {n.var for n in nodes.values()}
            if name != "rest" and not any(k in used for k in state):
                continue
            kit.render(parts, nodes, state, out / f"{name}.png", title=f"{m.name}: {name}")
        print(f"  previews: {out}")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
