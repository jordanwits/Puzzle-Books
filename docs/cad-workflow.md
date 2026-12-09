# CAD Workflow

Parts are written as Python scripts using **build123d**. The scripts are the source of truth. Fusion and Bambu Studio are where you inspect, experiment and slice.

## Layout

```
cad/
  params.py     every dimension and clearance (edit this first)
  common.py     helpers: text, checks, collision test, previews, export, bed packing
  coupons.py    Phase 0 tolerance and legibility coupons
  build.py      command-line entry point
  out/<group>/  generated: STEP, 3MF, PNG previews, report.json
```

## Build

From the project folder:

```powershell
.venv\Scripts\python cad\build.py coupons
```

Each run produces, per part:
- `*.step`: open in Fusion (Insert > Insert from file, or just open it)
- `*.3mf`: a single part for Bambu Studio
- `*.png`: a shaded preview

It also produces:
- `plate_<setting>_N.3mf`: parts that share print settings, already laid out on the 256 mm bed
- `report.json` plus a console summary. The checks: the solid is valid, the part fits the bed, the part sits on Z = 0, the solid mass (an upper bound), and collisions between parts when a group defines an assembly.

The build exits with an error code if any check fails.

## Your tweaks

1. **Size or fit changes:** edit `cad/params.py` and rebuild. Every part that depends on the value updates.
2. **Shape experiments:** open the STEP file in Fusion and use its direct-edit tools (Press Pull, fillets). These edits don't flow back into the scripts. When you like one, tell me, or let me read it through the Fusion connector, and I'll put it into the script.
3. **Printed results:** record them in [tolerances.md](tolerances.md). I copy the winning values into `params.py`.

## Setup on a new machine

```powershell
python -m venv .venv
```

```powershell
.venv\Scripts\python -m pip install -r requirements.txt
```

## Notes

- Generated STEP, 3MF and STL files are git-ignored because they're rebuilt from the scripts. Previews and reports are kept, so design history is visible in Git.
- Fonts: labels use Arial and display text uses Georgia, both from Windows. Both are placeholders until commercially licensed fonts are chosen.
