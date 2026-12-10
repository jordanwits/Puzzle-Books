# Tolerance Results

Record what you observe on the printed coupons. The winning values go into `cad/params.py`.
Note the filament (brand, type, colour, batch if known) for every test. Results change between filaments.

Printer: Bambu Lab P2S · Nozzle: 0.4 mm · Default layer height: ____

## How to print

| Plate file | Contents | Settings |
|---|---|---|
| `plate_main_1.3mf` | C1 slide, C2 rotate, C3 hardware, C5 reels | Your normal PLA profile, 0.16 or 0.20 mm layers, no supports |
| `plate_relief_swap_1.3mf` | C4 relief | Face up. Add a filament change at **Z = 2.0 mm** (Bambu Studio: right-click the layer slider > Add pause / Change filament). Green base, gold relief |
| `plate_page_block_1.3mf` | C6 page block | Cream PLA. Print **three times**, at 0.12, 0.16 and 0.20 mm layer height |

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
- **Open issue:** reels print with the axle vertical, so their letters can't be coloured by a layer swap. Contrast comes from relief and shadow only, or from a different method (paint fill, an inserted letter band). Decide after seeing these.

## C6 Page edges

| Layer height | Looks like pages? (1–5) | Notes |
|---|---|---|
| 0.12 mm | | |
| 0.16 mm | | |
| 0.20 mm | | |

→ Page-edge layer height = ____ (this drives print time; see concept doc §7)
