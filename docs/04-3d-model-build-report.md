# 3D Model Build Report — *The Missing Professor*

*v1.0 · 2026-12-09 · The whole book is now modelled in 3D CAD and runs as an interactive 3D demo. This is still a model: nothing has been printed, and no force, friction or feel has been measured.*

**What this is:** the record of building the full 3D model, every engineering flaw found while doing it, and what was done about each. The written design (concept doc §4–5, decisions D30–D41) had never been put into real geometry. Doing so found 30 flaws; all were fixed in the model.

**Result:** 238 parts in seven modules. In the final whole-book check there are **no collisions in any of 60 poses**, and all **176 of the modules' own logic tests pass**. The 3D demo plays through to the ending using these parts.

---

## 1. What was built

| Module | What it is | Parts | Own logic tests |
|---|---|---|---|
| shell | Covers, spine, tray, face plate, cover hinge | 13 | 36 of 36 |
| leaf | Puzzle 1: map leaf, tiles, magnetic lock, DRAW bar, latch, hinge | 81 | 18 of 18 |
| compass | Puzzle 2: post, dial, drive cam, two wheels, lever, release slide | 46 | 22 of 22 |
| keylock | Puzzle 5: wards, rotor, steel bolt, key, star cap | 13 | 16 of 16 |
| reels | Puzzle 4: axle, five two-part reels, locking bar, door pawl | 31 | 40 of 40 |
| meridian | Puzzle 6: carriage, knob, latch plate, rock shaft | 17 | 17 of 17 |
| compartments | Tail drawer, fore-edge door, spine drawer, springs, the objects inside | 37 | 27 of 27 |
| **Total** | | **238** | |

Where things are:

- `cad/book/layout.py`: one coordinate system and every shared dimension. This is the 2D layout plan the concept doc said was still missing.
- `cad/book/<module>.py`: one file per module, each with `build()` and `selftest()`.
- `cad/book/assemble.py`: builds the whole book, checks it for collisions in every pose, and exports it for the viewer.
- `design/demo3d/`: the 3D demo (`index.html` plus its data).

## 2. How it was checked, and what was not

**Checked with geometry:**

- **Collisions.** Every part against every other, in about 60 poses of the book: closed, each lock at rest, part-way and open, each compartment out, cover and leaf open.
- **Lock logic, both ways.** Each module proves that the right state moves freely and that a wrong state physically collides. Examples: moving the DRAW bar with any one plug down hits that plug; a reel one letter off blocks the locking bar; a plain blade and a 6 mm screwdriver are stopped by the wards within 15°; pressing the slider anywhere but +12° lands the pin on a blind hole's floor.
- **The demo's rules match the parts.** The compass pins pick up each wheel at 170.4° (the demo uses 170). The dial sequence from Harrow's note ends with the cam notch and both gates under the lever.
- **The 3D demo.** Played through to the ending with the real parts, by script and with real mouse input on a tile, the DRAW tab, and the dial.

**Not checked (needs printed rigs):**

- Forces of any kind: magnet pull on the tiles, spring rates, detent feel, screw pull-out in plastic. The figures quoted for these are hand estimates.
- Friction, wear, creep and heat.
- Printability. Print orientations are argued, not sliced.
- That every tile arrangement slides freely: only the first moves from the solved state were tested.

## 3. Flaws found and fixed

### Layout and shell

| # | Flaw | Fix |
|---|---|---|
| 1 | The slider slot as drawn in the 2D demo ran into the door compartment | In the real layout the compass centre is at X 64 and the slider at X 112, both closer to the spine |
| 2 | A Ø3 cover hinge rod at the spine's top corner leaves 0.25 mm of wall | Ø2 rod slightly inboard, with 11 interleaved knuckles of R 2.4 |
| 3 | The spine's flat top collides with the cover when it is fully open | The spine top is cut lower and sloped, which reads as a real book's joint groove |
| 4 | D20's 3 mm spine onlay does not fit a 3 mm spine wall | 1 mm onlay with 0.6 mm raised gold bands in a 1.6 mm recess |
| 5 | A 6×3 mm closure magnet plus its cap does not fit a 3.5 mm cover | 6×2 mm magnets, capped from the top; about two thirds of the pull |
| 6 | Face-plate screw bosses only fit in 11 places that clear the mechanisms | The tail and spine-side edges of the face plate rest on the walls unscrewed |
| 7 | Hanging every mechanism from a 2.5 mm face plate (D37) leaves nothing to screw into | Countersunk screws go down through the face plate into each hanging part. About 20 screw heads show, flush, on the instrument face |

### Puzzle 1: map leaf

| # | Flaw | Fix |
|---|---|---|
| 8 | The leaf's hinge axis was on its top surface, so any hinge stuck up into the closed cover | Axis lowered 3 mm into the leaf's thickness; two straight Ø3 steel pins |
| 9 | With that hinge the leaf can no longer fold nearly flat: it would hit the open cover's hinge | The leaf opens to **136°** and leans back like a reading stand, resting along the full length of its hinge rail |
| 10 | The leaf only latched when closed on a solved map, because closing pushed the DRAW bar back and the bar can only move with all three plugs lifted | The keeper on the face plate is a sprung slide. Closing the leaf pushes the keeper aside, so it latches whatever the tiles show |
| 11 | With real wall thicknesses the tile magnets sit closer to the plugs than assumed, more than doubling the pull you asked to keep near 50 g | Tile magnets reduced to Ø3 × 1.5 mm (plug magnets stay 4 × 2). Estimated seated pull about 70 g; the rig must measure it |
| 12 | The planned service override (a pin from the back) cannot reach the keeper: the tail drawer is under it | The override is a card with three magnets, laid on the map to lift the plugs |
| 13 | The plug return fingers cannot be part of the PLA frame | Separate PETG flexures glued into slots |

The leaf's real thickness is 9.9 mm, inside the 10 mm allowed.

### Puzzle 2: compass

| # | Flaw | Fix |
|---|---|---|
| 14 | As the cam drags the lever, the fence slides 5 mm sideways inside the wheel gates. Gates 1.5× the fence width (as specified) cannot allow that | Gates are 11.45 mm wide and asymmetric. The lock still gives the right answer at every click position |
| 15 | The star cap's pivot hole was 0.5 mm from the end of the keyway | Pivot moved a quarter turn round the post, where there are 3 mm of wall |
| 16 | A bracket standoff sat in the lever's path | Lever pivot moved; the lever drops 11.5° |
| 17 | A screw from above cannot also retain the slide from below | Each slide guide is a stud with a through-screw and a nut under the slide |

### Puzzle 5: key lock

| # | Flaw | Fix |
|---|---|---|
| 18 | Only 0.3 mm above the bolt: too little for a closed bore | The guide is a channel whose lid is the bracket above |
| 19 | A flat 4 mm key cannot turn inside a 5 mm keyway | The shank is an octagon; the wide bit sits below the bracket |
| 20 | Wards outside the keyhole cannot stop a narrow screwdriver | Inner wards rise from the floor inside the slot; the key is cut away to pass them |

### Puzzle 4: reels

| # | Flaw | Fix |
|---|---|---|
| 21 | A 14 mm letter ring at 15 mm pitch leaves no room for the bar's tabs or the click balls to reach the hub | Rings are 8.4 mm wide with a flange between them. A dark flange shows between the letters in the window |
| 22 | A plain bell crank cannot turn 4 mm of bar travel into a 4 mm release in the space available | The bar's end carries a cam that lifts the door pawl |
| 23 | Once the bar has gone through, its tabs hold the reels | Resetting means pushing the door's catch back by hand before the reels turn. The reset card needs this step |

### Puzzle 6: meridian

| # | Flaw | Fix |
|---|---|---|
| 24 | The spec's 2–3 mm of pin travel cannot release a catch with 2 mm of engagement | At +12° the knob presses 7 mm: 2.8 mm free, then 4.2 mm pushing |
| 25 | A post on the rock shaft cannot reach up through the latch plate: its top swings sideways into the neighbouring holes | A Ø2 steel transfer pin in a sleeve carries the push |
| 26 | A vertical tooth face would drag the spine drawer inward before letting go | The tooth face is tilted 28° so the drawer's spring puts no torque on the shaft |
| 27 | The rock shaft's arms would dip into the tray floor when rocked | Both arms taper underneath |
| 28 | The spine drawer's catch has no room above or behind the drawer | Its striker pin sticks out of the drawer's side through a slot in the partition |

### Compartments

| # | Flaw | Fix |
|---|---|---|
| 29 | The door's Ø3 hinge pin sat in the middle of a 2.5 mm wall | Ø2 pin slightly inboard with a barrel on the door's inner side |
| 30 | A door hinged inside the wall cannot open past 90° without cutting into the wall beside it | The wall is relieved there, which leaves a visible seam of about 1.3 mm at the fore edge next to the hinge |

**A correction to the earlier review** ([03-engineering-review.md](03-engineering-review.md)): it said a Ø32 medallion "will catch" in the spine drawer. The model shows it would clear by about 0.1 mm. The Ø30 medallion clears by 2 mm.

## 4. What this changes in earlier documents

These are now true of the design but are not yet written into the concept doc, the decision log, the shopping list or the 2D demo:

- **Leaf opens to 136°**, not nearly flat (D39).
- **Keeper is a sprung slide**, and the leaf's service override is a magnet card (D41).
- **The latch shows through a window in the leaf's back**, so Harrow's note there is laid out round it (D43; done in both demos and the canvas).
- **Tile magnets are Ø3 × 1.5 mm** (D31, D38, shopping list). Since D45 they are Ø3 × 2 mm, set 0.5 mm deeper.
- **Cover closure magnets are 6 × 2 mm** (D38, shopping list).
- **Cover and door hinges use Ø2 pins** (D39, shopping list).
- **Spine onlay is 1 mm** (D20).
- **Reel letter rings are 8.4 mm wide** (D8, D36).
- **Reset has an extra step** for the reels (reset card, deck).
- **Meridian knob presses 7 mm at the target** (D34).
- **About 20 flush screw heads on the instrument face**, and M2 screws in several places (D37, shopping list).
- **The leaf's back plate snaps in** (D44, added after this report): snap lips on the frame's long edges and 13 press pegs replace 13 of its 17 screws; the four at the latch end stay.
- **Service overrides are reached by unclipping the back skin**; the skin has no holes.

## 5. Open items

- **Reel letter colouring** is still open, by your instruction.
- **Rigs.** Everything in §2's "not checked" list. The first to print should be the map lock (magnet pull) and the leaf hinge with its stop.
- **Thin spots to test on a coupon:** the 0.8 mm skin round the door's hinge barrel, the lip that retains the tail drawer's stop balls, and 2 mm of thread in the rock shaft's floor-standing saddle.
- **The face plate's unscrewed edges** (flaw 6). If they lift, the next step is a tongue under the tail wall.
- **Printing supports** are needed under the dial's ring, the cover's knuckles, the door pawl's hook and the tray's long openings.

## 6. How to run it

Rebuild and check the whole book, and export it for the viewer:

```powershell
.venv\Scripts\python cad\book\assemble.py
```

Check one module and write its preview pictures:

```powershell
.venv\Scripts\python cad\book\check.py leaf
```

List every module's engineering notes:

```powershell
.venv\Scripts\python cad\book\notes.py
```

The 3D demo is `design/demo3d/index.html`, served with the rest of `design/`.

---

## Appendix: every module's notes, as recorded in the model

Each module carries its own notes (`Module.notes`). They are reproduced here unedited. `FLAW` is a spec problem with its fix, `DEVIATION` a departure from the layout or the doc, `REQUEST` something one module needed from another. Requests that were answered later are still listed.

### shell (13 parts)

- FLAW: layout puts a Ø3 cover rod at COVER_AXIS (1.75, 54.25), 1.75 mm from both the spine's outer face and the cover's top, so the wall outside the rod is 0.25 mm; worse, the space a hinge can use near the spine is bounded by the outer faces and by the leaf's swept 10 mm quarter-round (R10 about LEAF_AXIS), and the largest circle that fits there has R 2.4, too small for any Ø3 rod with 1.2 mm walls. FIX: the hinge is a Ø2 steel rod at (X 2.4, Z 53.6), the centre of that largest circle, with R 2.4 knuckle barrels (cover holes Ø2.4 running, 1.2 mm walls; spine holes Ø2.0 press-fit in the two end knuckles, Ø2.4 elsewhere), 6 spine and 5 cover knuckles, barrels 0.25 mm clear of the leaf's quarter-round sweep.
- DEVIATION: because of the hinge fix the cover parts ride on node 'shell_cover' (revolute about (2.4, Y, 53.6), axis -Y, driven by the same 'cover' variable 0..199) instead of layout's 'cover' node. The rest pose is unchanged; at 199 deg the cover's fore edge sits 0.6 mm above the table instead of 1.6 mm.
- DEVIATION: the spine wall's top is not a flat Z 52.25: at 199 deg the cover's outer face swings below its own axis past the spine's outer corner (this happens about layout's axis too), so the wall top is cut 0.25 mm clear of the cover's 199 deg top face and of the knuckle circle; it falls from Z 51.0 at the inner face to Z 50.0 at the outer face, which reads as the joint groove of a real binding.
- REQUEST: leaf: keep the gutter rail and every leaf part 0.2 mm outside a R 2.4 circle about X 2.4, Z 53.6 (the hinge barrels reach X 4.53 at Z 52.5 and dip to Z 51.2, inside the leaf envelope's X 3..5 corner). If the leaf's open position is meant to lie on the open cover, use the 'shell_cover' axis for it.
- FLAW: D20 makes the spine onlay 3 mm thick, but the spine wall (SPINE_WALL) is only 3 mm, so a recess for it would leave no wall. FIX: the onlay is a 1.0 mm green plate with 0.6 mm raised gilt bands and rim (printed face up, one filament swap) in a 1.6 mm recess (Y 8..232, Z 4..44), so the bands sit flush with the spine face and 1.4 mm of wall remains; it clips in with three Ø2.5 x 1.0 press pegs.
- FLAW: CLOSURE_MAGNETS asks for 6x3 mm magnets capped into the cover underside, but the cover is 3.5 mm including its 0.6 mm relief (2.9 mm of field), and a 3 mm magnet plus a 0.8 mm cap plus a 0.8 mm skin needs 4.6 mm. FIX: 6x2 mm N52 magnets in Ø6.2 pockets entered from the top, sitting on a 0.8 mm floor at the underside, closed by a glued Ø9 gilt cap that reads as a corner boss of the border; the magnet's pull toward the leaf loads the printed floor, never the glued cap (D38 still holds: capped in, not printed in). Pull is about two thirds of a 6x3.
- DEVIATION: the cover field is Z 52.5..55.4 and the gilt border (double rule) and caps are the 0.6 mm relief on top, so the book stays 56 mm; the knuckle barrels rise to Z 56 as a raised joint along the spine edge.
- DEVIATION: screw bosses (M3 heat-set, Ø7 with Ø4 x 8 hole, countersunk Ø3.4 holes in the face plate) only fit at 11 places that clear every module's envelope: along the door partition (X 125.8), in the band Y 182..190 between the rock shaft and the reels, and in the fore-edge corners outside the door cavity. The tail zone and the spine drawer strip are wholly claimed by envelopes, so the face plate's tail and spine-side edges rest on the walls unscrewed; if they lift, a tongue on the face plate under the tail wall is the next step.
- DEVIATION: the tray prints floor-down without supports except at its long horizontal openings: the tail-drawer opening (140 mm), the door opening (110 mm) and the striker slot (97 mm) are bridges and need support or a sacrificial bridge layer. The cover prints face up with support under its knuckle barrels.
- REQUEST: every module whose lock has a service override (design rule 3) should give its pin hole through the tray floor as a tray_cut inside the back service opening (X 20..140, Y 25..215); the skin covers it.

### leaf (81 parts)

- DEVIATION: hinge rebuilt about the lowered LEAF_AXIS (X 15, Z 49.5). Two straight Ø3 steel pins (Y 3.3..15.0 and 225.0..236.7) are pressed into ring blocks on the gutter rail (ring R 2.9 to Z 52.4 on a stem to the face plate) and turn in Ø3.4 bores in the leaf's end knuckles (Y 3..9, 231..237); each pin goes in through a Ø3.4 hole in the leaf's head or tail edge, which is closed with a glued plug. The leaf is notched round each block (radius 3.2, and X < 17.5). Its spine-side edge is rounded R 4.5 about the axis: anything further out on the spine side would swing down into the face plate. Nothing of the module stands above Z 52.5 when closed.
- DEVIATION: leaf open angle hi = 136 deg (Module.vars), so the standard poses use leaf = hi. It is set by the cover: at 136 the leaf's top face is 0.40 mm from the open cover's hinge barrels, the cover and the spine (measured against shell.py with the cover at 199); at 136.5 that gap would be 0.30. The leaf leans back like a reading stand with Harrow's note toward the player.
- DEVIATION: open stop: the gutter rail's upper face lies in the plane of the leaf's top face at 136 deg, so the opened leaf rests on it along the full length (Y 3..237). The contact band is 3.7 mm wide, centred about 6.3 mm from the axis. It carries the leaf's weight (about 1.5 N at about 70 mm, so roughly 17 N in all) and any push on the open leaf at about 23:1: a 10 N push at the fore edge puts about 230 N on the rail face (about 0.3 MPa over the band) and the same 230 N back through the two pins (about 6 MPa bearing in the PETG blocks and the PLA knuckles). The rail must be screwed or glued to the face plate along its length. These loads are estimates; not rig-tested.
- DEVIATION: the leaf stack is 0.8 back + 1.4 bar channel + 2.7 plug space + 0.8 floor + 0.2 clearance + 4.0 tile = 9.9 mm (leaf top 52.5, tile top 52.4); layout's 2.6 plug space is 0.1 short because a 2.4 plug lifting 1.7 must clear a bar that it fully engages (2.4 + 1.7 = 4.1 = 1.4 + 2.7). The DRAW bar is 1.2 thick in its 1.4 channel.
- DEVIATION: tile magnets are Ø3 x 2 (D45, were Ø3 x 1.5 for D42; plug magnets stay 4 x 2), capped under 0.8 mm of PLA below the 0.3 paper recess (Z 49.3..51.3), with 0.9 mm of tile under the pocket and at least 7 mm to any tile edge. Magnet centre to plug-magnet centre: 5.60 mm before the lift, 3.90 mm when lifted. By a dipole estimate, if both tile and plug magnets are N35 (the likely grade of unlabelled magnets) the seated pull is roughly 0.75 N and the pull at the start of the lift roughly 0.23 N, about what the 3 x 1.5 N52 pair gave; if both are N52, roughly 1.1 N and 0.35 N. Both are estimates for the rig to measure; the gap is tuned there.
- DEVIATION: the plug return fingers are separate PETG flexures (0.8 x 1.4 x 11 mm beam, root glued in a slot in the frame), not frame material: the frame is PLA (design rule 6) and a rigid finger above the plug leaves no room for the lift. Each tip sits in a notch in its cup's rim, flush with the cup top, so it stays under the floor when lifted and keeps the cup from turning. Modelled as a spring part riding with its plug.
- DEVIATION: latch (D37): the DRAW bar carries a PETG hook block (printed on its side, glued into a seat in the tab) whose lip reaches 2 mm past the centreline of a Ø3 steel striker; release travel 7 mm. The striker now sits on a sprung PETG slide (node leaf_keeper, variable keeper 0..3.8 mm along +Y), held down by the lips of a fixed guide on the face plate and pushed toward the hook against two front stops by a light steel spring. Closing the leaf, the lip's 40 deg underside ramps the striker aside (up to 3.5 mm) instead of the bar, so the leaf latches whatever the tiles are doing and design rule 1 holds. The lip top rises 5 deg toward its tip, so a pull on a latched leaf presses the striker down and toward its stops, square to nothing the slide can do: it cannot be back-driven.
- DEVIATION: service override: the old D41 pin from the back cannot reach this keeper (the tail drawer is under it). The leaf's override is instead a card carrying three magnets, laid on the map over the three marked spots: it lifts the three plugs and frees DRAW, with no hole anywhere.
- DEVIATION: tiles have V tongues (45 deg, 0.85 proud, 0.8 tip) on +X/+Y and grooves (0.7 deep, 0.15 normal clearance) on -X/-Y; tongues stop 1.1 mm short of the corners so a sliding tongue never meets a crossing one. The fore-edge rail (X 146.65..152.75) is the removable one: rows load by sliding in along -X.
- DEVIATION: fastening (all countersunk, all heads flush). Gutter rail: 7 x M3x6 up from the face plate's underside at X 8.8, Y 12.3, 45, 85, 125, 165, 205, 227.7 (the end two sit under the hinge blocks and take the pins' pull), into Ø2.5 pilots in the PETG rail; the face plate gets Ø3.4 holes with Ø6.4 countersinks flush at Z 40 (face_cuts), over the open spine channel and tail zone, clear of the tray wall top and the spine partition. Keeper guide: 4 x M3x6 the same way at (76.6, 50), (76.6, 59), (93.2, 50), (93.2, 59), into its side walls (widened to X 73.8..79.35 and 90.65..95.8, raised to Z 47.5; the DRAW rails moved out to X 64..70 and 100..106 to make room). Leaf layers (D44): the back plate snaps in. The frame has a 2 mm skirt down to Z 42.5 along both long edges (X 15..17 and 155..157) with a 0.6 x 0.4 mm lip at its foot; the plate's edges are rebated so a 0.4 mm flange runs over each lip (0.1 mm play, at least 0.4 mm engagement). Fit it by hooking one long edge under its lip, bowing the plate about 5 mm (0.1% strain) and pressing the other edge home; prise it out from the fore edge. Thirteen Ø2 x 1.0 press pegs on the plate, in Ø2 x 1.3 holes in the frame where the bed and head-end screws were, keep the middle flat and stop it sliding. Four M2x6 countersunk screws stay at the latch end, at (40, 20), (125, 20), (30, 45) and (130, 45), because a pull on the latched leaf comes down the hook into the DRAW bar and the bar bears on the back plate there, loading the plate away from the frame: a snap must not carry a lock load. All clear of the DRAW bar's travel, the plug bores and fingers, the keeper pocket, the closure magnets and the hinge notches. The floor is captive (it slides in under the bed walls' 1.35 mm overhang and runs under the rail). The removable fore-edge rail is held by 4 x M2x8 from the back at X 150.5, Y 70, 110, 150, 190, through the back plate, frame and floor into Ø1.6 pilots in the rail: invisible when the book is closed, and under Harrow's back-of-leaf note sheet when it is open, so for service that sheet is a replaceable sticker.
- REQUEST: layout: the 11 face-plate screws (gutter rail and keeper guide) necessarily occupy Z 40..42.5 inside the face plate, so check.py reports them OUTSIDE ENVELOPE; please add two leaf envelope boxes (x0, y0, z0, x1, y1, z1): (5.5, 9.0, 40.0, 12.1, 231.0, 42.5) for the rail screws and (73.3, 46.7, 40.0, 96.5, 62.3, 42.5) for the guide screws. They touch nothing but the face plate's own countersinks (selftest), and nothing of them is below Z 40.
- DEVIATION: printing: the frame prints top face down (channel, bores and pockets open upward). The DRAW bar prints flat; the hook block, keeper slide and guide print on their sides or flat without supports. Tiles print face up.

### compass (46 parts)

- FLAW: the spec puts the fence at bearing 180 and runs the slide along X, so while the cam drags the lever the fence slides 5 mm sideways inside the gates (about 11.7 deg at the rim); gates 1.5x the fence width cannot allow that, and no gate can both accept the demo's symmetric +-11.5 deg and reject 22.5 deg. FIX: each gate is 11.45 mm wide (4.8x the 2.4 mm fence) and asymmetric about the fence; the fence drops for wheel offsets -16.5..+5 deg and the full release works for -4.5..+5 deg. Every state the player can reach by clicks is 0 or +-2.5 deg off (accepted) or at least 20 deg off (rejected), so the lock gives the demo's answer in every reachable state.
- DEVIATION: the bracket standoff at (40, 98) sits in the lever's corridor, so the lever pivot is at (52.5, 98.72), 14 mm from the nose; the lever drops 11.48 deg (lever hi).
- DEVIATION: at the key lock's request the bracket reaches X 99.25 over Y 111..140 (layout BRACKET x1 = 94) to lid its rotor and bolt channel, and has five O2.4 holes at (51.3, 125), (59.6, 137.6), (68.4, 137.6), (92, 114), (92, 126).
- DEVIATION: layout moved CAP_PIVOT to (CX, CY + 6.5), on the keyway's long side, after this module reported only 0.5 mm of wall at the old point; the O2 x 3 pivot hole now has 3 mm of wall to the keyway, and the post's D-flat was moved to the -Y side so the hole does not break through it.
- DEVIATION: the detent ball clicks into 16 radial grooves in the dial's underside at r 26..31.6 (bearing 0, ball on a column of the bracket), so the silk-bronze dial carries the light detent load; every other place is blocked (the diagonals by the bracket standoffs, E/N/W by the envelope edge, S by the lever).
- DEVIATION: the detent ball is modelled pressed down onto the land between notches (top 0.02 below the dial), because a node cannot make it rise at each click; selftest shows it rises 0.38 mm into a notch at every 22.5 deg.
- DEVIATION: the post has a D-flat at 7 mm on the -Y side that keys the two fixed spacers and the bracket, so a wheel never drags its neighbour; it goes in from above after the pack is stacked and is glued into the bracket. The flange retains the dial.
- DEVIATION: each wheel is a splined hub carrying the drive pins plus a gated ring (16 teeth, 0.8 high), so re-indexing a ring moves its gate relative to its pins; the cam re-indexes on the dial's 16-tooth spline.
- DEVIATION: the cam notch's hook face is undercut 15 deg at the end of the drag (1 deg when it first meets the nose) and has a 45 deg lead chamfer over its outer 0.5 mm, so a nose that drops only 0.4 mm (fence landing on a wrong wheel) is lifted out instead of hooked; the nose has a matching 18 deg neck. That lift-out was not checked with geometry.
- DEVIATION: the dial needs supports under its ring when printed (its spline sleeve hangs below the body); every other printed part prints flat without supports (slide upside down, lever and bracket base down, post flange down).
- DEVIATION: everything that hangs from the face plate is held by countersunk screws driven down through the plate from the instrument face (heads flush; Module.face_cuts carries each O-clearance hole with its 90 deg countersink). M2 (O2.4 through, O4.0 at the face, O1.6 x 6 pilot): the four bracket standoffs at (40, 98), (88, 98), (40, 152), (88, 152). M2 through-bolts with a nut and washer under the slide: the two slide guide studs at (48, 83) and (68, 83) (a head under the slide cannot pass its slot, so each stud goes in collar-up from above and the screw runs through it). M3 (O3.4 through, O6.4 at the face, O2.5 x 6 pilot): the slide end stop at (33.2, 79.5) and the slide rest stop at (81.3, 83), which is widened to X 84.5 for wall round the pilot. M3 does not fit the standoffs: an O6.4 countersink at 36.1 mm from the compass centre leaves only 0.6 mm of plate to the dial hole. The NE/SE/SW/NW labels moved out to r 42 so they do not sit on the standoff heads.
- DEVIATION (design rule 3, service override): a O2.2 hole through the tray floor at (61, 78.2) (Module.tray_cuts) lines up with a 45 deg wedge on a tab hanging from the slide. To open the tail drawer without the combination: lift the back skin, push a O2 rod (a straightened paper clip, 40 mm) straight in through the hole; it meets the wedge 21.2 mm above the tray floor, and 5 mm more push drives the slide 5 mm toward -X to its chassis stop, so the hook lets the drawer spring out. Withdraw the rod and the return spring re-sets the slide.
- REQUEST: shell: a matching O2.2 hole through the back skin at (61, 78.2), under the back-cover label, for the override rod.
- REQUEST: compartments: the hook reaches over the tail-zone wall at Z 34.8 (wall top 34.5) and down to Z 34.8 over the drawer at Y 60..67.4, X 48..60.5; keep the drawer's top at or below Z 34.25 there and the striker pin O3 at (60, 69).

### keylock (13 parts)

- FLAW: the bolt at Z 20 (top 21.5) leaves 0.3 mm under the bracket underside (21.8), too little for a closed bore in a guide or carrier. FIX: the guide is a U-channel whose lid is the bracket underside; its side walls take the slider's shove (along Y), and the carrier holds the bolt in a snap-in cradle (glued).
- FLAW: a flat 4 mm key with a rectangular shank cannot turn inside the 5 mm-wide keyway of the post and bracket. FIX: the key's shank is a 4 mm octagon (Ø4.33 across corners) from the bracket up; the 9.5 mm-wide bit lies wholly below the bracket, so it also shoulders under the bracket when turned (key out only at 0).
- FLAW: a 6 mm screwdriver turned 30 deg stays inside the 5 mm entry slot, so wards placed outside the slot cannot stop it. FIX: inner wards are arcs rising from the chamber floor inside the slot, and the key's bit is cut away from below (|u| < 3.5 mm) to pass over them; outer ward shelves stop wider blades.
- FLAW (fixed in layout): CAP_PIVOT at (CX + 6.5, CY) sat 1.5 mm from the keyway's end; layout moved it to (CX, CY + 6.5), so the cap now turns on a closed boss (Ø5.2, bore Ø2.4); at 150 deg the disc is 3.1 mm clear of the keyway and the boss, which stays at the pivot, 1.4 mm.
- DEVIATION: the bit is driven by the rotor slot directly above the ward chamber, and the crank pin reaches down through an arc slot in the chamber floor to the yoke under the lock; nothing of the drive sits in the key's path.
- DEVIATION: the yoke slot has 5.5 mm of lost motion on its +X side: the pin only pulls; the spring alone extends the bolt, so a bolt held back by the carriage never back-drives the rotor (pose p5_bolt_held).
- DEVIATION: extra variable keylock_ball (detent ball pushed back by the rotor rim) with relation 0.6*min(1, 3*abs(sin(key_turn*pi/90))); it is 0 at key_turn 0 and 90.
- REQUEST: meridian — with the key turned back while the slider is away from 0 the bolt extends fully (tip X 103), so the keel needs ramped Y-ends (45 deg, at least 3.5 mm deep in X) that push the bolt back (tip chamfered 0.5 mm) so it snaps into the Ø3.5 hole when the slider returns to 0.
- REQUEST: compass — keep Z 41.0..42.5 clear (dial's dished centre, post flange) where the star cap swings: the cap sweeps up to 19.1 mm from the compass centre (inside the Ø41 dish), within X 51.0..70.5, Y 118.5..143.7 about CAP_PIVOT (CX, CY + 6.5); post top flat at Z 41.0; Ø2 x 3 press-fit hole at CAP_PIVOT as in layout.
- REQUEST: compass — bracket underside flat over X 49..99.25, Y 111..140 (it is the lid of the bolt channel and of the rotor), with M2 screw holes at (51.3, 125), (59.6, 137.6), (68.4, 137.6) and two for the bolt guide at X 92; the 10 x 5 keyway runs through it at the compass centre.
- Service override (design rule 3): with the back skin unclipped, push a Ø1.5 mm steel rod (or a 1.5 mm hex key) up through the Ø2 hole in the tray floor at X 81.5, Y 120; its tip rides a ramp in the bolt carrier and withdraws the bolt 5 mm when it is 11.5 mm past the floor's outer face (Z 2.5), the bolt clearing the keel from 9 mm on, and it stops against the carrier at 11.9 mm, with or without the key; pull the rod out and the spring re-extends the bolt. The hole is returned as a tray_cut.
- The star cap is held down only by the closed leaf above it, as the face allows nothing above Z 42.5.
- Print orientations — housing floor-down (outer ward shelves stepped to 1.5 mm overhangs), rotor top-down, carrier on its plate, key flat, cap top-up; no supports.

### reels (31 parts)

- FLAW: the spec puts a 14 mm letter ring on a hub at 15 mm pitch, which leaves 1 mm between rings, so neither the bar tabs nor the detent balls can reach the hub (a ring is a closed annulus, and a bar threaded inside the rings would have to pass through every hub). FIX: each hub carries a Ø20 flange (4.35 mm, keyway and ten detent notches) and a 2.25 mm tab slot beside its ring, so the letter ring is 8.4 mm wide (faces 7.8 x 8.4 mm) and a dark flange shows between rings in the window.
- FLAW: a bell crank driven straight by the bar end needs an input arm about 18 mm below the pivot to turn 4 mm of bar travel into a 4 mm hook release without swinging the hook into the door cavity's head wall (Y 210), and the partition window gives only ~7 mm. FIX: the bar end carries a cam (slope 0.52, 2.4 mm rise) that lifts a follower nub 12 mm out along the pawl arm, so the pivot can sit 28 mm from the hook and the hook swings only ~8.6 deg.
- DEVIATION: with layout's REEL_Z 29.4 and a 24 mm decagon the ring tops sit at Z 41.4, 1.1 mm below the face (not 0.5 mm); a corner passing the top reaches Z 42.02.
- DEVIATION: layout's comment says TARGET REGIA is faces 7, 1, 2, 4, 0, but 'I' is RING[3]; the model follows RING.index (faces 7, 1, 2, 3, 0), as layout.POSES does.
- DEVIATION: the hub stack takes the bar spring's ~3 N axially: each hub's ring-seat end bears on the next hub's core (R 3.2-6) and the last on the right bearing block, giving about 4 N.mm of drag against a detent of about 14 N.mm.
- DEVIATION: the letter ring is a light press fit on the hub's ten-tooth spline (modelled size-for-size); it is re-coded by pulling it off and turning it, because nothing else can hold it axially without blocking the tab.
- DEVIATION: the spring opens the lock, so after solving the reels are held by the tabs in the keyways. Reset: with the door open press the pawl's hook toward the tail (the cam drives the bar back), roll any reel, let go, then close the door, which re-latches over the hook's ramp.
- DEVIATION: the bar's left end leaves its guide slot in the left bearing block after 2.75 mm of travel (the slot cannot be longer: the envelope ends at X 34 and tab 1 starts at X 37.45); past that the tabs in the keyways guide that end. To re-enter on reset, the bar end has a 1 mm x 45 deg lead-in chamfer all round and the slot's +X mouth a matching 1 mm chamfer, so an end up to 2.25 mm off line is still caught.
- DEVIATION: the detent balls ride 0.82 mm outward between clicks; the model shows them seated, so poses with a reel between letters show the ball inside the flange (selftest poses the ball for those angles).
- REQUEST: compartments: the door striker's tab must stay below Z 31.0 and must not reach -X of X 143.5 near the pin, because the pawl's hook finger hangs to Z 31.25 just +X of the pin and its arm passes over the pin at Z 37.25 (met by compartments.py as built: tab X 143.5..154.5, Y 200..208, Z 26..31).
- REQUEST: compartments: keep the door cavity clear of X 137..142.5, Y 196..201, Z 30..40 (bar stop) and of the pawl's swept area, Y 201..209.5 near the head end wall (met as built; the selftest swings the real door 0..100 deg past the released pawl).
- DEVIATION (fastening): every hanging part is held by screws down through the face plate, countersunk flush with the instrument face, into a pilot hole in the part (M3: Ø3.4 through, 90 deg countersink Ø6.4, Ø2.5 pilot; M2: Ø2.4, Ø4.0, Ø1.6 pilot); returned as face_cuts. Left bearing block M3 at (39.5, 193.0) and (37.5, 227.0); right bearing block M3 at (115.0, 193.0) and (115.0, 227.0); pawl hanger M3 at (123.5, 203.0) and (125.0, 211.5); bar stop M2 at (139.75, 198.5). The 3 mm bearing blocks were too thin for a pilot, so each carries two pads under the face plate (Z 36.25..40, over the bar and beyond the window's head edge); the bar stop grew to X 137.25..142.25.
- DEVIATION (service override, design rule 3): with the back skin off, push a Ø1.5 x 30 mm steel pin up through the Ø2 hole in the tray floor at (125.0, 203.5) (returned as a tray_cut); a guide in the pawl hanger (Z 15..24.25) leads it to a 45 deg fin under the pawl arm, and pushing until the tip meets the arm (tip at Z 26.6, 26.6 mm above the floor's outside) swings the pawl past its release angle whatever the reels show, and the door springs open. The pin never touches the reels or the bar.
- REQUEST: shell: continue the Ø2 override hole at (125.0, 203.5) through the back panel / clip-on skin under the back-cover label.
- Print note: the pawl prints flat but its hook finger hangs from the upper arm and needs a support under it.

### meridian (17 parts)

- FLAW: the written spec has the pin's last 2 mm trip the catch, and layout's post top at Z 25.5 under a 4 mm latch plate (Z 26..30) with the pin resting above it leaves only about 2.2 mm of the 7 mm for the arm, which against a catch with 2 mm engagement releases with no margin. FIX: the arm is pushed through a Ø2 steel transfer pin standing on the arm's top face and guided in the plate's through-hole and a sleeve; the pin meets it after 2.8 mm and pushes it 4.2 mm, rocking the shaft 7.04 deg.
- FLAW: a straight post on the arm cannot reach into the plate, because its top swings about 1.9 mm toward the tail over a 4 mm stroke while the neighbouring blind holes leave only 2.3 mm between them. FIX: the transfer pin sits on the arm top 5 mm above the axis, where the contact only drifts 0.6 mm and the pin itself never moves sideways.
- FLAW: a vertical tooth face touching the pin on its centreline sits 19 mm above the rock axis, so it swings about 2.3 mm toward the tail as it drops and would drag the drawer in against its spring before letting go. FIX: the tooth face is tilted 28 deg so its normal at the contact passes through the rock axis (contact 0.75 mm below the pin centreline, 2 mm engagement measured vertically); the drawer spring gives no torque on the shaft and the face slides off the pin, pinching it by at most 0.02 mm.
- FLAW: 10 x 10 arms rocked down 7 deg would put the arm tips 1.6 mm into the tray floor. FIX: both arms taper underneath from Z 6 at the bar to Z 10 at the tips.
- FLAW: layout's keel (Z 18..40) leaves 0.25 mm of wall under a Ø3.5 bolt hole at Z 20. FIX: the keel runs down to Z 17.05 for a 1.2 mm wall (inside the envelope).
- DEVIATION: the latch plate starts at X 102.75 instead of 104 (still 0.25 mm clear of the keel) to carry the detent notch row: a 90 deg V notch, 1.2 mm deep, at every click, for the Ø3 steel ball at X 104.
- DEVIATION: the right arm's post is replaced by the steel transfer pin (meridian_follower, own node driven by `rock` at 0.5969 mm per degree) and a sleeve hung under the plate; the pin presses the arm at ROCK_RIGHT_TIP.
- DEVIATION: the left saddle base stands on the tray floor (Z 4) and is held by two M2 x 6 self-tapping screws up through the floor from the back (tray_cuts: Ø2.4 holes at X 36.6 and 39.4, Y 176); M3 does not fit, since under the Ø8.4 journal bore there is only 2.8 mm of material in a 6 mm wide block, and two screws also stop the saddle turning. The cap is screwed to the base (screws not modelled).
- DEVIATION: the latch-plate frame is screwed down through the face plate with four M2 countersunk self-tapping screws at X 123.4, Y 90, 128, 152, 174 into two flanges X 122..125 (Y 82.5..135.5 and 144.5..181.5, clear of the shell's bosses); face_cuts carry the Ø2.4 holes with 90 deg countersinks Ø4.0 at the face. M3 does not fit: a 3 mm flange cannot hold an M3 pilot, and an M3 countersink (Ø6) would break into the slot edge at X 121; the M2 countersink rim stays 0.4 mm from the slot edge.
- SERVICE OVERRIDE (rule 3): with the back skin off, push a Ø1.5 pin (a straightened paper clip) straight up through the Ø2 hole in the tray floor at X 45, Y 180.2: it lifts the head side of the rock shaft's bar, 4.2 mm beyond the axis, so the shaft rocks the same way as the plunger drives it and the tooth drops. About 0.25 mm of push frees the drawer and 0.48 mm gives the full rock; the return spring needs roughly 10 N at the pin. Pushing up under either arm would lift the tooth instead, so the hole is on the far side of the axis.
- REQUEST: shell: put a matching Ø2 hole (or a hole under the label) in the back skin at the override hole, and apply meridian.tray_cuts (two Ø2.4 saddle screw holes and the Ø2 override hole) to the tray floor.
- REQUEST: keylock: keep X 99.25..103.5 clear above Z 16.8 for Y 76..182 apart from the bolt itself (the keel and its cheek sweep it); the bolt tip at X 103 stays 0.25 mm clear of the latch plate.
- DEVIATION (keylock request): the keel is 14 mm long (Y 113..127 at 0 deg) where the bolt runs, thickened under the latch plate to X 103.25 (Z 17..25.5), with a 45 deg ramp on each Y end facing the bolt, 3.75 mm deep in X, so a bolt left extended is pushed back as the slider returns and snaps into the keel's hole at 0 deg; the keel above Z 30 stays 15.5 mm long.
- REQUEST: shell: apply meridian.face_cuts (26 tick inlay pockets 0.4 mm deep, X 99.2..102.6) to the face plate.
- Rock relation for the viewer: rock = max(0, plunger - 2.8) * 1.6752 deg/mm with the slider at +12 deg (rock stays 0 at every other click); the follower node follows `rock` by itself.

### compartments (37 parts)

- FLAW: layout puts the door hinge (DOOR_HINGE x 155.75) on the centre of a 2.5 mm wall, so a Ø3 pin would stand 0.25 mm proud of the fore edge and the door could not wrap any material round it. FIX: the hinge axis is at x 155.0 with a Ø2 steel pin (Ø2.4 bore, 0.8 mm skin to the page edge, Ø4.8 barrel bulging into the cavity); the door rides on its own node comp_door about that axis, and node `door` is unused.
- REQUEST: layout should move DOOR_HINGE to x 155.0 and call it a Ø2 pin, so node `door` matches comp_door; nothing else changes (the door striker stays at x 146, y 204).
- FLAW: an outward door hinged inside the wall thickness sweeps its hinge end back through the fixed wall past 90 degrees, so a plain rounded end cannot open 100 degrees. FIX: the swept volume of the door's hinge end (plus 0.25 clearance) is cut from the fore wall's end and the cavity end wall (tray_cuts), which leaves a gap at the fore edge next to the hinge (see selftest for its size).
- DEVIATION: the hinge pin is pressed into the wall strips above (Z 37.25..40) and below (Z 4..4.75) the door opening plus two small glued pads (pin Z 4..40, captive between floor and face plate), not into the floor, to stay inside the envelope.
- DEVIATION: the tail drawer's front panel runs up to Z 39.75 (the tub stops at 34.25 as layout says) and the tail wall is open to the face plate, because the tail striker stands to Z 38.5 and would otherwise hit the wall above a 34.5 opening; the seam then sits on the tray/face-plate joint.
- DEVIATION: the spine drawer's front panel is widened to x 31.75 so the striker leaves through the panel's own opening instead of a visible notch in the head page edge.
- DEVIATION: the tail striker's pillar stands 0.3 mm proud of the drawer's rear face (y 71.3), because the pin at y 69 leaves only 0.5 mm of skin behind it at y 71.
- DEVIATION: plungers ride on clamped stretch nodes (the only clamped motion kit offers); the hidden part inside each tube stretches, the visible nose moves exactly with the compartment for the spring's stroke and then stops. Collision checks see them at rest; selftest checks them extended.
- REQUEST: shell, apply Module.tray_cuts: tail opening X 9.85..150.15 Z 4..40, plunger hole in the tail-zone wall, head opening X 5.5..32 Z 4..38.5, striker slot in the spine partition Y 138..234.5 Z 28..32, hinge relief, hinge-pin holes.
- The soft stop of the tail drawer is a Ø3 steel ball in each rail riding in a track in the drawer side; the track ends in a 27-degree ramp just past 60 mm, so the drawer stops at 60 and pulls free with a firmer tug.
- The spine drawer has no runners of its own: the channel walls (tray side wall and partition) guide it with 0.15 clearance each side (D46; was 0.25).
