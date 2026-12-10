# 3D book model: the contract every module follows

The goal is a complete, correct 3D CAD model of *The Missing Professor* puzzle book, built from
independent modules that fit together, and shown in an interactive 3D viewer where every
mechanism moves as it would in the real object. Parts must be real, working geometry, not
stand-ins: gates, notches, hooks, wards, pins, detents, clearances.

## Read first

1. `cad/book/layout.py` — coordinates, every shared dimension, state variables, kinematic nodes,
   standard poses, your keep-in envelope. **This is the contract. Do not edit it.**
2. `cad/book/kit.py` — `Part`, `Node`, `Label`, `Module`, helpers (`box`, `cyl`, `spring`,
   `bearing_xy`), checks and `render`. **Do not edit it.**
3. `docs/01-concept-evaluation-and-roadmap.md` §4 (your puzzle) and §5 (layout, design rules 1–7).
4. `cad/book/mock.py` — a crude placeholder of every module. It shows the shape of a module
   file and which part sits on which node. Your module replaces its placeholder.

## What you deliver

One file, `cad/book/<module>.py`, exposing:

```python
def build() -> kit.Module: ...
def selftest() -> list[tuple[str, bool, str]]: ...   # (test name, passed, detail)
```

Touch no other source file. Generated previews go to `cad/out/book/<module>/` (check.py does it).
Do not commit, and do not use the browser.

## Modelling rules

- **World coordinates, rest pose.** Model every part where it sits with the book closed and
  every lock locked (all state variables 0). Motion comes only from the kinematic node a part
  rides on (`Part.node`). Use the nodes in `layout.NODES`; define extra `Node`s in
  `Module.nodes` only for motions layout leaves to you. A node moves exactly as `kit.Node`
  documents, and the sign conventions in `layout.VARS` are binding: the viewer drives those
  variables with those meanings.
- **Stay inside your envelope** (`layout.ENVELOPE[<module>]`) with every fixed part. Other
  modules own the space outside it.
- **Clearances (D46):** side-to-side sliding fits 0.10 mm per side for short sliders and 0.15 mm
  for long ones such as the drawers (`layout.CLEAR_SHORT`, `layout.CLEAR_LONG`); rotating fits
  0.20 mm per side (`layout.CLEAR_ROT`); vertical gaps, round holes and fixed gaps 0.25 mm
  (`layout.CLEAR`). Press fits and glued joints are modelled size-for-size
  and declared with `Part.touches`.
- **Printable geometry:** walls at least 1.2 mm (0.8 mm for skins), no feature under 0.8 mm,
  and shapes that print without supports in some sensible orientation. Say so in a note where
  a part needs supports.
- **Model the hardware too:** steel pins, balls, magnets, the axle (`role="hardware"`,
  `metal=True`), springs (`kit.spring`, `role="spring"`, `check=False`, coarse `tol=0.2,
  ang=0.8`), and the standoffs or brackets that hold your mechanism to the face-plate
  underside (Z = 40) or wherever layout says. Screws can be left out.
- **Follow the design rules** in §4 of the concept doc: locks never take player force (stops
  are in the chassis), one catch design (PETG hook on a Ø3 steel striker pin, 2 mm of
  engagement measured across the pin so the contact is on the pin's centreline, at least 4 mm
  of release travel, a ramp so the compartment re-latches when pushed shut), steel-ball
  detents, nothing above Z 42.5 on the instrument face.
- **Lettering is never modelled.** Give text to the viewer as `kit.Label`s. Thin flush marks
  (ticks, scale lines) may be modelled as parts 0.05 mm proud with `check=False`.
- **Cut-outs in other modules' parts:** if your mechanism needs a hole in the face plate or
  the tray beyond the ones layout already names, return the solid to subtract in
  `Module.face_cuts` / `Module.tray_cuts` (world coordinates). The shell module applies them.
- **Colours** from `layout.C`. Give each part a clear human `name` and a `material`.
- **Keep meshes light.** Default tessellation is fine for most parts; use `tol=0.15, ang=0.5`
  on big simple parts.

## Proving it works

Run from the project root:

```
.venv/Scripts/python cad/book/check.py <module>
```

It must print `RESULT: PASS`: valid solids, inside the envelope, and **no interference in any
standard pose or in your own poses** (`Module.poses`). Add poses for the intermediate states
that matter (half-turned, mid-travel).

`selftest()` must prove the mechanism's *logic* with geometry, in both directions:

- **Positive:** the unlocking motion is free of interference all the way along its travel.
- **Negative:** the same motion from a wrong state is physically blocked, shown by an
  interference where the block should be. Example: a locking bar moved while one reel is one
  letter off must collide with that reel's hub.

Run it with:

```
.venv/Scripts/python -c "import sys; sys.path.insert(0,'cad/book'); import <module> as m; [print('PASS' if ok else 'FAIL', n, '-', d) for n, ok, d in m.selftest()]"
```

**Look at your work.** check.py writes a PNG per pose. Open them with the Read tool. Use
`kit.render(..., clip=("z", 30))` or `hide=(...)` to see inside. A check that passes on a part
that looks wrong is still wrong.

## Engineering flaws

You are the first to put real geometry on this design, which so far exists only as a written
spec. Expect to find things that don't fit or can't work. When you do: **fix it in your
module with sound engineering**, and record it in `Module.notes` as one plain sentence each:

- `FLAW: <what the spec says and why it fails>. FIX: <what you built instead>.`
- `DEVIATION: <where you departed from layout or the doc, and why>.`
- `REQUEST: <something another module must do for yours to work>.`

Never hide a problem by loosening a check, shrinking a part to a stand-in, or marking a real
part `check=False`.

## Your final message

Report: what you built (part count), the check and selftest results as printed, every note,
and anything you could not finish or verify. State plainly which claims you checked and which
you did not.
