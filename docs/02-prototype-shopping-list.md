# Prototype Shopping List — *The Missing Professor*, alpha build

*v2.0 · 2026-12-09 · Rebuilt from the 3D CAD model (`cad/book`, 238 parts, decision D42). v1.1 was written from the concept doc before the model existed, and the model changed most of the hardware.*

Everything that isn't printed, for the coupons, the mechanism rigs and 1–2 complete alpha books (roadmap Phases 1–2), plus what one finished book costs. Quantities assume parts will be ruined and redesigned, so packs are sized for iteration, not for one book.

**Where the numbers come from.** Every part in the model carries a material and a role (printed, hardware, spring, paper). Counts, sizes and lengths below are read from the model. Filament weights come from each printed part's modelled volume and surface area (about 1 mm of walls and skins, 15% infill inside), so they are estimates until the parts are sliced. Screws are only partly modelled: the rest are counted from the modules' fastening notes, and the few that are guesses are marked *assumed*. Prices are rough US estimates, not quotes.

## 1. What changed since v1.1

| | v1.1 (concept doc) | v2.0 (CAD model) | Why |
|---|---|---|---|
| Cover closure magnets | 4 × 6×3 mm | **2 × 6×2 mm in the cover, 2 × 6×3 mm in the leaf** | A 6×3 plus its cap doesn't fit the 3.5 mm cover (build report flaw 5) |
| Tile magnets | 3 × 4×2 mm | **3 × 3×2 mm** (the plugs stay 4×2) | 4×2 tiles sat so close to the plugs that the pull more than doubled (flaw 11). 3×1.5 at first; 3×2 since D45, to buy every magnet but the 6×3 in one kit |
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

### Magnets (nickel plated)

| Size | Per book | Where |
|---|---|---|
| 6 × 2 mm | 2 | Cover underside, closure (shell) |
| 6 × 3 mm | 2 | Leaf top, closure partner (leaf) |
| 4 × 2 mm | 3 | Map-lock plugs (leaf) |
| 3 × 2 mm | 3 | Tiles 6, 7 and 8 (leaf), 0.5 mm deeper than the 3 × 1.5 they replace (D45) |

**10 per book.** The tile and plug magnets are a tuned pair: buy both from one seller and keep to that seller, because the rig sets the gap for those exact magnets. The model was drawn for N52; the prototype kit doesn't state a grade (likely N35), which the rig absorbs (D45). Each pocket is closed by a printed cap glued in (D38).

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

**15 Ø3 pieces, 5 Ø2 pieces, one Ø6 axle.** For the prototype every piece is cut from rod (§4): one Ø3 × 300 mm rod covers a book's Ø3 pins (about 165 mm plus cuts), one Ø2 rod of 400 mm or more covers its Ø2 parts (239 + 36 + 12 + 11 + 4.5 mm plus cuts; 300 mm is not enough), and a Ø6 × 300 mm rod gives three axles. The "Buy as" column is the stock dowel to switch to later, if cutting proves slow or cut pins fit the press-fit holes loosely.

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
| M2 × 6 countersunk, into Ø1.6 pilots | 11 | Leaf back plate at the latch end (4), reel bar stop (1), meridian saddle base from below (2), meridian saddle caps (4, *assumed*) |
| M2 × 8 countersunk, into Ø1.6 pilots | 13 | Leaf fore-edge rail (4), compass bracket standoffs (4), key-lock housing and bolt guide into the bracket (5, *length assumed*) |
| M2 × 10 countersunk, into Ø1.6 pilots | 4 | Meridian latch-plate frame |
| M2 × 10 countersunk machine + M2 nut + Ø5 washer | 2 | Compass slide guide studs (through-bolts) |

**About 20 of these heads show on the instrument face** (build report §4). Choose a black-oxide finish so they read as an instrument's screws.

**Into printed pilots:** every pilot position uses a countersunk machine screw from the kits in §4, which cuts its own thread in the plastic: Ø2.5 pilots for M3, Ø1.6 for M2. That is normal for printed parts and fine for the prototype. Screws made for plastic (thread-forming) hold better when a part is taken out for service, and are the production upgrade (§4 links M2 sizes). Coupon C3 tests both pilot sizes, with five drive-in-and-out cycles.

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

## 4. Alpha shopping list

Picked 2026-12-08 and 2026-12-09. Rule: **buy metal hardware wherever it fits, because it's cheap per book; print only the parts that are the product itself.**

**Prices:** hardware prices were checked on the sellers' own pages on 2026-12-09. Tool and filament prices marked ~ are typical ranges for Amazon listings, which couldn't be opened to check. Shipping and tax are not included.

### Hardware

**Every non-Amazon link below was opened and checked on 2026-12-09:** the right size, grade and material, in stock, at the price shown (before shipping and tax). Amazon pages could not be opened here, so the Amazon items were checked from the listings you sent instead. Sellers: Walmart (uxcell and other marketplace sellers) and CNC Kitchen US, with JC Magnetics as the magnet fallback. The magnets, screw kits and springs are from Amazon and were checked from their listings' photos, size tables and prices.

**Magnets: two RHINOCATS packs from Amazon**, picked from their listings on 2026-12-09 (links are Amazon searches, as for the screw kits). The 4-size kit puts the tuned tile and plug pair (3×2 and 4×2) in one batch. Neither listing states a grade: assume N35, slightly weaker than the N52 the model was drawn for. The map-lock rig tunes the tile-to-plug gap for these exact magnets (D45), so buy any repeat order from the same listing.

| Item | Contents that matter | Link | Price | Per book, note |
|---|---|---|---|---|
| RHINOCATS 400 pcs, 4 sizes | 6×2, 5×2, 4×2, 3×2, 100 each | [Amazon search: RHINOCATS 400Pcs small magnets 4 different sizes](https://www.amazon.com/s?k=RHINOCATS+400Pcs+Small+Magnets+4+Different+Sizes) | $12.99 | 6×2: 2 (cover closure); 4×2: 3 (map-lock plugs); 3×2: 3 (tiles). The 5×2 aren't used |
| RHINOCATS 6×3 mm, 150 pcs | 6×3 | [Amazon search: RHINOCATS 6x3mm magnets](https://www.amazon.com/s?k=RHINOCATS+6x3mm+magnets) | $8.99 | 2 (leaf closure), plus 3 for the leaf's service card |

If the rig finds the pull too weak or uneven, the stated-N52 fallback is JC Magnetics: [6×2](https://www.jc-magnetics.com/6mmx2mm-magnet-disc-N52) $16.50/50, [6×3](https://www.jc-magnetics.com/Magnet-N52-6mm-3mm-Discs) $16.00/25, [4×2](https://www.jc-magnetics.com/Magnet-N52-4mm-2mm-Discs) $15.00/50. JC has no 3×2 N52 listed alongside, so the tiles would need re-tuning on the rig.

**Pins and rods: all cut from rod.** Three Amazon rod packs, picked from their listings on 2026-12-09 (links are Amazon searches, as for the screw kits). Every pin is cut to its modelled length; that is about 20 cuts a book (15 Ø3, 5 Ø2), each filed square with a small chamfer, so allow 15–20 minutes. A length stop on the saw helps, most of all for the four 3.4 mm compass drive pins. If cut pins sit loosely in the press-fit holes (leaf hinge pins, strikers), buy only those sizes as stock dowels (§2's "Buy as" column).

| Item | Pack | Link | Price | Per book, note |
|---|---|---|---|---|
| Ø3 × 300 mm rod, 304 stainless (Lyrlidr) | 12 | [Amazon search: Lyrlidr 3 mm x 300 mm 304 stainless steel rod 12 pcs](https://www.amazon.com/s?k=Lyrlidr+12Pcs+3+mm+x+300+mm+304+Stainless+Steel+Rod) | $8.09 | 1 rod: all 15 Ø3 pins (§2) |
| Ø2 × 400 mm rod, 304 stainless (Awclub) | 10 | [Amazon search: Awclub 304 stainless steel round rod 2mm x 400mm 10pcs](https://www.amazon.com/s?k=Awclub+304+Stainless+Steel+Round+Rod+2mm+x+400mm) | $7.59 | 1 rod: cover hinge 239, door pin 36, transfer pin ~12 (dome one end), plunger pin 10.9, star-cap pivot 4.5. One bullet in the listing says 1 mm: measure on arrival |
| Ø6 × 300 mm rod, 304 stainless (uxcell) | 2 | [Amazon search: uxcell 6mm x 300mm 304 stainless steel solid round rod 2pcs](https://www.amazon.com/s?k=uxcell+6mm+x+300mm+304+Stainless+Steel+Solid+Round+Rod) | $9.99 | Reel axle, 81.4 mm: three per rod |
| Ø6 × 250 mm aluminium rod (optional) | 2 | [uxcell 6061, 2 pack](https://www.walmart.com/ip/17164613110) | $9.19 | Six axles for the aluminium-versus-steel A/B test on the reel rig (§6) |
| Steel balls Ø3 mm | 500 | [uxcell 304 stainless, G200](https://www.walmart.com/ip/20800714702) | $10.44 | 10 (8 detents, 2 drawer soft stops) |

**Springs: three Amazon products, picked from their listings on 2026-12-09** (photos, size tables and prices from the listings; links as for the screw kits). Cut each spring to the length the rig settles on: spring steel cuts with flush cutters; file the cut end flat.

| Item | Contents that matter | Link | Price | Per book, note |
|---|---|---|---|---|
| SciWil 390 pcs compression kit, 304 stainless | 0.3 × 2 × 5/10 and 0.3 × 3 × 5/10/15 (20 each); 0.5 × 5 and 0.6 × 6 × 10–30 (15 each); plus 0.4 × 4, 0.7 × 7, 0.8 × 8 | [SciWil 390 pcs on Amazon](https://www.amazon.com/SciWil-Compression-Assortment-Rust-Resistant-Mechanical/dp/B0F47T44GH) | $7.28 | 16 of 22: 8 detents and 2 soft stops (0.3 × 3), 4 light returns (0.3 × 2), door pop (0.5 × 5 × 10), spine-drawer pop (0.6 × 6 × 30). If the 3 mm detent spring binds in the key lock's 3.2 mm bore (model 2.6 OD), use a 0.3 × 2 |
| METALLIXITY 0.5 × 3 mm OD × 35 mm, 10 pcs, 304 stainless | The one diameter the kit lacks | [Amazon search: METALLIXITY compression spring 0.5 x 3 mm x 35 mm](https://www.amazon.com/s?k=METALLIXITY+Compression+Springs+0.5x3mm+OD+35mm) | $7.09 | The 5 mediums: DRAW return, compass slide, key-lock bolt, reel bar (~3 N; a 10 mm piece gives roughly 4 N/mm), tail-drawer pop. About 3 springs a book. The tail-drawer pop sits at 30 mm, so a 35 mm spring pushes over only the first 5 mm; if the listing has a 40–50 mm 0.5 × 3 option, use it there |
| Ruibapa 133 pcs extension kit, zinc-plated | 0.4 × 4 × 10, 15 and 20 mm (6 each); the other 15 sizes are too large for this book | [Amazon search: Ruibapa 133 pcs extension spring kit](https://www.amazon.com/s?k=Ruibapa+133PCS+Extension+Spring+Assortment+Kit) | $8.99 | Meridian rock-shaft return. The model assumed 0.5 mm wire; 0.4 is lighter, so the meridian rig confirms it is strong enough. Alternative: [uxcell stainless 4 mm OD extension, 5 pack](https://www.walmart.com/ip/19939469378) ($8.99) |

**Screws, nuts, washers and inserts.** Two Amazon kits, picked from their listings on 2026-12-09 (the listings' own photos and contents; the links are Amazon searches for the exact titles, because Amazon couldn't be opened here to copy product links). Both are black, 10.9-grade hex-socket flat heads with their own hex keys. One of each covers every screw for **one complete book**; a second M2 kit covers a second book.

| Item | Contents that matter | Link | Price | Per book, note |
|---|---|---|---|---|
| Taiss 841 pcs M3 flat head kit | M3 × 6: 40, M3 × 8: 30 (plus 4–30 mm, nuts and washers) | [Amazon search: Taiss 841PCS M3 flat head screw kit](https://www.amazon.com/s?k=Taiss+841PCS+M3+Screw+Kit+Flat+Head) | $8.99 | M3 × 6: 17 (leaf gutter rail and keeper guide, reel blocks, pawl hanger); M3 × 8: 13 (face plate into the inserts, compass slide stops). Enough for 2 books |
| KOXXIAMOQ 645 pcs M2 flat head kit | M2 × 6: 50, M2 × 8: 20, M2 × 10: 20, nuts 215, washers 215 | [Amazon search: KOXXIAMOQ 645 pcs M2 flat head screw kit](https://www.amazon.com/s?k=KOXXIAMOQ+645+Pcs+M2+Flat+Head+Screw+Assortment) | $6.98 | M2 × 6: 11, M2 × 8: 13, M2 × 10: 6 (4 into the meridian latch-plate pilots, 2 compass slide-guide bolts), 2 nuts, 2 washers. **M2 × 8 is the limit: 20 is one book plus 7 spare**, so buy a second kit for a second book, or reuse the rigs' screws |
| M3 × 5.7 heat-set inserts | 100 | [CNC Kitchen US](https://cnckitchenus.store/products/heat-set-insert-m3-x-5-7-100-pieces) | $10.90 | 11, in the Ø4 bores of the tray bosses. Neither kit has inserts |

**Don't swap screw lengths:** where the book calls for 6 mm, a longer screw can run into a moving part. At the reel bearing blocks, for one, an 8 mm screw would stick 1.75 mm out of the pad into the locking bar's path.

**Check the M2 heads when the kit arrives.** M2 hex-socket flat heads are often about 4.0 mm across; the model's M2 countersinks are 3.8 mm, so a 4.0 mm head would sit about 0.1 mm proud. Measure one with calipers before printing the face plate. If it's oversized, the M2 countersinks get 0.2 mm wider in the CAD.

These are machine screws: they cut their own thread in the printed pilot holes, which is fine for the prototype. For production, McMaster's thread-forming screws for plastic hold better through repeated service ([M2 × 6](https://www.mcmaster.com/95893A165/), [M2 × 8](https://www.mcmaster.com/95893A166/), [M2 × 10](https://www.mcmaster.com/95893A167/)).

| Not linked | |
|---|---|
| Ribbon, ~4 mm | Any craft ribbon (~$5) |
| Wax seals | Left out of this order |

| **Hardware total** | |
|---|---|
| Magnets | $21.98 |
| Pins, rods and balls | $36.11 (plus $9.19 for the optional aluminium rod) |
| Springs | $23.36 |
| Screws, nuts, washers, inserts | $26.87 (two kits and the inserts; $33.85 with a second M2 kit) |
| **Total** | **~$108 before shipping and tax** |

That is below the earlier ~$135–190 estimate. Most packs last well beyond two books: the rods 6–12 books, the magnets about 30, the springs and balls more; the screw kits cover one book, or two with a second M2 kit.

### Tools (skip what you already own)

| Item | Pick | Price | Note |
|---|---|---|---|
| Insert iron and inserts | [Preciva M3 kit: 60 W iron, M3 tip, 360 pcs inserts and screws](https://www.amazon.com/Preciva-Threaded-Inserts-Digital-Soldering/dp/B0F9WDPG6S) | ~$25–35 | |
| Calipers | [Neoteck 6" stainless digital caliper](https://www.amazon.com/Neoteck-inch-Digital-Caliper-Full-Metal/dp/B07F1RCR6Q) | ~$18–25 | |
| Drivers for the screws above: **1.3 mm and 2 mm hex** (M2 and M3 flat heads; the kits include keys, but a driver handle or bits make 60 screws a book bearable) | hardware store | ~$10–15 | **New:** 60 screws per book. A small electric screwdriver with a clutch pays for itself by the third book |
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
| Hardware | ~$85–120 | **~$108** (§4) |
| Tools | ~$75–90 | **~$85–135** |
| Filament | ~$120–140 | **~$160–220** |
| Paper | ~$40–45 | ~$40–45 |
| **Everything** | ~$320–395 | **~$395–510** before shipping and tax |

Hardware went up mostly because the alpha now needs four magnet sizes, M2 screws, Ø2 rod and extension springs on top of what v1.1 had. Most of each pack is left over after two books.

## 5. Cost of one finished book

Replaces the "Per-unit cost (preliminary)" table in §8 of the [concept doc](01-concept-evaluation-and-roadmap.md). Hardware unit prices are assortment-kit prices (the Amazon kits of the first v2.0 list); buying per-size bags in hundreds takes them down further (§6). The prototype packs in §4 are bought for one or two books, so most of each pack is left over; their price per book built is not the product's unit cost.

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

## 6. Cutting the hardware cost: what was tried

*2026-12-09. Each idea was checked against the model, the design rules and current pack prices. Nothing below changes the model yet.*

**Short answer: build the prototype from the current model.** The money is in buying hardware in bulk and in assembly time, not in redesigning parts. The three design ideas worth trying go on the rigs as A/B tests, where finding out costs almost nothing.

### Buying in bulk, no design change

At 100+ books, buying each size in hundreds or thousands roughly halves the hardware:

| Item | Alpha packs (§5) | Bulk, per book | Basis |
|---|---|---|---|
| Magnets (10) | $0.80–1.30 | $0.20–0.40 | 1,000-packs at about 1–4¢ each |
| Ø3 pins (15) | $0.65–1.30 | $0.50–1.00 | Packs of 100 at about $0.10 each (304 stainless); less in 500s |
| Ø2 rod (1 per book) | $1.00–1.40 | $0.60–1.00 | 10 × 450 mm rods for about $10; one 450 mm rod covers a book's Ø2 parts |
| Ø6 axle | $1.20–2.40 | $0.30–1.50 | $0.30–0.50 in aluminium if the A/B test passes; $0.80–1.50 in steel bought by the metre |
| Small Ø2 pins (3) | $0.25–0.40 | $0.10–0.20 | |
| Balls (10) | $0.30–0.60 | $0.05–0.10 | |
| Springs (22) | $0.90–2.60 | $0.70–1.50 | Catalogue sizes in 100s; the stubborn item (see spring sizes below) |
| Inserts (11) | $0.75–1.10 | $0.30–0.45 | $0 if thread-forming screws pass the C3 test |
| Screws (60) | $1.50–2.80 | $0.60–0.90 | Boxes of 1,000 |
| Glue | $0.30–0.50 | $0.30–0.50 | |
| **Hardware** | **$8–14** | **~$4–7** | |

Industrial suppliers are no cheaper at these sizes: a stainless 3 × 10 mm dowel is over $2 each from industrial stock, against about $0.10 in a hobby pack. Stay with hobby and marketplace sellers, and buy one batch per size so the parts stay consistent.

### Design ideas: verdicts

| Idea | Saves per book | Verdict | Why |
|---|---|---|---|
| **Standard pin lengths.** Today the 15 Ø3 pins come in about 9 lengths, and 9 of them are cut from longer stock (plus 5 Ø2 cuts) | ~10 min of cutting and deburring (~$3) | **Do it at the first CAD revision after the rigs** | The rigs will move bore depths anyway. Then set each pin to a stock length (ISO 8734: 8, 10, 12, 14, 16, 20, 22…) and leave only the cover-hinge rod, door pin and axle to cut. Changing six modules now, before anything is measured, would just be redone |
| **Thread-forming M3 screws instead of the 11 heat-set inserts** (tray bosses get a Ø2.5 pilot instead of the Ø4 insert bore) | $0.30–0.90 and 5–8 min | **A/B on coupon C3** | The face plate goes in once, after the bench test, and comes out only for repair. A printed thread survives a handful of refits. Pass if an M3 still holds after 5 remove-and-refit cycles in a Ø7 PLA boss |
| **Aluminium Ø6 reel axle** instead of stainless | $0.50–2.00 | **A/B on the reel rig** | The axle carries ~3 N along its length and almost nothing across it, turning slowly by hand: no job for ground stainless. Run the reels a few hundred turns on each and compare drag and wear |
| **Printed compass drive pins** (part of the PLA+ hubs and cam) instead of 4 cut steel pins | 4 cuts (~3 min), ~$0.10 | **A/B on the compass rig, low priority** | In normal play they only drag free-turning wheels. Whether a forced backward twist ever loads them depends on the cam lifting the lever out first, and the model notes that this lift-out was never checked with geometry. Test with a firm twist both ways |
| **Fewer spring sizes.** Now 22 springs in about 17 sizes | Makes bulk buying possible | **Do it after the rigs** | Once each spring is chosen by feel, pick the nearest of ~5–6 standard sizes. The 8 detents should share one |
| Printed flexures instead of ball-and-spring detents (8 sets) | ~$0.80 and ~8 min | **No** | Design rule 6: a plastic spring under constant preload relaxes, worst in a hot delivery truck. The plug return fingers are flexures only because they carry no preload |
| Two short pins instead of the 239 mm cover-hinge rod | ~$1 | **No** | The rod shares the cover's load across 11 knuckles with 1.2 mm walls; two pins would load two knuckles. Bulk rod saves the same dollar |
| More snap fits, glue, or merged parts in place of the other 60 screws | up to ~15 min | **No, for now** | Checked for D44: every remaining screw holds a mechanism to the face plate or sits on a lock's load path. Fewer would mean redesigning those mounts, a v2 project |

### What it adds up to

| | Now (§5, with practice) | Bulk buying, plus the three A/B ideas passing and standard pins |
|---|---|---|
| Hardware | $8–14 | ~$4–7 |
| Labour | $25–30 | ~$20–25 (about 15 min less) |
| **True unit cost** | **$55–76** | **~$46–65** |

Bulk buying is about half of that saving and needs no decision. The rest depends on rig results.

## Buy first vs. later

**Hardware: order it all at once** from the sellers in §4, since each seller's order is one shipment. The coupons need the magnets, pins, inserts and screws first (C3 pull-tests M3 and M2 in printed pilots); the springs and balls are for the rigs. Before the coupons print you also need the calipers and the filament samples, and slice the tray to check §3's weights.

**Before the mechanism rigs:** the rest of the filament.

**Before the integrated alpha:** ribbon and paper. Decide how the tray fixes to the back cover.

---
*v2.0, 2026-12-09: rebuilt from the 3D CAD model (D42): new magnet sizes, Ø2 hinges, all-Ø3 balls, 22 springs including one extension spring, 60 screws (73 before the leaf's back plate was snap-fitted, D44), PLA+ and bronze PETG, ~1.13 kg of filament per book, and a new per-book cost; §6 weighs ways to cut the hardware cost. v1.1, 2026-12-08: hardware brought in line with D30–D41. When the coupon and rig results are in, update the sizes here and in `cad/book/layout.py`.*
