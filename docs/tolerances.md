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

Filament: ______

| 0.10 | 0.15 | 0.20 | 0.25 | 0.30 | 0.40 |
|---|---|---|---|---|---|
| | | | | | |

Use: **J** jammed · **T** tight (slides with force) · **G** good (free, no rattle) · **L** loose (rattles)

→ `CLEAR_SLIDE` = ____

## C2 Rotating fit (6 mm pin, clearance per side, mm)

The reels turn on a 6 mm steel axle. The compass turns on a 16 mm printed post (D32); start it from the same clearance and adjust on the compass rig.

| 0.10 | 0.15 | 0.20 | 0.25 | 0.30 | 0.40 |
|---|---|---|---|---|---|
| | | | | | |

→ `CLEAR_ROTATE` = ____

## C3 Hardware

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

→ `CLEAR_PRESS_PIN3` = ____ · `MAGNET_POCKET_D` = ____ · `INSERT_M3_HOLE_D` = ____ · `MAGNET_S_POCKET_D` = ____ · `CLEAR_PRESS_PIN2` = ____

Every magnet pocket gets a glued cap at assembly (D38), so a slip fit that needs glue is fine. A fit so tight that the magnet chips going in is not.

## C4 Gold relief legibility

Readable at arm's length? Clean edges? Did the swap line land exactly at the relief?

| Font size ↓ / Relief height → | 0.4 | 0.6 | 0.8 |
|---|---|---|---|
| 4 mm | | | |
| 5 mm | | | |
| 6 mm | | | |
| 7 mm | | | |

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
