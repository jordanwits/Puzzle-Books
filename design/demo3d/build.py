"""Build the 3D demo: inject the chosen cover SVG into the page template.

Usage:  .venv/Scripts/python design/demo3d/build.py

The page loads its model from data/book.json and data/mesh_<group>.json, which
cad/book/assemble.py writes. Re-run assemble.py to pick up new CAD; this script
only needs re-running when index.src.html or the cover art changes.
"""
from pathlib import Path

here = Path(__file__).parent
src = (here / "index.src.html").read_text(encoding="utf-8")
cover = (here.parent / "out" / "cover_A.svg").read_text(encoding="utf-8")
assert "<!--COVER_A-->" in src
(here / "index.html").write_text(src.replace("<!--COVER_A-->", cover), encoding="utf-8", newline="\n")
print("built", (here / "index.html").stat().st_size, "bytes")
