"""Build a part group: export STEP + 3MF, previews and a check report.

Usage (from the project root):
    .venv\\Scripts\\python cad\\build.py coupons
    .venv\\Scripts\\python cad\\build.py coupons --no-previews
"""
import argparse
import importlib
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from common import build_outputs, print_report  # noqa: E402

GROUPS = {"coupons": "coupons"}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("group", choices=sorted(GROUPS))
    ap.add_argument("--no-previews", action="store_true")
    args = ap.parse_args()

    mod = importlib.import_module(GROUPS[args.group])
    parts = mod.build()
    assembly = mod.assembly() if hasattr(mod, "assembly") else None
    report = build_outputs(args.group, parts, assembly, previews=not args.no_previews)
    print_report(report)
    bad = [p for p in report["parts"] if p["issues"]] or report["interference"]
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
