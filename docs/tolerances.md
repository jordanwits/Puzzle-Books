# Tolerance Results

Record what you observe on the printed coupons. The winning values go into `cad/params.py`.
Note the filament (brand, type, colour, batch if known) for every test. Results change between filaments.

Printer: Bambu Lab P2S · Nozzle: 0.4 mm · Default layer height: ____

## How to print

| Plate file | Contents | Settings |
|---|---|---|
| `plate_main_1.3mf` | C1 slide, C2 rotate, C3 hardware | Your normal PLA profile, 0.16 or 0.20 mm layers, no supports |
| `plate_relief_swap_1.3mf` | C4 relief | Face up. Add a filament change at **Z = 2.0 mm** (Bambu Studio: right-click the layer slider > Add pause / Change filament). Green base, gold relief |
| `plate_page_block_1.3mf` | C6 page block | Cream PLA. Print **three times**, at 0.12, 0.16 and 0.20 mm layer height |
| `plate_pages_reels_1.3mf` | C6b grooved page blocks (8), C5 reels in Sitka Bold | **0.20 mm layers, first layer 0.20** (the grooves sit on 0.20 mm layer boundaries), no supports, seam at the back. Remove any pause left over from another plate |
| `plate_tile_bed_1.3mf` | C7 map tile bed: tray, fore-edge rail, 8 tiles | Your normal PLA profile, 0.20 mm layers, no supports. Matte PLA if you have it (the book's tiles are matte; silk and glossy slide differently). Under 130 g |
| `plate_snap_lip_2_1.3mf` | C8b snap lip with slot clearance: 3 frame strips + 3 plates | Your normal PLA profile, 0.20 mm layers, no supports. Leave the parts as placed: the frame strips are upside down on purpose |

## C1 Sliding fit (clearance per side, mm)

Filament: PLA, Bambu Studio "PLA Basic" profile (brand and colour not noted) · 0.20 mm layers · Standard speed · printed 2026-12-09

| 0.10 | 0.15 | 0.20 | 0.25 | 0.30 | 0.40 |
|---|---|---|---|---|---|
| G | play | more play | more play | more play | most play |

Use: **J** jammed · **T** tight (slides with force) · **G** good (free, no rattle) · **L** loose (rattles)

0.10 was the best fit: it slides freely with the least play and never jams. Every larger slot has more play than the one before it. 0.10 is also the smallest slot on the coupon, so the test doesn't show where sliding would start to bind.

→ `CLEAR_SLIDE` = 0.10 on this coupon (PLA, 28 mm channel). Applied to the book model (D46) as `layout.CLEAR_SHORT` = 0.10 for short sliders and `layout.CLEAR_LONG` = 0.15 for the drawers and the meridian slider. Confirm both with a PETG reprint of this coupon before printing mechanism parts.

## C2 Rotating fit (6 mm pin, clearance per side, mm)

The reels turn on a 6 mm steel axle. The compass turns on a 16 mm printed post (D32); start it from the same clearance and adjust on the compass rig.

Filament: PLA, Bambu Studio "PLA Basic" profile · 0.20 mm layers · Standard speed · printed 2026-12-09 · tested with the printed C2 pin

| 0.10 | 0.15 | 0.20 | 0.25 | 0.30 | 0.40 |
|---|---|---|---|---|---|
| jams | tight | good: slides in, turns freely, minimal play | | | |

The 0.25, 0.30 and 0.40 holes weren't reported; they're presumably looser.

→ `CLEAR_ROTATE` = 0.20, which matches the model's current `layout.CLEAR_ROT`, so the model doesn't change. This was tested with a printed pin. The reels turn on a steel axle, so check the 0.20 hole with a 6 mm steel rod when you have one.

## C3 Hardware

Each row is tagged at its left end: D3, 6x3, INS, 4x2, D2, 3x2, M3, M2.

| 3 mm steel dowel hole | 2.9 | 3.0 | 3.1 | 3.2 | 3.3 |
|---|---|---|---|---|---|
| Fit (press / snug / slip) | | | | | |

| 6×3 magnet pocket | 6.0 | 6.1 | 6.2 | 6.3 | 6.4 |
|---|---|---|---|---|---|
| Fit (press / glue / loose) | | | | | |

| M3 insert hole (insert brand: ____) | 3.8 | 4.0 | 4.2 | 4.4 |
|---|---|---|---|---|
| Result | | | | |

| 4×2 magnet pocket (map lock, D31) | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 |
|---|---|---|---|---|---|
| Fit (press / glue / loose) | | | | | |

| 2 mm steel dowel hole (slider plunger, D34) | 1.9 | 2.0 | 2.1 | 2.2 | 2.3 |
|---|---|---|---|---|---|
| Fit (press / snug / slip) | | | | | |

| 3×2 magnet pocket (tiles, D45) | 3.0 | 3.1 | 3.2 | 3.3 | 3.4 |
|---|---|---|---|---|---|
| Fit (press / glue / loose) | | | | | |

The screw pilots go through the plate. Use the screws from the kits: M3 × 8 and M2 × 8 flat heads (both kits are machine screws, which cut their own thread in the pilot). Drive each one in fully, back it out, and repeat five times (each is a service cycle), then judge. The shopping list (§6) uses the M3 row to decide whether thread-forming screws can replace the 11 heat-set inserts. That test asks for a Ø7 boss, and a flat plate grips better than a boss, so treat a pass here as promising, not final.

| M3 screw pilot (book uses 2.5) | 2.3 | 2.5 | 2.7 | 2.9 |
|---|---|---|---|---|
| Drive (hard / firm / easy) · holds after 5 cycles? (Y / N) | | | | |

| M2 screw pilot (book uses 1.6) | 1.4 | 1.6 | 1.8 | 2.0 |
|---|---|---|---|---|
| Drive (hard / firm / easy) · holds after 5 cycles? (Y / N) | | | | |

Pick the largest pilot that still holds firmly after five cycles. A pilot that cracks the plastic or needs real force to drive is too small. The mechanism parts are PETG, so repeat these two rows on a PETG print before you settle the numbers.

→ `CLEAR_PRESS_PIN3` = ____ · `MAGNET_POCKET_D` = ____ · `INSERT_M3_HOLE_D` = ____ · `MAGNET_S_POCKET_D` = ____ · `CLEAR_PRESS_PIN2` = ____ · tile pocket (leaf.py `TMAG_D`) = ____ · M3 pilot = ____ · M2 pilot = ____

The tile pocket and the two pilot sizes aren't in `params.py` yet: each module sets its own (`TMAG_D` in leaf.py; `pilot` in leaf.py, reels.py and compass.py; meridian.py cuts its own M2 pilots). When you have results, they move into `params.py` and the modules read them from there.

Every magnet pocket gets a glued cap at assembly (D38), so a slip fit that needs glue is fine. A fit so tight that the magnet chips going in is not.

## C4 Gold relief legibility

Readable at arm's length? Clean edges? Did the swap line land exactly at the relief?

First print (2026-12-10, Georgia, 4–7 mm): rejected. Georgia's hairline strokes and serifs are thinner than one printed line, so the letters broke up. The coupon now uses **Sitka Bold** (Sitka Small Bold, a Windows font) at 5–8 mm; `cad/tools/font_check.py` measures how much of each font's lettering is too thin to print. Sitka's licence for a product you sell still needs settling before final art.

| Font size ↓ / Relief height → | 0.4 | 0.6 | 0.8 |
|---|---|---|---|
| 5 mm | too small: letters disconnect | too small: letters disconnect | too small: letters disconnect |
| 6 mm | good | good | good |
| 7 mm | good | good | good |
| 8 mm | good | good | good |

Second print (2026-12-10, Sitka Bold, 0.20 mm layers, filament swap at 2.0 mm): **6 mm is the smallest raised lettering that prints whole**, at every relief height. 5 mm fails at every height, matching `font_check.py`, which measured most of a 5 mm Sitka letter as thinner than 0.8 mm. Relief height: all three print cleanly; **0.6 mm chosen** (D47), the height the cover and spine already use.

## C5 Letter reels

- Raised (0.4 mm) legibility: ____
- Engraved (0.6 mm) legibility: ____
- Fit on the 6 mm pin from C2: ____
- The first reels (plate_main_1, 2026-12-09) had Georgia letters; they are reprinted in Sitka Bold on `plate_pages_reels_1` (D47). Judge the Sitka pair.
- **Open issue:** reels print with the axle vertical, so their letters can't be coloured by a layer swap. Contrast comes from relief and shadow only, or from a different method (paint fill, an inserted letter band). Decide after seeing these.

## C6 Page edges

| Layer height | Looks like pages? (1–5) | Notes |
|---|---|---|
| 0.12 mm | no | layer lines barely visible unless looked at very closely |
| 0.16 mm | no | same |
| 0.20 mm | no | same |

Printed 2026-12-10 (0.12 alone; 0.16 and 0.20 together, side by side, seam at the back). **Plain layer lines don't read as pages at any of these heights**, so layer height doesn't buy the page look and the tray can print at 0.20 mm. The page effect has to be modelled: see C6b.

→ Page-edge layer height = 0.20 mm if C6b's grooves give the page look (this drives print time; see concept doc §7)

## C6b Grooved page edges

Eight 34 × 16 × 20 mm blocks. The front and both ends (the three page faces of a book block) carry horizontal grooves one 0.20 mm layer tall; the back is plain. The label on top is line spacing × groove depth (mm). RANDOM mixes spacings of 0.4–1.2 mm and depths of 0.1–0.2 mm, like real paper; PLAIN has no grooves.

| Block | Looks like pages? (1–5) | Notes |
|---|---|---|
| 0.6x0.1 | | |
| 0.6x0.2 | | |
| 0.8x0.1 | | |
| 0.8x0.2 | | |
| 1.0x0.1 | | |
| 1.0x0.2 | | |
| RANDOM | | |
| PLAIN | | |

→ Page-edge groove pattern = ____

## C7 Map tile bed (puzzle 1, no lock)

The full 3 × 3 sliding map at book size, cut from the leaf model (`leaf.py`): 42.7 mm tiles on a 43 mm pitch that lock together on 45° V tongues, with 0.15 mm of clearance on each flank. No magnets and no DRAW lock. Tiles 6–8 have empty magnet pockets. The tile numbers sit where the map paper goes. The coupon is all printed parts and needs no hardware, so it differs from the book in two ways. In the book, the floor is a separate 0.8 mm sheet; here it's part of the tray. In the book, the fore-edge rail is screwed on with M2 screws; here it slides into a slot from the tail end.

**Assembly (rail out).** Hold the tray with the "C7" label toward you: the rail slot is on the right, and the head wall is at the far end. A tile can't be pressed straight down into the bed, because the tongues lock it out, and the tray's outer wall stops it being slid in from the side. **Every tile goes in through the top-right cell, with the cell below it empty.** Lower the tile flat, about 1 mm toward the rail slot and 1 mm toward you, so it drops clear. Then push it away from you against the head wall and left into its cell. Slide it on to wherever it belongs and load the next one the same way. Load the last tile with the gap below it, slide the rail in from the tail end, then move the gap to the top-left. The book's fore-edge rail loads the same way, through the 6 mm rail seat (checked in the model, 2026-12-10).

| Check | Result |
|---|---|
| Tiles go in from the open edge (force? any that won't?) | |
| Slides along the rows (left / right): free / tight / jams | |
| Slides along the columns (up / down): free / tight / jams | |
| Snags at the corners, where a tongue enters a new groove | |
| Rattle or lift: press a corner down, then lift the opposite edge | |
| Book upright and upside down: do the tiles stay in? | |
| A full scramble and solve: does it feel good or like a fight? | |

Printed 2026-12-10, PLA, Bambu Studio "PLA Basic" profile, 0.20 mm layers, Standard speed. You reported that the map tiles "work perfect". The table's separate checks weren't reported one by one. Fill them in if any turn out to need a closer look.

**Loading order that works:** tiles 6, 7, 8 (bottom row), 3, 4 (middle row), then 1, 2, 5. Each tile drops in through the top-right cell and slides to its place. Then slide in the rail and move 5 down, 2 right, 1 right to reach the solved map, with the gap at the top left.

→ Tile flank clearance (`leaf.py` `GAP`, tongue and groove profiles) **stays at 0.15**. The model doesn't change.

## C8 Leaf back-plate snap lip (D44)

First print (2026-12-11, PLA Basic, 0.20 mm): three full-width strips of the leaf frame and back plate, 24 mm long, with lips 0.4, 0.6 and 0.8 mm wide. **No plate went in, at any lip width.**
- **Pegs:** the Ø2 pegs wouldn't go into their Ø2 holes, which the model drew with no clearance.
- **Lip slot:** with the pegs cut off one plate, its 0.4 mm edge still wouldn't go under the lip, though a sheet of paper (about 0.1 mm) would. The model drew a 0.4 mm slot for that 0.4 mm edge, again with no clearance. The lip also sags into the slot as it prints.
- **Assembly:** even printed perfectly, the plate couldn't have gone in. Bowing it about 5 mm to get past the second lip tips its edge about 9°, so the edge needs about 0.5 mm of height under the lip.

Both faults are in the book model too (`leaf.py`), so D44 needs amending once C8b settles the numbers.

## C8b Snap lip with slot clearance

Three frame strips with the model's 0.6 mm lip, each with a groove cut into the frame face under both lips, from the skirt to 1 mm past the lip tip. The grooves are 0.2, 0.4 and 0.6 mm deep (whole 0.20 mm layers, because the groove's floor is a top surface of the upside-down print), which makes the slot 0.6, 0.8 or 1.0 mm for the 0.4 mm plate edge. Both the lip and the plate's edge print out over air and sag into this slot, so the groove has to make room for both. The depth is engraved on the frame's long side as "SLOT +0.2" and so on. Peg holes are Ø2.5, giving 0.25 mm of play all round, the project's usual clearance for round holes. The plate's thicker middle section stands 0.2 mm back from each lip tip (the model has 0.1). The three plates are identical and fit any of the frames. Print and fit as for C8.

| Slot groove | Fits by bowing? (easy / hard / won't) | Pegs drop in? | Holds? (firm / weak / falls out) | Play when seated (none / slight / rattles) | After 5 cycles |
|---|---|---|---|---|---|
| +0.2 | | | | | |
| +0.4 | | | | | |
| +0.6 | | | | | |

Printed 2026-12-11 (PLA Basic, 0.20 mm). **None felt good:**
- **Pegs:** they now snap into the Ø2.5 holes, but they break easily.
- **Lips:** the fit is finicky at every groove depth.
- **Plate:** after fitting, the plate is slightly bowed and doesn't sit fully flush.

The continuous-lip snap-in plate isn't reliable in PLA at this size. **D48 replaces it:** a 45° hook edge along one long edge, with screws along the other. Its coupon (C8c) waits for the M2 screws.

The book takes the shallowest groove that fits without cracking or a lasting kink in the plate. More groove means more play when the leaf is open; when it's closed, the face plate presses the back plate flat.

→ slot groove under the lip = ____ · Ø2.5 peg holes work: Y / N · 0.2 lip-tip gap needed: Y / N. Both go into `leaf.py` (`snap_skirts`, `make_frame` peg holes) as an amendment to D44.
