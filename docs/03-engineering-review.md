# Engineering Review — *The Missing Professor* mechanisms

*v1.1 · 2026-12-08 · Desk review only. Nothing has been printed, so every finding comes from reading the concept doc (§4–5), the deck, the demo code and the parameters, and working the geometry and forces by hand. None of it is verified on hardware.*

**Status (v1.1): every finding below now has a fix written into the design, except G2 (reel-letter colouring), which you set aside.** The fixes are decisions D30–D41 in the [decision log](decision-log.md) and are described in §4–5 of the [concept doc](01-concept-evaluation-and-roadmap.md). They are fixes on paper: none is proven until its rig is printed. The findings are kept below as written, as the record of why each change was made.

| Finding | Fixed by |
|---|---|
| B1 keyhole and axle | D32 hollow post |
| B2 compass release | D33 drive cam + two wheels |
| B3 map lock | D31 magnetic lock, soft pull (the review's presence-pin option was not used) |
| B4 meridian sweep | D34 decoy holes |
| B5 routing under the compass | D34 rock shaft round the head side |
| B6 control height | D30 flush controls |
| G1, G3 reels | D36 |
| G2 reel-letter colour | **Open**, by your instruction |
| G4 cipher disc | D35. Correction to the finding: gold on bronze works out at about 2.7:1, not as bad as gold on tan (1.1:1), but still too low. Dark brown, which this review suggested, is no better (2.4:1), so the outer alphabet went onto paper instead |
| G5, G6, G8 detents, catches, tolerance chain | D37 |
| G7 magnets | D38 |
| G9 hinges | D39 |
| G10 leaf override | D41 |
| Medallion, map paper, tile parity, spine-drawer wording | D40 and concept doc §4 P1, P6 |

**Question asked:** does each step's mechanism have sound engineering, and will it work in the real world?

**Short answer:** the principles are sound. Every lock is a known mechanism, and the puzzle logic checks out (cipher arithmetic, the dial's turn sequence). But six places in the current spec won't work as written, and need a design change before CAD:

1. The compass has a 6 mm axle through its centre *and* a keyhole in its centre (P2/P5).
2. The compass release can't run off a light fence spring (P2).
3. The P1 comb can't tell an empty cell from a correct tile, and its notch code can't exist as described.
4. The meridian can be solved by pressing while sliding, without the star chart (P6).
5. The planned linkage route under the compass collides with the P5 lock.
6. The thickness stack leaves no height for the dial, reels or slider knob under the closed leaf.

Ten smaller gaps follow. Each needs a decision, not a rethink.

Severity: **Blocker** = won't work as specified · **Gap** = works once a missing detail is specified · **Check** = verified, no change.

---

## Blockers

### B1. Keyhole and axle both in the compass centre (P2 + P5)

**Problem.** §4 P2 puts the wheel pack on "a 6 mm steel or PETG axle", and the parameter file has `AXLE_D = 6.0` for the compass. P5 puts a keyhole under the centre cap. Both can't be there. Also, if the keyhole turned with the dial, the key would meet the wards at a different angle every time, depending on where P2 left the dial.

The two documents also disagree about the cap. §4 says it "rotates freely", but a cap rotating about the dial centre can't uncover a hole at that centre. The deck and demo say it "pivots aside", which works.

**Fix (this is how real safe locks are built).** Use a **fixed hollow wheel post** instead of an axle. The dial is a ring that turns around the post, and the wheels ride on the outside of the post. The keyhole is in the post's top, so it never rotates. The star cap pivots on a pin set off-centre in the post's top. The key goes down the bore to a warded lock at the bottom of the post, on the lower level.

**Sizing.** For a flat 4 mm key with a ~5 mm bit, the keyway is about 5 × 10 mm. That makes the post about 14–16 mm outside diameter, so the wheel bores grow from 6 mm to about 16 mm. The key needs to reach about 25–30 mm deep. That's fine.

**Knock-on.** The lower level under the compass is now taken by the P5 lock. See B5.

### B2. What actually pulls the tail-drawer catch (P2)

**Problem.** The demo opens the drawer the moment all three gates line up: the fence drops and that is the release. A real fence is held by a deliberately *light* spring, which is the doc's own defence against feeling the combination. The drawer catch, though, is preloaded by the drawer's pop spring. With a ~5 N pop spring and PLA-on-PLA friction (μ ≈ 0.3), the catch needs ~1.5 N to slide, and a light fence spring can't supply that. Making the fence spring stronger brings back the manipulation problem.

**Fix (the real safe architecture, which §4 half-describes).** Fix a **drive cam** to the dial. Put two **floating wheels** behind it, plus a **lever** that carries the fence and has a nose riding on the drive cam's rim. The rim holds the fence off the wheels. When both wheel gates are aligned, the nose can drop into the cam's notch, and then the **player's torque on the dial** pulls the lever and the catch. Put a hard stop for the lever in the chassis, so over-turning loads the chassis and not the fence (design rule 2).

**Consequences to accept:**
- The turn sequence on the leaf ("three right / left once past / right to the last") only works for this layout: one wheel fixed to the dial and two floating. I checked it against the demo's lost-motion model (170° each side, which is realistic pin geometry), and it opens at NE, S, W. A standard three-floating-wheel safe pack would need 4 / 3 / 2 turns, and the printed note would be wrong. **Write "drive cam + 2 floating wheels" into §4 so nobody builds the other one.**
- The third bearing (W) is where the cam's notch sits. That is fixed by geometry, though it can still be re-indexed on the spline for clue packs. A player with NE and S right who keeps turning right will reach it anyway. That's fine for a game.
- Place the notch so the pull happens during the last click *into* W. Otherwise players stop at W, nothing happens, and the note never told them to keep turning.

### B3. The P1 comb's logic (sliding map)

Three separate problems:

- **The notch code can't exist as written.** §4 says "each tile's back carries a unique notch code: a notch at one of three positions". With 8 tiles and 3 positions there are only 3 codes, so tiles must share them, and wrong tiles would pass. The version that works: the three bottom-row tiles each get a notch at a *different* position, and the other five tiles get **no notch**. A rigid one-piece bar then rises only when all three correct tiles are in place, in order.
- **An empty cell always passes.** No notch or comb design can tell "correct notched tile" from "no tile": a tooth under the gap rises just as freely. So the gap plus the two other correct tiles in the bottom row opens the leaf. The demo hides this, because it checks the tile IDs directly. Random play passes through that state roughly once in every 170 positions, so some players will open the leaf early. Fixes, cheapest first:
  - (a) Accept it, and stop claiming partial solves can't open it.
  - (b) Add a spring-loaded presence pin per bottom cell. Any tile pushes it down, and the bar can't move unless all three are down.
  - (c) Use the magnetic fallback, which needs a tile physically present.
- **Load path.** As written, DRAW *is* the comb, so a yank goes straight into thin teeth and tile backs, which breaks rule 2. Make the teeth only *select height*: the bar rises when all three teeth find notches, and in its low position its edge sits against a stop in the leaf frame. The notches then need to be channels open to the tile's lower edge, so the raised bar can slide out.

**Two corrections to the doc:**
- Checking only the bottom row does **not** "force a near-complete solve". It forces 3 of 8 tiles; the top 2 × 3 can stay scrambled (the demo even says so).
- The fallback text says the compass-star tile's "home corner", but D28 moved the star to the **centre** tile. A magnet latch at the centre needs a ~70 mm linkage out to the leaf edge.

**Also unverified:** whether tiles, the undercut channel grid that keeps them captive, and the comb bar fit in **9 mm**. My stack is 4 mm tile + ~3 mm channel and lip + ~1.2 mm floor = 8.2 mm before the comb. Expect 10–12 mm, and draw this cross-section first.

### B4. The meridian can be solved without the chart (P6)

**Problem.** "Pressing in is blocked everywhere except at the gap" is the textbook brute-forceable lock. A player who **presses while sliding** feels the pin drop into the gap within two seconds, without the star chart. Players do this instinctively with any slider.

**Fix.** Combine three things:
- Detents every 2°, so the slider sits at discrete positions.
- When pressed, the carriage engages a rack, so it can't slide while held in.
- Every position presses in the same distance (decoy gaps), and only +12° continues far enough to trip the catch.

Brute force then costs ~25 deliberate press-and-release tries instead of a sweep. That's acceptable for a game.

**Geometry check (passes).** 90 mm of travel over 50° is 1.8 mm/°, so minor ticks are 3.6 mm apart. A 3 mm pin in a ~5 mm gap rejects the neighbouring ticks with ±1 mm to spare.

**Related (P5).** While the slider is locked, the player's push and slide force goes into the warded lock's bolt. Make the bolt a **steel pin sliding in a bore in the chassis**, so the load path never touches the cam.

### B5. Lower-level routing collides under the compass

§5 routes the slider-to-spine-drawer bar "on the lower level under the compass". After B1, that space holds the P5 lock and its bolt to the slider. P2's lever also starts there.

Depth check: 37 mm cavity − ~20 mm wheel pack − 1.5 mm floor leaves ~15 mm, and that has to fit the ward chamber, the bolt, the P2 lever and the P6 bar. **Route the P6 bar around the compass, on the head side or the tail side, not under it.** The planned 2D layout (§5 "next step") should check exactly this.

### B6. No height for the controls under the closed leaf

The thickness stack (§5) puts the 9 mm leaf directly on the 2.5 mm face plate. But the dial needs a grip, the star cap sits on top of it, the reels have to be rolled by a thumb, and the slider needs a knob. As specified, every one of them must be **flush with or below the face-plate surface**, or the leaf won't close.

Pockets in the leaf's underside aren't a way out: the tile mechanism fills most of the leaf.

**Options:**
- Recessed controls: the dial turns in a well with a knurled or dimpled flush rim, and the reels sit below a window lip. Feel is worse, but it fits.
- Add 3–4 mm to the stack. The book goes to ~60 mm, or the cavity shrinks.

Decide this before the compass rig, because it sets the dial's shape.

---

## Gaps (work once specified)

| # | Area | Issue | Recommendation |
|---|---|---|---|
| G1 | P4 reels | Nothing says what moves the locking bar once REGIA is set. "Dial it and the door opens" implies a spring | A steel spring pulls the bar. It must beat the door catch's friction (~1.5 N), and that only adds a trivial ~5 N·mm of drag per reel. Write it in |
| G2 | P4 letters | Five reels with ten faces each can't get a colour layer swap in any print orientation. The concept doc says "print on their side, gold swap layer"; tolerances.md says "axle vertical, no swap". They contradict each other, and both fail | A printed vinyl or paper letter band (as D21 does for other fine detail; laminate it against thumb wear), or engraved letters with a wipe-in fill. Coupon C5 should test the band |
| G3 | P4 material | "Bronze reels" means silk PLA, which has weaker layer adhesion, on the part whose notch the bar spring loads. §5 says PLA+ for reels, §4 says bronze | Notched hub in PLA+ or PETG, bronze only on the outer letter ring. The two-part re-codable reel already gives you this split |
| G4 | P3 disc | "Gold A–Z on a bronze outer ring" is two metallic silks of similar lightness, so it repeats the D25 problem (gold on tan, 1.1:1) | Engraving Brown letters, or the outer alphabet on paper as well. Also: a Ø60 disc in a 62 mm drawer interior leaves 1 mm a side, so drop to Ø56 |
| G5 | Detents | Dial and reel detents are PETG flexures under constant preload. The doc bans constant-load *PLA* flexures, but PETG also relaxes, especially after a hot truck | Steel ball + steel spring detents (balls and springs are already on the shopping list). Steel fence spring too |
| G6 | Catches in heat | Three compartments ship preloaded against catches for weeks. "PETG catch" covers one face, but the hook on the PLA drawer, door or spine drawer is the other | Make both contacting faces PETG or steel (a pressed-in steel pin on the PLA part). The hot-car test in §9 should run with the springs preloaded |
| G7 | Magnets | "Fully enclosed" (D6) means a print pause per magnet layer. That makes the tray or leaf plate attended, which contradicts "run the tray overnight" (§7) | Put magnets only in parts already printed attended (covers), or seal pockets from behind with a printed cap glued at assembly |
| G8 | Tolerance chain | Catch engagement is ~1.5 mm against a ≥3 mm release travel, so 1.5 mm margin. A 234 mm PLA tray shrinks and warps ±0.3–0.5 mm | Mount each lock and its catch on the **same part** (the face-plate underside or a sub-plate), or give each linkage a slotted adjustment screw |
| G9 | Hinges | The spine is rigid and 56 mm tall, so the opened cover can't lie flat like a real book. It droops from the top hinge to the table at ~20°. The 9 mm leaf's hinge nests just under the cover's hinge, and nothing specifies either | Define the open rest position (a stop, or rest on the table) and put the leaf's pivot at its top face so it clears the cover barrel. Do it in the dummy-book shelf print (§6 step 2) |
| G10 | Service overrides | Overrides are planned through the back cover, but the leaf latch sits on the front side of the stack | Design the leaf's override separately: a plunger inside the tray that pushes the latch pin out of its socket |

**Smaller items:**
- **Medallion fit.** Ø32 standing on edge in a 34 mm-deep spine drawer leaves ~32.8 mm inside, so ~0.4 mm a side. It will catch; use Ø30.
- **Map paper.** The map paper on the tiles will peel at the edges from tile-to-tile rubbing. Set it into a 0.3 mm recess.
- **Assembly.** Tiles must go in at solvable parity: insert them solved, then scramble by sliding. Add this to the SOP.
- **Spine-drawer wording.** "Lifts" is only literal when the book is standing. During play the book lies flat, so the spring pushes the drawer sideways out of the head by its stroke (20–30 mm from a kit spring), and the player pulls the rest.

---

## Checks that passed

- **P2 turn sequence vs real pickup.** With one wheel fixed to the dial, two floating wheels and ~340° of reversal lost motion, "3 right to NE, left once past to S, right to W" sets all three. The demo's model (`LOST = 170`) agrees. With 16 positions, a click is 22.5°, which is ~9.8 mm of arc at 25 mm radius. That makes gate tolerance very forgiving compared with a 100-number safe, so **PROVEN** stands.
- **P3 cipher arithmetic.** With inner A under outer R, AMLZI → R E G I A (each inner index i reads outer i + 2). With the default alignment, AMLZI → PCEGY. Both match the docs.
- **P4 principle.** Cryptex- and luggage-style printed locks are common, and 10⁵ combinations is enough. A bar travel of one tab width (~3–4 mm) meets the ≥3 mm release convention.
- **P5 key.** Printed flat, the key's outline carries the ward cuts in the print plane, which is the accurate orientation. A 4 mm PETG shank easily takes a quarter-turn's torque.
- **P6 pop.** A 3–5 N spring gives a lively 20–30 mm pop, and ~1.5 N to release the catch is easy for a thumb.
- **P1 solved state.** The gap ends top-left (demo `tiles[i] === i`), so the solved bottom row is full, which the comb needs.

---

## What this changes in the prototype order (§6)

The order holds. Add three things to the rigs:

1. **Compass rig:** build it on a hollow post with a dummy keyway (B1), with a drive cam and two wheels (B2), in a flush-dial shape (B6).
2. **Sliding-map rig:** draw the 9 mm cross-section first (B3). Test the empty-cell case on purpose.
3. **Linkage plan (§5 next step):** route P6 around the compass (B5), and mount catches on the same part as their locks (G8).

All three are now in §6 of the concept doc.
