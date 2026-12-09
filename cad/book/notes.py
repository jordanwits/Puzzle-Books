"""Print every module's engineering notes (flaws, deviations, requests) as Markdown.

    .venv/Scripts/python cad/book/notes.py > notes.md
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import assemble  # noqa: E402


def main() -> None:
    for m in assemble.build_modules():
        print(f"### {m.name} ({len(m.parts)} parts)\n")
        for n in m.notes:
            print(f"- {n}")
        print()


if __name__ == "__main__":
    main()
