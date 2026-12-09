# Prototype Shopping List — *The Missing Professor*, alpha build

Everything that isn't printed, for the coupons, the mechanism test rigs and 1–2 complete alpha books (roadmap Phases 1–2). Quantities assume parts will be ruined and redesigned, so packs are sized for iteration, not for one book.

Sizes come from `cad/params.py` and §4–5 of the [concept doc](01-concept-evaluation-and-roadmap.md). Prices are rough US estimates, not quotes. **Buy assortments wherever a size is still open:** the coupons and rigs decide final sizes, and only then is it worth buying exact parts in bulk.

## 1. Book hardware

| # | Item | Spec | Buy | Used for | Est. |
|---|---|---|---|---|---|
| 1 | Neodymium disc magnets | **6 × 3 mm**, N52, nickel plated | 50–100 pack | Cover closure (4 per book). Coupon C3 tests 6.0–6.4 mm pockets | $7–14 |
| 1b | Neodymium disc magnets | **4 × 2 mm**, N52, nickel plated | 100 pack | Map lock (D31): 3 in tiles, 3 in plugs, 6 per book. The rig tunes their gap, so buy one pack from one seller and keep to it. Coupon C3 tests 4.0–4.4 mm pockets | $6–9 |
| 2 | Steel dowel pins | **Ø3 mm** hardened, assortment of 8–30 mm lengths | 1 assortment (~200 pcs) | Hinges, P2 drive pins, the three catch striker pins (D37), the slider bolt (D32). ~12 per book. The same kit's **Ø2 mm** pins are the slider plunger pin (D34). Coupon C3 tests 2.9–3.3 and 1.9–2.3 mm holes | $10–15 |
| 3 | Steel rod | **Ø3 mm**, stainless, 300 mm | 2 | The cover hinge is one full-length rod, ~230 mm (D39); also the fore-edge door pin | $6–8 |
| 4 | Steel shaft | **Ø6 mm**, stainless or chrome linear shaft, 100–150 mm | 3–4 | Reel axle (P4: 5 reels × 14 mm ≈ 80 mm with spacers). The compass no longer uses one: it turns on a printed post (D32). Coupon C2 tests the printed fit around it | $8–12 |
| 5 | Compression spring assortment | Steel, ~OD 4–12 mm, lengths 10–50 mm, mixed wire gauges | 1 kit (~200 pcs) | About 19 per book: three compartment pops, three pawls, compass lever (light), reel bar (~3 N), DRAW return, slider bolt, plunger, and one behind each of the 8 detent balls. Spring choice is left to prototyping, so test from a kit | $10–15 |
| 6 | Steel balls | 3 mm and 4 mm bearing balls | 50–100 each | **Required** (D37): every click is a ball on a spring. 8 per book: dial, five reels, key rotor (4 mm), slider (3 mm, for its 3.6 mm click spacing) | $8–12 |
| 7 | M3 heat-set inserts | Brass, M3 × ~5.7 mm, **4.0 mm pilot hole** | 100 | ~14 per book, all in the face plate (D37). Write the brand into `docs/tolerances.md` because coupon C3 results depend on it | $10–15 |
| 8 | M3 screws | **Countersunk (flat head)** M3 × 6 / 8 / 10 / 12, black oxide or stainless | Assortment, or 50 of each length | Hidden under the endpapers (D21), so flat heads keep the paper flush | $10–15 |
| 9 | Self-adhesive wax seals | Red, ~25–30 mm | 25 pack | Sealed letter (P3) | $8–12 |

**Hardware subtotal: ~$85–120** (links and prices in §5)

## 2. Tools (skip what you already own)

| Item | Why | Est. |
|---|---|---|
| **Digital calipers** | Essential: the coupons and every fit depend on measuring to 0.05 mm | $15–30 |
| Heat-set insert tool: soldering iron with M3 insert tips (or a tip kit for an iron you own) | Installing the inserts; a dedicated tip seats them straight | $20–60 |
| Rotary tool cut-off wheel or hacksaw, plus a metal file | Cutting the 3 mm and 6 mm rod to length, then deburring | $10–25 |
| Hex keys 2 / 2.5 mm, flush cutters, small needle files, 400–1000 grit sandpaper | Assembly and cleaning up fits | $15–25 |
| Gel CA glue (and an activator) | **Required** (D38): every magnet pocket is closed with a printed cap glued in, and the tile caps go under the map paper | $8–12 |

## 3. Filament (palette from D17)

Bambu Lab's PLA Matte range has all four matte colours by name, which keeps the P2S profiles simple. **Order samples or a single spool first and check them against the canvas before buying in quantity (D17).**

| Palette name | Suggested filament | Amount for the alpha | Note |
|---|---|---|---|
| Parchment | PLA Matte **Desert Tan** | 2 kg | Tray, face plate, leaf, drawers: the largest parts |
| Binding Green | PLA Matte **Dark Green** | 2 kg | Covers, spine, back skin |
| Page Ivory | PLA Matte **Ivory White** | 1 kg | Tiles, page-edge tests (coupon C6) |
| Engraving Brown | PLA Matte **Dark Brown** | 1 kg | Swap layers only. **Check the contrast:** Bambu's reference colour (#7D6556) is lighter than the #2E2318 the design was checked at (7.2:1, D26). If it reads weak on Desert Tan, find a darker brown |
| Gilt | Silk PLA, gold | 0.5–1 kg | Gold relief swap layers, used in small amounts |
| Instrument Bronze | Silk PLA, bronze | 1 kg | Compass, reels, cipher outer ring, medallion |
| Mechanisms | PETG, any colour | 1 kg | Pawls, DRAW bar, plug cups, rock shaft, latch plate, key |

Roughly 8–9 kg in all. One book is ~0.65–0.8 kg; the rest is coupons, rigs and reprints.

## 4. Paper for the alpha (not hardware, but the build needs it)

- Full-sheet **matte adhesive paper** for your printer (inkjet or laser): map art on the tiles (D21), and the dial sketch and note on the back of the leaf
- Parchment-style or cream text paper, A4/Letter: journal, letter, star chart, hint booklet
- A paper cutter or scalpel and a cutting mat

## 5. Where to buy: best-value picks (Amazon first)

Picked 2026-12-08. Rule: **buy metal hardware wherever it fits, because it's cheap per book; print only the parts that are the product itself** (key, medallion, cipher disc, reels, wheels, pawls).

**Prices:** Amazon blocks automated price checks, so prices marked ~ are typical ranges for that kind of listing, not live prices. Prices without ~ were shown in a listing. Check at checkout. Shipping and tax are not included.

### Hardware

| Item | Pick | Price | Why this one |
|---|---|---|---|
| Magnets 6×3 mm, N52 | [JIUMAG N52 6×3 mm, 50 pcs](https://www.amazon.com/JIUMAG-6x3mm-Magnets-Neodymium-Strong/dp/B0GWM9DYKL) | ~$7–10 | The only 6×3 listing that states N52. 50 pcs is enough for about 12 books at 4 each. Cheaper in bulk: [NdMAGNET 6×3, 100 pcs](https://www.amazon.com/NdMAGNET-500PCS-Neodymium-6mmx3mm-Magnets/dp/B0G48MK4Y9) (grade not stated) |
| Magnets 4×2 mm, N52 | [Amazon search: 4x2mm N52 neodymium disc magnets, 100 pcs](https://www.amazon.com/s?k=4x2mm+N52+neodymium+disc+magnets+100) | ~$6–9 | Not yet picked: choose a listing that states N52 and stay with it, because the map lock is tuned to one magnet |
| 3 mm pins, 8–18 mm | [304 stainless dowel kit, 220 pcs, M2–M5](https://www.amazon.com/Stainless-Cylindrical-Support-Elements-Assortment/dp/B0BB6N4B5Y) | ~$10–14 | 3 mm in 8/10/12/16/18 mm, plus 2/4/5 mm in case a pin size changes |
| 3 mm pins, 30 mm | [3×30 mm stainless, 50 pcs](https://us.amazon.com/Dowel-Pin-304-Stainless-Steel/dp/B0GS1CVDD6) | ~$7–9 | Longer hinge pins; chamfered ends |
| 3 mm rod for long hinge pins | [Amazon search: uxcell 3 mm × 250 mm stainless rod](https://www.amazon.com/s?k=uxcell+3mm+x+250mm+304+stainless+steel+round+rod) | ~$8–12 | Cut to length for the cover hinge |
| 6 mm axle rod | [uxcell 6×150 mm 304 stainless, 5 pcs](https://www.amazon.com/uxcell-150mm-Stainless-Steel-Solid/dp/B082ZP51W8) | ~$9–12 | Reel axle (the compass turns on a printed post, D32); under $1 a book |
| Compression springs | [SciWil 390 pcs, 28 sizes, OD 2–8 mm, 304 stainless](https://www.amazon.com/SciWil-Compression-Assortment-Rust-Resistant-Mechanical/dp/B0F47T44GH) | ~$10–14 | Widest size range of the small kits: fence, latches and the spine-drawer pop |
| Detent balls 4 mm | [FOCMKEAS 4 mm 304 stainless, 100 pcs](https://www.amazon.com/FOCMKEAS-Bearing-Balls-Stainless-Precision/dp/B0B5P7WP4Q) | ~$6–9 | Ball-and-spring clicks for the dial, reels and key rotor; won't rust. Add a pack of 3 mm balls for the slider (~$5) |
| M3 countersunk screws | [250 pcs, M3 × 4/6/8/10/12 (50 each), black oxide, 10.9](https://www.amazon.com/Socket-Screws-Countersunk-Threaded-Assortment/dp/B0BJQ5M2V4) | ~$9–12 | Flat heads under the endpapers; most joints use 8–12 mm. Adiyer kit was unavailable. If longer screws are needed: [Joamang 125 pcs, M3 × 8–25, black oxide](https://www.amazon.com/clp/B0CZQRM3QH) |
| Wax seals | [Red wax seal stickers, letter **H**, 50 pcs](https://www.amazon.com/clp/B0CB2FNHK2) | ~$9–12 | H for Harrow: on-story, unlike the "For You" seals |
| **Hardware total** | | **~$85–120** | About $3–4 per book |

The heat-set inserts come with the iron kit below, so there's no separate insert purchase. If the coupons show those inserts fit badly: [100 pcs M3 × 5.7 mm brass](https://www.amazon.com/Threaded-Insert-Inserts-Printing-5-7mm/dp/B0GVB9VZ1Q), the same size as ruthex (~$7–10).

### Tools

| Item | Pick | Price | Why this one |
|---|---|---|---|
| Insert iron and inserts | [Preciva M3 kit: 60 W digital iron, M3 insert tip, 360 pcs inserts and screws](https://www.amazon.com/Preciva-Threaded-Inserts-Digital-Soldering/dp/B0F9WDPG6S) | ~$25–35 | Iron, tip and inserts in one; cheaper than a Pinecil + tips + power supply (~$60) |
| Calipers | [Neoteck 6" stainless digital caliper](https://www.amazon.com/Neoteck-inch-Digital-Caliper-Full-Metal/dp/B07F1RCR6Q) | ~$18–25 | All-metal body, ±0.02 mm; fine for 0.05 mm coupon steps |
| Hacksaw, file, hex keys, flush cutters, needle files, sandpaper, gel CA | hardware store | ~$30 | |
| **Tools total** | | **~$75–90** | |

### Filament (any brand; colour checks still apply)

| Palette | Pick | Qty | Price each | Note |
|---|---|---|---|---|
| Parchment | [ELEGOO Matte PLA Beige](https://www.amazon.com/ELEGOO-Filament-Dimensional-Accuracy-Carboard/dp/B0CFV5SK67) | 2 | ~$14–17 | Alt.: [eSUN Matte Light Khaki](https://www.amazon.com/eSUN-Upgraded-Filament-Excellent-Adhesion/dp/B0B9MK37K8). ELEGOO's own store has run 5-roll mix-and-match deals, around $11–18/kg |
| Binding Green | [iSANMATE Matte PLA Dark Green](https://www.amazon.com/iSANMATE-Matte-1-75mm%C2%B10-02mm-Dark-Green/dp/B0GRH76T9T) | 2 | ~$14–17 | Premium alt.: [Polymaker Matte Army Dark Green](https://www.amazon.com/Polymaker-Matte-Filament-Printer-1-75mm/dp/B098L4BYN1) (~$20) |
| Page Ivory | [WELLSHOW Matte PLA Ivory White](https://www.amazon.com/WELLSHOW-Filament-Surface-Printer-50-500mm/dp/B0CGVGZNQ4) | 1 | ~$13–16 | |
| Engraving Brown | [iSANMATE Matte PLA Dark Chocolate](https://www.amazon.com/iSANMATE-Matte-Dimensional-Dark-Chocolate/dp/B0GRJ1VQFD) | 1 | ~$14–17 | Darker than Bambu's Dark Brown, so better for contrast on tan |
| Gilt + Instrument Bronze | [MIKA3D Silk bundle: gold, silver, copper, bronze, 250 g each](https://www.amazon.com/1-75mm-Shiny-Metal-Colors-Bundle/dp/B0BFPJH9BV) | 1 | ~$20–25 | Lets you compare gold and bronze shades on the coupons before buying a full roll |
| Antique gold (optional) | [CC3D Silk Antique Gold, 1 kg](https://www.amazon.com/Antique-Filament-Printing-Material-metaiilic/dp/B07JYWXVFW) | 0–1 | ~$18–22 | An aged gold that suits an antique book; compare it with the bundle's gold |
| Mechanisms (PETG) | [CC3D PETG Pro Black](https://www.amazon.com/Filament-Printer-Printing-Materials-CC3D/dp/B08JLBF99D) | 1 | $14.24 | Cheaper when on sale: [YOOPAI PETG 4-pack](https://www.amazon.com/Filament-Stringing-Toughness-Dimensional-Moistureproof/dp/B0H45NBL9B) at $39.99 (~$10/kg) |
| **Filament total** | | **8 rolls + bundle** | **~$120–140** | |

**These colours are generic matches for the palette:** order one roll of each and print a swatch before buying more. Tan with dark brown lettering and green with gold relief are the two pairs that matter.

### Paper

| Item | Pick | Price |
|---|---|---|
| Matte sticker paper | [Koala matte full sheet, 100 sheets, inkjet and laser](https://www.amazon.com/Sticker-Printable-8-5x11-Inches-Printer/dp/B07XCND8ZJ) | ~$15–20 |
| Cream or parchment text paper | any | ~$10 |
| Scalpel and cutting mat | any | ~$15 |
| **Paper total** | | **~$40–45** |

### Totals

| | |
|---|---|
| Hardware | ~$85–120 |
| Tools | ~$75–90 |
| Filament | ~$120–140 |
| Paper | ~$40–45 |
| **Everything** | **~$320–395** before shipping and tax |
| **Hardware per finished book** | **~$3–4** |

## Buy first vs. later

**Order before the coupons print:** calipers, both magnet sizes, the dowel kit (3 mm and 2 mm), the insert kit with its tool, one Ø6 mm shaft. Without them the C2 and C3 coupons can't be judged. Also order the filament samples.

**Order before the mechanism rigs:** the spring kit, the steel balls, the rods, the screws, the rest of the filament.

**Order before the integrated alpha:** wax seals and paper.

---
*v1.1, 2026-12-08: hardware brought in line with D30–D41 (map-lock magnets, ball detents required, compass post instead of an axle, more pins and springs). When the coupon results are in, update the sizes here and in `cad/params.py`.*
