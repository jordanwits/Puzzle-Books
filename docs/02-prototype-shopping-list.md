# Prototype Shopping List — *The Missing Professor*, alpha build

*v2.0 · 2026-12-09 · Rebuilt from the 3D CAD model (`cad/book`, 238 parts, decision D42). v1.1 was written from the concept doc before the model existed, and the model changed most of the hardware.*

Everything that isn't printed, for the coupons, the mechanism rigs and 1–2 complete alpha books (roadmap Phases 1–2), plus what one finished book costs. Quantities assume parts will be ruined and redesigned, so packs are sized for iteration, not for one book.

**Where the numbers come from.** Every part in the model carries a material and a role (printed, hardware, spring, paper). Counts, sizes and lengths below are read from the model. Filament weights come from each printed part's modelled volume and surface area (about 1 mm of walls and skins, 15% infill inside), so they are estimates until the parts are sliced. Screws are only partly modelled: the rest are counted from the modules' fastening notes, and the few that are guesses are marked *assumed*. Prices are rough US estimates, not quotes.

## 1. What changed since v1.1

| | v1.1 (concept doc) | v2.0 (CAD model) | Why |
|---|---|---|---|
| Cover closure magnets | 4 × 6×3 mm | **2 × 6×2 mm in the cover, 2 × 6×3 mm in the leaf** | A 6×3 plus its cap doesn't fit the 3.5 mm cover (build report flaw 5) |
| Tile magnets | 3 × 4×2 mm | **3 × 3×1.5 mm** (the plugs stay 4×2) | 4×2 tiles sat so close to the plugs that the pull more than doubled (flaw 11) |
| Cover hinge | Ø3 rod, 230 mm | **Ø2 rod, 239 mm** | A Ø3 rod left 0.25 mm of wall (flaw 2) |
| Fore-edge door hinge | Ø3 pin | **Ø2 pin, 36 mm** | Flaw 29 |
| Detent balls | 4 mm and 3 mm | **All Ø3 mm, 10 per book** (8 detents + 2 drawer soft-stops) | Every detent in the model uses Ø3 |
| Springs | ~19, all compression | **22: 21 compression + 1 extension** (meridian rock shaft) | Compression-only kits don't cover the extension spring |
| Screws | ~14 M3 into heat-set inserts | **11 M3 into inserts, 19 M3 and 28 M2 into printed pilots, 2 M2 through-bolts with nuts: 60 per book** | Mechanisms hang from a 2.5 mm face plate, so each is screwed down through it (flaw 7). The leaf's back plate snaps in (D44), which saves 13 |
| Ø6 shaft | Reel axle | Unchanged, **81.4 mm** | |
| Filament per book | 0.65–0.8 kg | **About 1.0 kg in the parts, 1.13 kg with waste** | The model's real wall and part sizes |
| Tray and drawers | Parchment (tan) | **Page Ivory** (the page-block colour) | The model colours the page block cream; the tray is the single largest print |
| New filaments | | **PLA+** (compass wheels, cam, post, reel hubs) and **bronze-coloured PETG** (DRAW bar, slider knob, key) | D36 and the model's materials |

## 2. Book hardware, per book

### Magnets (all N52, nickel plated)

| Size | Per book | Where |
|---|---|---|
| 6 × 2 mm | 2 | Cover underside, closure (shell) |
| 6 × 3 mm | 2 | Leaf top, closure partner (leaf) |
| 4 × 2 mm | 3 | Map-lock plugs (leaf) |
| 3 × 1.5 mm | 3 | Tiles 6, 7 and 8 (leaf) |

**10 per book.** The tile and plug magnets are a tuned pair: buy both from one seller and keep to that seller, because the rig sets the gap for those exact magnets. Each pocket is closed by a printed cap glued in (D38).

### Pins and rods

| Ø | Model length | Per book | Where | Buy as |
|---|---|---|---|---|
| 3 | 11.7 | 2 | Leaf hinge pins | 3 × 12 dowel |
| 3 | 8.8 | 1 | Leaf keeper striker | 3 × 10 dowel, cut |
| 3 | 10–10.25 | 3 | Strikers: tail drawer, spine drawer, door | 3 × 10 dowel |
| 3 | 12.4 | 1 | Compass lever pivot | 3 × 12 dowel (or cut from 16) |
| 3 | 13 | 1 | Reel door-pawl pivot | Cut from 3 × 16 |
| 3 | 14.5 | 1 | Key-lock crank pin | Cut from 3 × 16 |
| 3 | 22 | 1 | Key-lock bolt (tip chamfered 0.5 mm) | Cut from 3 × 30 |
| 3 | 25.5 | 1 | Spine-drawer spring guide | Cut from 3 × 30 |
| 3 | ~3.4 | 4 | Compass drive pins (cam, wheels) | Cut from Ø3 rod: no stock dowel is this short |
| 2 | 239 | 1 | Cover hinge rod | Ø2 rod |
| 2 | 36 | 1 | Fore-edge door hinge | Ø2 rod |
| 2 | ~12 | 1 | Meridian transfer pin, **one end domed** | Ø2 rod or 2 × 12 dowel, end filed round |
| 2 | 10.9 | 1 | Meridian plunger pin | 2 × 12 dowel, cut |
| 2 | 4.5 | 1 | Star-cap pivot | 2 × 5 dowel, or cut |
| 6 | 81.4 | 1 | Reel axle | Ø6 shaft |

**15 Ø3 pieces, 5 Ø2 pieces, one Ø6 axle.** One Ø2 × 420 mm rod covers every Ø2 part in a book (239 + 36 + 12 + 11 + 4.5 mm plus cuts); a 300 mm rod does not.

### Steel balls

**10 × Ø3 mm** stainless: dial detent, key rotor, five reels, meridian slider, two tail-drawer soft stops. The 4 mm balls of v1.1 are no longer used.

### Springs (22)

Installed lengths are from the model. Free lengths and rates are for the rigs to choose, so start from kits.

| Group | Per book | OD × installed length (wire) | Where |
|---|---|---|---|
| Detent | 8 | 2.6–3.0 × 3.5–6.5 (0.3–0.4) | Dial, key rotor, five reels, meridian. One size for all eight is the goal |
| Soft stop | 2 | 2.8 × 2.4 (0.25) | Tail-drawer stop balls |
| Light return | 4 | 2.2–2.5 × 3.9–9.7 (0.25–0.4) | Compass lever, leaf keeper slide, reel door pawl, meridian knob |
| Medium | 5 | 3.0–3.6 × 7–13.5 (0.45–0.5); door 5.4 × 6.75 (0.4) | DRAW return, compass slide return, key-lock bolt, reel bar (~3 N), door pop |
| Long pop | 2 | 3.6 × 30 (0.5); 6.4 × 26.6 (0.6) | Tail drawer, spine drawer |
| **Extension** | 1 | 4.0 × 6.5 body (0.5) | Meridian rock-shaft return |

The three plug return fingers in the leaf are PETG flexures, printed, not bought.

### Screws and inserts (60 screws, 11 inserts)

All heads are countersunk and sit flush: under the endpapers, on the instrument face, or on the leaf's back.

| Fastener | Per book | Where |
|---|---|---|
| M3 brass heat-set insert, Ø4 × 8 bore | 11 | Tray bosses under the face plate (shell) |
| M3 × 8 countersunk, machine | 11 | Face plate into those inserts |
| M3 × 6 countersunk, into Ø2.5 pilots | 17 | Leaf gutter rail (7) and keeper guide (4), reel bearing blocks (4) and pawl hanger (2) |
| M3 × 8 countersunk, into Ø2.5 pilots | 2 | Compass slide end stop and rest stop |
| M2 × 6 countersunk self-tapping | 11 | Leaf back plate at the latch end (4), reel bar stop (1), meridian saddle base from below (2), meridian saddle caps (4, *assumed*) |
| M2 × 8 countersunk self-tapping | 13 | Leaf fore-edge rail (4), compass bracket standoffs (4), key-lock housing and bolt guide into the bracket (5, *length assumed*) |
| M2 × 10 countersunk self-tapping | 4 | Meridian latch-plate frame |
| M2 × 10 countersunk machine + M2 nut + Ø5 washer | 2 | Compass slide guide studs (through-bolts) |

**About 20 of these heads show on the instrument face** (build report §4). Choose a black-oxide finish so they read as an instrument's screws.

**Into printed pilots:** the M3 positions use the same countersunk machine screws as the inserts; an M3 cuts its own thread in a 2.5 mm pilot, which is normal for printed parts. The M2 positions use self-tapping screws made for plastic, which grip better in a 1.6 mm pilot and survive being taken out for service. Coupon C3 should pull-test both.

### Glue and story objects

| Item | Per book | Where |
|---|---|---|
| Gel CA glue | about 20 joints | Ten magnet caps, the leaf's two hinge-pin plugs, the DRAW hook block, three plug flexures, the bolt in its cradle, the compass post into its bracket, the door's hinge pads, plus parts the model shows seated but doesn't fasten (*assumed*: drawer runners, spring tubes, key-lock carrier frame) |
| Self-adhesive wax seal, red, letter H | 1 | Sealed letter |
| Narrow ribbon, about 4 mm | ~0.5 m | Star chart and final letter |

**Not yet decided in the model:** how the tray is fixed to the back cover. It is neither glued nor screwed in the CAD. Glue is the likely answer, but it decides whether the back half can ever be serviced, so it needs a decision before the alpha.

## 3. Filament, per book

| Palette | Material | Parts | In the parts | With waste* |
|---|---|---|---|---|
| Page Ivory | PLA matte | Tray (178 g), tail drawer, spine drawer, door, 8 tiles | 313 g | **350 g** |
| Parchment | PLA matte | Face plate, leaf frame (123 g), back plate, floor, side rail | 255 g | **286 g** |
| Binding Green | PLA matte | Front cover (103 g), back cover and spine, back skin, spine onlay | 252 g | **282 g** |
| Mechanisms | PETG, any colour | Brackets, rails, latch plate, rock shaft, lock parts, runners, pawls | 101 g | **113 g** |
| Instrument Bronze | Silk PLA, bronze | Dial, five letter rings, cipher disc, medallion | 33 g | **37 g** |
| Hub | PLA+ | Compass post, cam, wheel hubs and rings, five reel hubs | 31 g | **35 g** |
| Bronze PETG | PETG, bronze or brass colour | DRAW bar and tab, slider knob, key | 14 g | **15 g** |
| Gilt | Silk PLA, gold | Cover border, spine bands, magnet caps, star cap (swap layers) | 2 g | **~8 g** |
| Engraving Brown | PLA matte | Face lettering, rose ticks, meridian scale (swap layers) | <1 g | **~6 g** |
| **Total** | | | **~1.0 kg** | **~1.13 kg** |

\* 12% for supports, brims and the odd failed small part. The two swap colours are almost all purge, about 6 g a colour per book with manual swaps on the P2S.

**These weights are not sliced.** Expect ±15% once the real plates are sliced. The tray alone is 16% of the book, so slice it first.

**PLA+ colour:** the reel hubs' flanges show as a dark band between the letters in the reel window, so buy PLA+ in black or dark brown, not a light colour.

## 4. Alpha shopping list (Amazon first)

Picked 2026-12-08 and 2026-12-09. Rule: **buy metal hardware wherever it fits, because it's cheap per book; print only the parts that are the product itself.**

**Prices:** Amazon blocks automated price checks, so prices marked ~ are typical ranges for that kind of listing, not live prices. Where the link is an Amazon search, nothing has been picked yet: choose a listing that states the grade, size and material. Shipping and tax are not included.

### Hardware

| Item | Buy | Pick | Price | Note |
|---|---|---|---|---|
| Magnets 6×2 mm, N52 | 100 | [Amazon search: 6x2mm N52 disc magnets](https://www.amazon.com/s?k=6x2mm+N52+neodymium+disc+magnets) | ~$7–10 | **New.** Amazon listings often omit the grade or ship N35 sold as N52; check reviews. Specialist with a stated grade: [Total Element 6×2 N52, 150 pcs](https://totalelement.com/products/6mm-x-2mm-neodymium-rare-earth-permanent-disc-magnets-n52-150-pack) |
| Magnets 6×3 mm, N52 | 50 | [JIUMAG N52 6×3 mm, 50 pcs](https://www.amazon.com/JIUMAG-6x3mm-Magnets-Neodymium-Strong/dp/B0GWM9DYKL) | ~$7–10 | Kept from v1.1. 2 per book plus 3 for the leaf's service card |
| Magnets 4×2 mm, N52 | 100 | [Amazon search: 4x2mm N52 disc magnets](https://www.amazon.com/s?k=4x2mm+N52+neodymium+disc+magnets+100) | ~$6–9 | Map-lock plugs. Same seller as the 3×1.5 if you can |
| Magnets 3×1.5 mm, N52 | 100 | [Amazon search: 3x1.5mm N52 disc magnets](https://www.amazon.com/s?k=3x1.5mm+N52+neodymium+disc+magnets) | ~$7–15 | **New.** Specialist with a stated grade: [JC Magnetics N52 3×1.5 mm, 100 pcs](https://www.jc-magnetics.com/Magnet-N52-3mmx1_5mm-Discs), $15 |
| Ø3 and Ø2 dowels, 8–18 mm | 1 kit | [304 stainless dowel kit, 220 pcs, M2–M5](https://www.amazon.com/Stainless-Cylindrical-Support-Elements-Assortment/dp/B0BB6N4B5Y) | ~$10–14 | Kept. Check the Ø3 count per length: a book takes five 10 mm and two 12 mm |
| Ø3 × 30 mm pins | 50 | [3×30 mm stainless, 50 pcs](https://us.amazon.com/Dowel-Pin-304-Stainless-Steel/dp/B0GS1CVDD6) | ~$7–9 | Cut down for the key-lock bolt and spring guide |
| Ø3 rod | 2 | [Amazon search: uxcell 3 mm stainless rod](https://www.amazon.com/s?k=uxcell+3mm+x+250mm+304+stainless+steel+round+rod) | ~$8–12 | Now only for the four short compass drive pins and odd lengths |
| Ø2 rod, 420 mm or longer | 10 | [Amazon search: uxcell 2 mm × 420 mm 304 stainless rod, 10 pack](https://www.amazon.com/s?k=uxcell+2mm+x+420mm+304+stainless+steel+round+rod) | ~$10–14 | **New.** One rod per book covers the cover hinge, door hinge and three small pins. 300 mm rods are too short for that |
| Ø6 shaft | 5 | [uxcell 6×150 mm 304 stainless, 5 pcs](https://www.amazon.com/uxcell-150mm-Stainless-Steel-Solid/dp/B082ZP51W8) | ~$9–12 | One axle per rod. For production, 6 × 200 mm rods give two axles each |
| Compression springs | 1 kit | [SciWil 390 pcs, 28 sizes, OD 2–8 mm](https://www.amazon.com/SciWil-Compression-Assortment-Rust-Resistant-Mechanical/dp/B0F47T44GH) | ~$10–14 | Kept. Covers 21 of the 22 springs for the rigs; once each spring is chosen, buy that size in bags |
| Extension springs | 1 small kit | [Amazon search: small extension spring assortment](https://www.amazon.com/s?k=small+extension+spring+assortment+kit) | ~$8–12 | **New**, for the rock-shaft return. Look for OD 3–5 mm with 0.4–0.6 mm wire |
| Steel balls Ø3 mm | 200 | [Amazon search: 3 mm 304 stainless bearing balls](https://www.amazon.com/s?k=3mm+304+stainless+steel+bearing+balls) | ~$5–8 | 10 per book. The 4 mm pack from v1.1 is no longer needed |
| M3 countersunk screws | 1 kit | [250 pcs, M3 × 4/6/8/10/12 (50 each), black oxide](https://www.amazon.com/Socket-Screws-Countersunk-Threaded-Assortment/dp/B0BJQ5M2V4) | ~$9–12 | Kept. A book takes 17 × M3×6 and 13 × M3×8, so a second kit (or 100 of each) for more than two books |
| M2 countersunk self-tapping | 1 kit | [Amazon search: M2 flat head self tapping screws assortment](https://www.amazon.com/s?k=M2+flat+head+countersunk+self+tapping+screws+assortment+black) | ~$8–12 | **New, 28 per book.** Needs 6/8/10 mm lengths; a book takes 11/13/4 |
| M2 machine screws, nuts, washers | 1 kit | [Amazon search: M2 countersunk screw nut washer assortment](https://www.amazon.com/s?k=M2+countersunk+machine+screw+nut+washer+assortment+kit) | ~$8–10 | **New.** Two M2×10 through-bolts with nuts and washers per book (compass slide guides) |
| Wax seals | 50 | [Red wax seal stickers, letter **H**](https://www.amazon.com/clp/B0CB2FNHK2) | ~$9–12 | Kept |
| Ribbon, ~4 mm | 1 roll | any craft ribbon | ~$5 | **New** in the list; the model ties the star chart and final letter |
| **Hardware total** | | | **~$135–190** | |

The heat-set inserts come with the iron kit below. If the coupons show those inserts fit badly: [100 pcs M3 × 5.7 mm brass](https://www.amazon.com/Threaded-Insert-Inserts-Printing-5-7mm/dp/B0GVB9VZ1Q) (~$7–10).

### Tools (skip what you already own)

| Item | Pick | Price | Note |
|---|---|---|---|
| Insert iron and inserts | [Preciva M3 kit: 60 W iron, M3 tip, 360 pcs inserts and screws](https://www.amazon.com/Preciva-Threaded-Inserts-Digital-Soldering/dp/B0F9WDPG6S) | ~$25–35 | |
| Calipers | [Neoteck 6" stainless digital caliper](https://www.amazon.com/Neoteck-inch-Digital-Caliper-Full-Metal/dp/B07F1RCR6Q) | ~$18–25 | |
| Small screwdrivers for M2 and M3 countersunk heads (match the drive of the kits you buy) | hardware store | ~$10–15 | **New:** 60 screws per book. A small electric screwdriver with a clutch pays for itself by the third book |
| Rotary tool cut-off wheel or hacksaw, plus a metal file | hardware store | ~$10–25 | Now cuts Ø2, Ø3 and Ø6, and domes the transfer pin's end |
| Hex keys incl. **1.5 mm**, flush cutters, needle files, 400–1000 grit sandpaper | hardware store | ~$15–25 | The 1.5 mm key doubles as the key-lock's service-override rod |
| Gel CA glue and activator | hardware store | ~$8–12 | |
| **Tools total** | | **~$85–135** | |

### Filament (any brand; colour checks still apply)

| Palette | Pick | Rolls | Price each | Note |
|---|---|---|---|---|
| Page Ivory | [WELLSHOW Matte PLA Ivory White](https://www.amazon.com/WELLSHOW-Filament-Surface-Printer-50-500mm/dp/B0CGVGZNQ4) | **2** (was 1) | ~$13–16 | Now the tray and drawers too, the biggest single colour |
| Parchment | [ELEGOO Matte PLA Beige](https://www.amazon.com/ELEGOO-Filament-Dimensional-Accuracy-Carboard/dp/B0CFV5SK67) | 2 | ~$14–17 | Alt.: [eSUN Matte Light Khaki](https://www.amazon.com/eSUN-Upgraded-Filament-Excellent-Adhesion/dp/B0B9MK37K8) |
| Binding Green | [iSANMATE Matte PLA Dark Green](https://www.amazon.com/iSANMATE-Matte-1-75mm%C2%B10-02mm-Dark-Green/dp/B0GRH76T9T) | 2 | ~$14–17 | Premium alt.: [Polymaker Matte Army Dark Green](https://www.amazon.com/Polymaker-Matte-Filament-Printer-1-75mm/dp/B098L4BYN1) (~$20) |
| Engraving Brown | [iSANMATE Matte PLA Dark Chocolate](https://www.amazon.com/iSANMATE-Matte-Dimensional-Dark-Chocolate/dp/B0GRJ1VQFD) | 1 | ~$14–17 | Swap layers only; one roll lasts well over 100 books |
| Gilt + Instrument Bronze | [MIKA3D Silk bundle: gold, silver, copper, bronze, 250 g each](https://www.amazon.com/1-75mm-Shiny-Metal-Colors-Bundle/dp/B0BFPJH9BV) | 1 | ~$20–25 | 250 g of bronze is about six books |
| Antique gold (optional) | [CC3D Silk Antique Gold, 1 kg](https://www.amazon.com/Antique-Filament-Printing-Material-metaiilic/dp/B07JYWXVFW) | 0–1 | ~$18–22 | |
| Mechanisms (PETG) | [CC3D PETG Pro Black](https://www.amazon.com/Filament-Printer-Printing-Materials-CC3D/dp/B08JLBF99D) | 1 | $14.24 | Or the [YOOPAI PETG 4-pack](https://www.amazon.com/Filament-Stringing-Toughness-Dimensional-Moistureproof/dp/B0H45NBL9B) at $39.99 when on sale |
| PLA+ | [Amazon search: eSUN PLA+ black 1 kg](https://www.amazon.com/s?k=eSUN+PLA%2B+black+1kg) | 1 | ~$14–20 | **New.** Black or dark brown (see §3) |
| Bronze PETG | [Amazon search: PETG bronze or copper filament 1 kg](https://www.amazon.com/s?k=PETG+filament+bronze+copper+1kg) | 1 | ~$15–20 | **New.** Visible parts: the DRAW tab, slider knob and key. Compare it with the silk bronze before committing |
| **Filament total** | | **10 rolls + bundle** (11 with antique gold) | **~$160–220** | About 11 kg: two alpha books are ~2.3 kg, the rest is coupons, rigs and reprints |

### Paper

| Item | Pick | Price |
|---|---|---|
| Matte sticker paper | [Koala matte full sheet, 100 sheets](https://www.amazon.com/Sticker-Printable-8-5x11-Inches-Printer/dp/B07XCND8ZJ) | ~$15–20 |
| Cream or parchment text paper | any | ~$10 |
| Scalpel and cutting mat | any | ~$15 |
| **Paper total** | | **~$40–45** |

Sticker paper per book: eight 40.3 mm tile squares, the 142 mm leaf-back sheet with its latch window cut out (D43) and the two cipher-disc rings. Text paper: journal, letter, star chart, final letter, hint booklet, reset card.

### Totals

| | v1.1 | v2.0 |
|---|---|---|
| Hardware | ~$85–120 | **~$135–190** |
| Tools | ~$75–90 | **~$85–135** |
| Filament | ~$120–140 | **~$160–220** |
| Paper | ~$40–45 | ~$40–45 |
| **Everything** | ~$320–395 | **~$420–590** before shipping and tax |

Hardware went up mostly because the alpha now needs four magnet sizes, M2 screws, Ø2 rod and extension springs on top of what v1.1 had. Most of each pack is left over after two books.

## 5. Cost of one finished book

Replaces the "Per-unit cost (preliminary)" table in §8 of the [concept doc](01-concept-evaluation-and-roadmap.md). Unit prices are from the packs above, at alpha quantities; buying per-size bags in hundreds would take the hardware down by a third or more.

### Materials

| Item | Basis | Per book |
|---|---|---|
| Filament: Page Ivory | 350 g at $13–16/kg | $4.55–5.60 |
| Filament: Parchment | 286 g at $14–17/kg | $4.00–4.85 |
| Filament: Binding Green | 282 g at $14–17/kg | $3.95–4.80 |
| Filament: PETG mechanisms | 113 g at $10–14/kg | $1.15–1.60 |
| Filament: silk bronze, PLA+, bronze PETG, gilt, brown | 101 g at $13–25/kg | $1.70–2.20 |
| **Filament subtotal** | **1.13 kg** | **$15–19** |
| Magnets | 10 (2+2+3+3) | $0.80–1.30 |
| Pins, rods, axle | 15 Ø3 pieces, one Ø2 rod, one Ø6 rod | $3.10–5.50 |
| Steel balls | 10 × Ø3 | $0.30–0.60 |
| Springs | 22 | $0.90–2.60 |
| Heat-set inserts | 11 | $0.75–1.10 |
| Screws, nuts, washers | 30 M3, 30 M2, 2 nuts, 2 washers | $1.50–2.80 |
| CA glue | about 20 joints | $0.30–0.50 |
| **Hardware subtotal** | | **$8–14** |
| Paper goods, wax seal, ribbon, ink | | $2.50–4.50 |
| Medallion and cipher disc | Printed silk bronze, already in filament above | $0 |
| Packaging (rigid mailer, insert, tissue, sticker) | Not designed yet; carried over | $4–6 |
| Electricity and printer wear | 30–40 printer hours (not sliced) at ~0.12 kW, plus nozzles, plate and maintenance | $1–2 |
| **Materials subtotal** | | **~$30–46** (midpoint ~$38) |

### Labour

| Step | Minutes, first units |
|---|---|
| Support removal and clean-up on ~110 printed parts | 15–20 |
| 11 heat-set inserts | 5–8 |
| About 14 cuts from pins and rod, deburred; the transfer pin's end domed | 10–15 |
| 10 magnets placed, capped, glued and pull-checked | 10–15 |
| 22 springs, 10 balls, 15 pins into the mechanisms | 15–20 |
| 60 screws; snap the leaf's back plate in | 17–25 |
| Paper: 8 map tiles, leaf sheet, cipher rings, letters, seal | 15–20 |
| QC: full playthrough, then reset | 15–20 |
| Packing | 5–10 |
| **Total** | **~105–155 min** |

At $20/h that is **$35–52**. With practice, an electric screwdriver and a few jigs (magnet pressing, pin cutting) a realistic target is 75–90 minutes, **$25–30**.

### Unit cost

| | v1.1 estimate | v2.0, first units | v2.0, with practice |
|---|---|---|---|
| Materials | $24–32 | $30–46 | $30–46 |
| Labour | $15–20 | $35–52 | $25–30 |
| **True unit cost** | **$39–52** | **$65–98** | **$55–76** |

### What this does to the $84.99 price

| At $84.99 | v1.1 | v2.0 |
|---|---|---|
| Etsy fees | –$8.60 | –$8.60 |
| Shipping | –$11 to –$14 (1.2 kg boxed) | **–$12 to –$16** (the book is ~1.1 kg before its box, so ~1.4–1.5 kg boxed) |
| Materials (midpoint) | –$28 | **–$38** |
| **Left to pay you and the business** | ~$34–37 | **~$22–26** |
| Offsite Ads, when triggered | –$10 to –$13 | –$10 to –$13 |

**That pays about $9–18 an hour for a book that takes 1.5–2.5 hours of hands-on work, and close to nothing on an Offsite-Ads sale.** The model made the book heavier and much more work to assemble than the concept doc assumed. The biggest single lever is the screw count (73 before D44, 60 now); the next is filament weight. Ways out, roughly in order of payoff:

1. **Cut the screw count.** Done where it is safe (D44): the leaf's back plate now snaps in, 13 screws fewer. Every other screw holds a mechanism to the face plate or sits on a lock's load path, so going further means redesigning those mounts, not swapping fasteners.
2. **Lighten the tray** (178 g, the largest print): thinner walls where no mechanism mounts, or open the floor under the back skin.
3. **Buy hardware by the hundred per size** once the rigs fix the sizes.
4. **Price at $89–99**, which the competitor table in the concept doc still supports.

None of this is decided; it's the case for revisiting the price and the fastening before the Founder's Edition.

## Buy first vs. later

**Before the coupons print:** calipers, all four magnet sizes (one seller for the 4×2 and 3×1.5), the dowel kit, the insert kit, one Ø6 shaft, a Ø2 rod, and both screw kits (coupon C3 pull-tests M3 and M2 in printed pilots). Also filament samples, and slice the tray to check §3's weights.

**Before the mechanism rigs:** both spring kits, the Ø3 balls, the Ø3 pins and rod, the M2 nuts and washers, the rest of the filament.

**Before the integrated alpha:** wax seals, ribbon, paper. Decide how the tray fixes to the back cover.

---
*v2.0, 2026-12-09: rebuilt from the 3D CAD model (D42): new magnet sizes, Ø2 hinges, all-Ø3 balls, 22 springs including one extension spring, 60 screws (73 before the leaf's back plate was snap-fitted, D44), PLA+ and bronze PETG, ~1.13 kg of filament per book, and a new per-book cost. v1.1, 2026-12-08: hardware brought in line with D30–D41. When the coupon and rig results are in, update the sizes here and in `cad/book/layout.py`.*
