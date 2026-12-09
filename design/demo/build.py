"""Build the playable demo: inject the chosen cover SVG into the page template.

Usage:  .venv/Scripts/python design/demo/build.py
"""
from pathlib import Path

here = Path(__file__).parent
src = (here / "index.src.html").read_text(encoding="utf-8")
cover = (here.parent / "out" / "cover_A.svg").read_text(encoding="utf-8")
assert "<!--COVER_A-->" in src
(here / "index.html").write_text(src.replace("<!--COVER_A-->", cover), encoding="utf-8", newline="\n")
print("built", (here / "index.html").stat().st_size, "bytes")
