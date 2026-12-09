# Locked Chapters — Concept Evaluation & Development Roadmap

*Version 1.2 · 2026-12-08 · Status: pre-prototype. Nothing here has been printed or tested yet.*

*v1.2 change: puzzle 2 and 3 descriptions and three parts-table rows brought in line with the current design (playable demo, canvas boards, decisions D20–D28).*

*v1.1 change: exterior enlarged from 210 × 145 × 50 to **240 × 160 × 56 mm**, because the v1 layout didn't fit (see D3/D12 in the [decision log](decision-log.md)). Also corrected an error: only one cover fits per print plate, not two.*

How to read the labels used throughout:

- **PROVEN**: the mechanism exists in shipped commercial or widely printed products. The open question is only tolerances at this scale.
- **ADAPTED**: a proven principle in a new configuration. Expect one or two prototype rounds.
- **THEORETICAL**: plausible on paper, not seen in a printed product. Prototype before you commit the layout to it.

---

## 0. The verdict up front

The concept is viable, but not in the form the brief assumes. Five corrections:

1. **$49.99 is too low.** Once Etsy fees, shipping, packaging, paper goods and your own labor are counted, a $49.99 book barely pays you for the hour of hands-on work in each unit (worked numbers in §8). The direct competitors in wood sell at $85–$100+. **Plan for $79–$89.** At $49.99 the customer reads "plastic toy", which is the exact perception you are trying to avoid.
2. **"3D printed" is a cost, not a selling point.** Customers don't pay more because something is 3D printed, and in this category it often signals cheap. Market the book, the story and the reveal. Mention FDM only in the maker community and in STL sales.
3. **The mechanisms are not your moat.** Every lock in this product is a classic. Anyone with a print farm can copy a physical product in a weekend. What you can actually defend is the brand, the story world, the art, the shelf look of the collection, and how fast you release new volumes. Sell STLs late, if ever, for the flagship (§1.3).
4. **Don't design a platform first.** Build Book 1 as a single excellent product with disciplined internal conventions, then pull the platform out of it. Designing the "universal chassis" before you have shipped one book is the classic year-long overengineering trap the brief asks to avoid.
5. **The 8–14 h print-time target is optimistic.** At the layer heights that make faux page edges look real, and at the enlarged 240 × 160 × 56 mm size, a realistic first estimate is **20–27 h of printer time per unit** (§7). That's fine for validating 20–50 units on one printer, but it is the first scaling bottleneck, not the cost of filament.

---

## 1. Market & differentiation

### 1.1 Competitive landscape

| Product | Format | Price signal | What it owns | Weakness you can exploit |
|---|---|---|---|---|
| **Codex Silenda** | Laser-cut wooden book, sold as a kit; a sequence of mechanical puzzle pages, each unlocking the next | Historically ~$100+ (verify current) | The "locked pages" book format. It's the reference product everyone will compare you to | Looks like a wooden codex, not a book you'd shelve with real books. Assembly kit (hours of build). Thin story. One playthrough |
| **iDventure Cluebox** | Wooden puzzle boxes, themed (Camelot, Davy Jones, Sherlock's Camera, Cambridge Labyrinth) | $85–$100 at retail ([retailer listing](https://ilo307.fidelio.ca/en/Catalog/Details/IDV-LABYR-002)) | Retail distribution, brand, 60–90 min sessions | A box, not a book. No display or collection identity on a shelf |
| **Wooden City Magic Escape Book** | Wooden DIY mechanical kit in book form | Mid-range (verify) | The "escape book" phrase in mass retail | A kit. Wooden-model aesthetic, not an antique-book aesthetic |
| **ForgeCore PlayBook'd** | STL designs: board games (chess, Go, cribbage, sea battle…) that fold into books | STLs on Thangs. Printed copies on Etsy ~$7–$98 ([Thangs](https://thangs.com/designer/ForgeCore/3d-model/PlayBook%27d%20Cribbage-1542348)) | Proves the "game that lives on your bookshelf" idea resonates in FDM | Not escape rooms. Its commercial license means **many print farms sell the same design**. That's a preview of what happens if you sell your STLs |
| **The Printed Secret** | — | — | I couldn't find this product. Send me a link and I'll assess it | — |
| **EXIT / Unlock! / Escape-room-in-a-box** | Card-and-paper, single use | $15–$30 | "Escape room at home" mindshare | Disposable, no physical mechanisms, nothing to display |
| **Etsy puzzle boxes** | Printed or wooden boxes, proposal boxes | $6–$65 | Gift-box and proposal-box search traffic | Generic, no story |

The honest read: the niche *mechanical escape book* exists and has a known reference product (Codex Silenda). **"Escape room you can shelve as a real-looking book, in a matching collection"** is *not* well served. Neither is **"resettable, with new clue packs"** at a mid price.

### 1.2 Strongest differentiation opportunities (ranked)

1. **It looks like a real antique book on the shelf.** None of the wooden competitors pass the "guest doesn't notice it's a puzzle" test. Go all in: matching spine heights, cloth-like texture, gilt titles, page-edge realism. **Spine panorama:** design the six spines so that, shelved together, they form one continuous gilt illustration (a skyline, a star map). That's the collection hook, made visible, and it's a strong short-form video moment ("vol. 4 just completed the picture").
2. **Gifts, personalization and the proposal market.** Print-on-demand lets you do what wood kits can't: a name or date in the cover's gilt, a custom message in the final compartment, a ring-sized final cavity. "Proposal puzzle box" is an established, high-intent Etsy niche, and gift editions carry the best margins. Probably your fastest path to revenue.
3. **Resettable and replayable via clue packs.** Mechanical puzzle products are mostly one-and-done. If the locks can be re-coded (see the design rules in §5), a $12–$15 "Second Edition clue pack" (new journal, new letter, new codes) turns a sale into recurring revenue at near-zero manufacturing cost. Nobody in the table does this well.
4. **Story depth with a cross-volume mystery.** Competitors' stories are wallpaper. A real narrative voice (the professor's journal) plus a meta-plot connecting the volumes gives people a reason to buy vol. 2 that has nothing to do with mechanisms.
5. **Not a differentiator:** "3D printed", "modular", "no electronics". Customers don't care about the first two. The third is a nice-to-mention.

### 1.3 Business-model challenges

- **Digital STL sales:** Selling the flagship's STLs before the physical product is established hands your design to every print farm on Etsy (the PlayBook'd pattern). **Recommendation:** never sell STLs of the current flagship. Consider "maker editions" of a volume once it's 12–18 months old, or sell STL-only *accessories* (display stands, bookends).
- **The six-artifact / seventh-book promise:** Good mechanic, risky announcement. If vol. 1 sells slowly, you're publicly committed to five more books. Ship medallions designed to combine (e.g., six segments of a star disc), keep the story hook open-ended ("the Society kept more than one secret"), and **announce the seventh book only once three volumes exist.**
- **Capacity:** one printer ≈ 20–25 units/month at best (§7). That's fine for validation. Scaling means more printers plus outsourced paper goods, not a better design.
- **One playthrough per buyer:** mitigated by display value, re-gifting (resettable), and clue packs.

### 1.4 IP and compliance (investigate before selling)

- **Trademark:** search "Locked Chapters" on USPTO Trademark Search plus Etsy/Amazon/Google, and in class 28 (games and puzzles). Common phrases often collide. Backup names worth checking: *Gilt & Cipher*, *The Hidden Shelf*, *Bound Secrets*, *Ex Libris Mysteries*.
- **Mechanisms:** combination locks, gated wheel packs, sliding tile puzzles and warded keys are old and unencumbered as principles. Don't copy any competitor's specific puzzle layout or artwork. Design patents can cover a specific product's ornamental appearance.
- **Artwork:** your concept image is AI-generated. That's fine as a reference, but in the US purely AI-generated imagery isn't copyrightable, so final cover art, maps and typography should be human-authored (or substantially human-edited) for the brand to be protectable. Check commercial licenses on every font.
- **Product safety:** strong small magnets and small parts are regulated hazards in **toys for children under 14** (US). Label and market as **14+** ("teens & adults" is OK if the listing says 14+). Fully enclose every magnet. Marketing to younger kids triggers toy-safety testing (CPSIA), which you want to avoid at this stage.
- **Etsy:** 3D-printed items must be from your own designs. That's satisfied here.
- **CAD licensing:** Fusion's free Personal license is non-commercial only. Onshape's free plan makes your documents public. For a commercial product you'll need a paid license of one or the other. Budget for it.

---

## 2. The three architectures

| | **A. Modular chassis** | **B. Locked mechanical pages** | **C. Book-shaped enclosure** |
|---|---|---|---|
| What it is | Standard frame plus swappable puzzle "cartridges" | A stack of hinged leaves; solving each page unlocks the next | A rigid book-shaped tray with cover; puzzles on a deep inner face and hidden in the edges |
| Book feel | Medium | **Highest**: you literally turn locked pages | Medium–high if the edges hide things |
| Mechanism depth | Constrained by the cartridge interface | **Poor**: a 56 mm book with 4 leaves leaves ~9–11 mm per page; thin FDM mechanisms are fragile | **Best**: ~37 mm of usable depth |
| Print / assembly | Good once it exists; expensive to design first | Many hinges and tolerance stack-up; each leaf needs a latch and a release | **Simplest**: few large parts, flat-printable, no supports |
| Durability | Good | Weakest: leaves get levered by frustrated players | **Best** |
| Puzzle variety | Risk of sameness (your own concern) | Linear by nature (page 1 → 2 → 3) | Flexible: parallel and non-linear paths are possible |
| Competitive overlap | — | **Head-on with Codex Silenda** | Low |
| Time to first product | Longest | Long | **Shortest** |

### Recommendation: C, with one locked leaf, built to platform conventions

Your concept image already shows this hybrid: a **book enclosure (C)** with **one hinged, locked inner leaf (a taste of B)**, and hidden compartments in the page edges. It gets about 80% of the "turning a locked page" magic with one extra hinge instead of four.

On modularity (A): don't build the cartridge system. Instead, build Book 1 under **platform conventions** that cost almost nothing now and become the chassis later:

- Fixed exterior: 240 × 160 × 56 mm (a standard large-hardcover size), with an identical cover, spine and hinge interface across the collection.
- A tray with a **standard mounting grid** (M3 heat-set inserts or screw bosses on a 10 mm grid) under a replaceable **face plate**. Each book is mostly a new face plate plus new mechanisms.
- Standard **edge-compartment slots**: tail-edge drawer, fore-edge door, spine drawer. Each volume picks which to use.
- Standard **lock modules** with a common release interface (each lock pulls or pushes a release lever by ≥3 mm). The compass in Book 1 can become an astrolabe or a hieroglyph wheel in Book 3 with new artwork and a different code.

Each new volume should then add **at least two new mechanism types** to keep things fresh, which addresses your sameness concern.

---

## 3. *The Missing Professor*: detailed concept

### Story

**Wrenfield College, autumn 1899.** The great Leonid meteor storm, predicted by every astronomer in Europe, never came. *(This is real history: the 1899 Leonids were a famous public no-show.)* The night it failed, **Professor Elspeth Harrow**, Wrenfield's only woman on the astronomy faculty, vanished from the college observatory. Her rooms were cleared within a day. The college's benefactor, Lord Ashcombe, announced that "her papers were of no consequence."

Weeks later you, her former assistant, receive a parcel: one of her bound journals, sealed shut with her own instruments. Inside the front cover is a note in her hand: *"They will say the sky lied. The sky does not lie. Follow my survey — and trust no one at Ashcombe Hall."*

Working through the book, you retrace her last night. She discovered *why* the storm failed (in reality, Jupiter's gravity had shifted the meteor stream, which wasn't understood until much later). Ashcombe meant to claim the discovery and bury her. She didn't die; she fled with her proof.

**Final reveal:** the spine opens to her last letter, written from a mountain observatory abroad, and a bronze **medallion of the Society of the Hidden Shelf**, a quiet network of scholars who hid each other's work in books. The medallion is artifact 1 of the collection, and the Society is the thread that ties future volumes together.

**Tone:** warm, clever, a little melancholy. Think Victorian scientific romance, not horror. That suits gifting and a 14+ audience.

### Physical contents

- The book (hinged cover, locked inner leaf, body face, three hidden edge compartments)
- *Harrow's Field Journal*: a ~16-page A6 booklet in the cover pocket. Story vehicle, and holds clues
- Hidden items revealed during play: a sealed letter, a star chart, a cipher disc, a brass key, the final letter and the medallion
- A hint booklet (progressive, fold-sealed hints per puzzle) plus an optional QR link to a web hint page
- A reset card

---

## 4. The puzzles

Six puzzles. Information and physical objects flow between them, and **three objects physically travel** from one puzzle to another: the cipher disc, the key, and the map knowledge.

```
 [Cover opens]
      │  Field Journal (story, clues)
      ▼
 P1 THE TORN SURVEY ──(leaf unlocks)──► body revealed
      │ route on the finished map
      ▼
 P2 THE OBSERVATORY COMPASS ──(releases)──► TAIL-EDGE DRAWER
                                             │ sealed letter · star chart · cipher disc
                                             ▼
                                 P3 HARROW'S CIPHER (disc + letter + chart)
                                             │ 5-letter word
                                             ▼
                                 P4 THE ASTRONOMER'S REELS ──► FORE-EDGE DOOR
                                             │ brass KEY · note
                                             ▼
                                 P5 THE HIDDEN KEYHOLE ──► frees the slider
                                             │ declination value (from star chart, P3)
                                             ▼
                                 P6 THE MERIDIAN ──► SPINE DRAWER pops out
                                                     final letter · medallion
```

### P1: The Torn Survey (sliding-tile map with mechanical verification)

- **Player experience:** inside the cover is the locked inner leaf: Harrow's survey map of the college grounds, cut into a 3×3 sliding puzzle (8 tiles, 1 gap) and scrambled. The journal entry: *"I tore my survey so Ashcombe's men could not read it."* With the map restored, a brass pull-tab at the bottom of the leaf can slide, and the leaf swings open.
- **Mechanism:** tiles ride in a captive track (T-profile edges in a slotted frame, so they can't fall out). Each tile's back carries a unique **notch code**: a notch at one of three positions. A **locking comb bar** behind the bottom row has three teeth. It can slide only when the three *correct* tiles sit in the bottom row in the correct order, so all three teeth drop into notches. The comb bar is the pull-tab. At the end of its travel it withdraws the leaf's latch pin.
- **Why it's meaningful:** you can't skip it. Partially solving the image doesn't open the leaf. And the finished map is the information for P2: a dotted route from the Chapel to the Observatory with landmark bearings, read off the map's compass star.
- **Status:** the sliding puzzle is **PROVEN**. The notch-comb verification is **THEORETICAL** (it's a ward/comb principle, but I haven't seen it on a sliding puzzle). Verifying only the bottom row is deliberate: it keeps the mechanism simple and still forces a near-complete solve.
- **Failure modes:** tiles binding from tolerance or flatness → tight-tolerance coupons first, PLA on PLA with 0.25–0.35 mm clearance, chamfered tile edges. Comb catching on wrong tiles → deep, distinct notch positions with ≥4 mm spacing. Wear on tile backs → PETG comb.
- **Fallback if verification fails:** the leaf latch releases via a hidden magnet in the map's compass-star tile, which works only when that tile sits in its home corner. That's **PROVEN** (magnetic puzzle-box latch).
- **Reset:** scramble the tiles. The latch re-engages automatically when the leaf closes (ramped latch pin).

### P2: The Observatory Compass (three-wheel gated combination lock)

- **Player experience:** a large bronze compass rose (≈64 mm dial, 16 points) with a ratcheting click. On the back of the map leaf, Harrow's note: *"My dial keeps the bearings of my last walk to the Observatory. Three turns right to the first. Left, once past it, to the second. Right to the last."* Her last walk is the red dashed route on the solved map, labelled "my walk, 13 Nov.": Chapel → Old Well → Bell Tower → Observatory, with an arrow on each leg. Read against the map's compass star, the legs run exactly NE, S and W. So: three turns right to NE, left past NE to S, right to W. A solid *clunk*, and the tail-edge drawer pops out of the bottom page edge. (The route geometry and how it's read are on the canvas's "The survey map, solved" board.)
- **Mechanism:** a **safe-style wheel pack**. Three printed wheels on a fixed hub, each with a gate (slot) on its rim and a drive pin. The dial drives wheel 1; each wheel picks up the next via drive pins after almost a full turn. That's why the direction alternates. When all three gates line up under the **fence** (a spring-loaded lever), the fence drops into them and the dial's final movement pulls the drawer latch. A PETG flexure or a small steel spring provides detent clicks.
- **Status:** **PROVEN** (this is how safes and many printable combination locks work). Getting a good feel at ~60 mm in plastic is **ADAPTED**.
- **Re-codable:** make each wheel two parts: a gated ring on a splined hub, so it can be re-indexed during service. That's what makes clue packs possible.
- **Failure modes:** sloppy gates let players feel the fence and brute-force by touch → tight gate widths (≈1.5× fence tooth), a fence that only contacts the wheels when the dial is at "open", a light spring. Wheel wobble → wide bearing faces, a 6 mm steel or PETG axle. Over-rotation stress → the drive pins are the weak point, so make them 3 mm steel pins, not plastic.
- **Reset:** close the drawer (its ramped latch catches), spin the dial.

### P3: Harrow's Cipher (Alberti-style cipher disc plus star chart)

- **Player experience:** the drawer holds a wax-sealed letter, a rolled star chart, and a two-ring **cipher disc** (bronze outer ring with A–Z; paper inner ring with the scrambled alphabet QXMRLBZVEKOWJGTAYDNSHCPFIU). The letter says: *"Set the A of my wheel beneath the initial of the Lion's heart, and read outward from the letters below,"* then gives the cipher **AMLZI**. The journal calls Regulus *Cor Leonis*, the heart of the Lion, and the chart circles and names it. Turning the inner A under the outer **R** and reading outward turns AMLZI into **REGIA** (Latin "royal"; Regulus is "the little king"). Without that setting the same letters read PCEGY.
- **Mechanism:** two printed discs on a snap pivot. Trivial.
- **Why it isn't "just a code on paper":** it needs three found items combined, the deduction to link "heart of the Lion" to the chart, and a physical tool. And the disc has a second use later (P6 uses the star chart again).
- **Status:** **PROVEN** (the Alberti disc dates from the 1460s).
- **Failure mode:** puzzle frustration, not mechanics. Playtest the wording hard. This is where most hints will be used.

### P4: The Astronomer's Reels (5-reel word lock)

- **Player experience:** five bronze letter reels at the top of the body face. Dial *REGIA* and the fore-edge "pages" swing open as a hidden door, revealing a **brass key** and a slip of paper: *"Where the needle points, the lock is kept."*
- **Mechanism:** the **luggage-lock** principle. Each reel's inner hub has one flat or notch. When all five align, a **locking bar** can slide, and it pulls the fore-edge door's release lever.
- **Engineering catch: legibility.** 26 letters on a reel that fits a 33 mm-deep book gives ~2.4 mm per letter. Unreadable, and impossible to print well. **Use 10 symbols per reel** on a ~24 mm reel (≈7.5 mm per face). Each reel carries only the letters needed plus decoys, which also cuts brute-force space to 10⁵.
- **Re-codable:** luggage-lock clutch design (letter ring separate from the notched hub, spline-indexed). Proven in commercial locks; more parts. Prototype it in round 2. Version 1 of the lock can be fixed-code.
- **Status:** **PROVEN** principle. Printed reels at 24 mm with clean raised letters are **ADAPTED**: print the reels on their side so letters are crisp layers, and use 0.2 mm raised characters in the gold color-change layer.
- **Failure modes:** reels drifting off position → a detent spring per reel (a printed PETG leaf spring under the reels). Bar binding → a PETG bar with a generous lead-in chamfer.

### P5: The Hidden Keyhole (warded key plus concealed lock)

- **Player experience:** *"Where the needle points."* The compass's central star cap rotates freely, and turning it uncovers a keyhole beneath, which nobody notices until told. The brass key goes in, turns a quarter turn, and the **meridian slider** on the face goes from rigid to free.
- **Mechanism:** a **warded lock**. The key's bit pushes a cam that withdraws a bolt from the slider carriage. Fixed wards stop look-alike objects (a pen, a screwdriver) from turning it. A detent holds the cam in each position.
- **Status:** **PROVEN**.
- **Failure modes:** **the key snapping.** It's the most-handled small part. Make it in PETG or PLA+, print it flat, use a ≥4 mm thick shank with no thin sections, and give it a chunky bow. Include a spare in the package or offer free replacements. Losing the key is handled by the support policy plus a hidden service override (§9).

### P6: The Meridian (positional push-lock; final reveal)

- **Player experience:** the freed slider moves along a scale marked in degrees of declination. The star chart (from P3) records Regulus' declination, and the slider must be set to that value, then pressed *in*. Click: a spring pushes the **spine drawer** up out of the head of the spine, inside the book's own spine. It holds Harrow's final letter and the medallion.
- **Mechanism:** the slider carriage carries a pin. Along the travel sits a latch bar with a single gap. Pressing the slider in is blocked everywhere except at the gap, where it pushes the spine-drawer catch. A compression spring (off-the-shelf steel) under the spine drawer gives the pop.
- **Status:** **ADAPTED** (push-button gate locks are common; this exact linkage is new).
- **Failure modes:** the spring overpowering the catch over time, or PLA creep → PETG catch, metal spring, small catch engagement (≈1.5 mm) with a hardened (steel pin) contact face. A weak pop → spring choice during prototyping.
- **Why end here:** "the spine opens" is the best reveal in the product, hidden in the part of the book that sits on a shelf. It's your hero shot for marketing.

### Gameplay sanity check

| | Est. time | Type | Mechanical or deductive |
|---|---|---|---|
| P1 Torn Survey | 8–12 min | Spatial | Mechanical |
| P2 Compass | 4–8 min | Map reading → sequence | Mechanical |
| P3 Cipher | 8–15 min | Deduction (3 items) | Mostly deductive |
| P4 Reels | 2–3 min | Input | Mechanical (a payoff beat) |
| P5 Keyhole | 3–6 min | Search and observation | Mechanical |
| P6 Meridian | 4–8 min | Cross-reference | Mechanical |
| **Total** | **~30–50 min** | | Within target |

Of six puzzles, only one is "decode something on paper", and it needs a physical tool. Every lock opens a physical thing. Three of the four discoveries happen in the page edges and spine, so the "it's just a book" illusion keeps paying off.

### Design rules that make it resettable and robust

1. **Every compartment can be closed while its lock is locked.** Doors and drawers latch on ramped spring catches. Locks block the *release lever*, never the catch. Reset = close everything + scramble.
2. **Locks never take player force.** A latch bar sits between the player's hand and the lock's internals, and the bar's stop is in the chassis, not in a puzzle part.
3. **Every lock has a hidden service override** (e.g., a pin hole under the back-cover label). It saves customer support and returns.
4. **Re-codable where cheap:** compass (spline hubs) in v1, reels in v1.1.

---

## 5. Internal layout & preliminary dimensions

All dimensions are first estimates, to be revised after the tolerance coupons and the first shell print.

### Exterior: 240 (H) × 160 (W) × 56 (T) mm

Close to a standard US large-hardcover size (6 × 9 in), at the thickness of a 500–600-page novel. It still fits the P2S plate (256 mm) with ~16 mm left over for a brim.

**Why not 210 × 145 × 50 (v1):** the face needed ~145 mm of width but only had ~135 mm, the cavity under the face (~32 mm) left almost no room for the linkages to cross beneath the compass, and at A5 height the book looked short and boxy next to real hardcovers.

**Cover overhang ("squares"):** like a real hardcover, the covers overhang the page block by 3 mm at the head, tail and fore edge. A flush page block is a subtle tell that the book is fake.

| | Size |
|---|---|
| Covers (exterior) | 240 × 160 mm |
| Page block / body tray | 234 × 154 mm |
| Tray interior (2.5 mm walls) | ~229 × 149 mm |

Thickness stack, closed:

| Layer | Thickness |
|---|---|
| Front cover (green, gold relief) | 3.5 mm |
| Inner leaf (sliding map: 4 mm tiles + frame + comb bar) | 9 mm |
| Face plate (mechanism face) | 2.5 mm |
| Mechanism cavity | ~37 mm |
| Tray floor | 1.5 mm |
| Back-cover skin (green, clip-on service panel) | 2.5 mm |
| **Total** | **~56 mm** |

The 37 mm cavity allows two levels: the mechanisms just under the face (compass wheel pack ~20 mm), and the release linkages on a lower level near the floor, so they can cross under the compass without colliding.

### Body face plan (book lying open, spine on the left)

```
   spine                                                fore edge
   ┌──┬──────────────────────────────────────────────────┬────┐  head
   │  │  ┌────────── REELS (5 × 15 mm, Ø24) ──────────┐  │    │
   │S │  │  [R][E][G][I][A]                           │  │    │
   │P │  └────────────────────────────────────────────┘  │ F  │
   │I │                                       ┌──┐       │ O  │
   │N │      ╭────────────╮                   │M │       │ R  │
   │E │     ╱  COMPASS Ø64 ╲                  │E │       │ E  │
   │  │    │   (keyhole     │                 │R │       │ -  │
   │D │    │  under centre  │                 │I │       │ E  │
   │R │     ╲   star cap)  ╱                  │D │       │ D  │
   │A │      ╰────────────╯                   │. │       │ G  │
   │W │                                       └──┘       │ E  │
   │E │                                                  │    │
   │R │                                                  │ D  │
   │↑ │                                                  │ O  │
   │  │                                                  │ O  │
   │  │                                                  │ R  │
   ├──┴──────────────────────────────────────────────────┴────┤
   │      TAIL-EDGE DRAWER (~140 × 68 × 30), full width       │
   │              exits through bottom page edge              │
   └──────────────────────────────────────────────────────────┘  tail
   spine drawer (20 × 34 section) exits at the head;  door ≈ 24 × 110 × 32
```

Width budget across the middle zone (interior 149 mm):

| Item | Width |
|---|---|
| Spine drawer strip (incl. its wall) | ~22 mm |
| Fore-edge door compartment (incl. its wall) | ~26 mm |
| **Left for compass + slider** | **~99 mm** (needs ~85–90) |

The spine drawer ends ~155 mm from the head, so the tail drawer can span the full interior width below it.

| Zone | Approx. footprint | Notes |
|---|---|---|
| Reels | 85 × 32 mm window, 5 reels Ø24 × 15 mm wide, axis along width | Lock bar runs to the fore-edge door lever. Ø26 is possible if legibility needs it |
| Compass | Ø64–70 dial, wheel pack ~20 mm deep | Keyhole under the centre cap; fence pulls the drawer catch via a linkage on the lower level |
| Meridian slider | 14 × 90 mm slot | Carriage pin → spine-drawer catch, via a bar on the lower level under the compass |
| Tail drawer | ~140 × 68 × 30 mm (interior ~134 × 62 × 26) | Holds letter (folded), rolled chart, cipher disc Ø60 |
| Fore-edge door | ~24 × 110 × 32 mm cavity | Hinged on a steel pin at the tail end; key plus note |
| Spine drawer | ~20 (width) × 34 (depth) × 150 (length) mm, slides out the head of the spine | Medallion **Ø32**, standing on edge, plus rolled final letter |

**Next step before modeling mechanisms:** three linkages cross under the face (fence → drawer, reel bar → door, slider → spine catch). Draw the outlines and release paths as a 2D plan in CAD first. It should confirm 240 × 160, or show that a slightly smaller size (e.g., 230 × 155) is enough.

### Part breakdown and print orientation

| Part | Material and color | Orientation | Notes |
|---|---|---|---|
| Body tray (page edges and floor) | Matte PLA, parchment/cream | Floor down, open top, **no supports** | Walls printed vertically: **0.12–0.16 mm layer lines become the page edges.** That gives realistic pages at no finishing cost |
| Face plate | Matte PLA, parchment tan | **Face up**; swap layer at the relief height | Lettering, rims, ticks and scales in **dark brown** (Engraving Brown) via a filament swap, not gold: gold on tan is unreadable (D26). Minor meridian ticks every 2° |
| Front cover | Matte PLA, deep green + gold | **Face up**; raised relief 0.6–0.8 mm; **manual filament swap** at the relief start height | Gold titling and filigree with no AMS. One cover per plate (two don't fit), so one swap per cover. Ironing on the top surface |
| Back cover + spine | Matte PLA, green + gold | Back cover flat, spine standing (L-profile); **spine onlay** printed separately, face up | The spine face prints vertically, so it can't take a gold swap: a 3 mm onlay printed face up with gold bands and title clips into a recess (D20). Spine drawer cavity inside |
| Back-cover skin | Matte PLA, green | Flat | Clips on; gives service access |
| Inner leaf, tiles | PLA, parchment; tiles in Page Ivory | Leaf and tiles face up | Map art printed on adhesive paper and applied to the tiles (D21). Frame lettering is the leaf's dark-brown swap layer. Back of the leaf carries a paper sheet with Harrow's ink sketch of the dial (the three turns, with blanks for the bearings) and her dial note (D29) |
| Mechanism parts | PETG (springs, flexures, latches, key) / PLA+ (wheels, reels) | Per part | Batch by material: a single plate of mechanism parts for 3–4 units |
| Drawer, door, spine drawer | PLA parchment / green | Flat | Fronts textured like page edges |

**Hardware per unit (preliminary):** ~6× 6×3 mm neodymium magnets (cover closure, leaf), 4× 3 mm steel dowel pins (hinges, drive pins), 1× 6 mm axle, 2–3 compression springs, ~10× M3 screws + heat-set inserts, self-adhesive wax seal.

---

## 6. What to prototype first (in this order)

Ordered by *(risk to the whole concept) × (how much of the design depends on it)*:

1. **Tolerance coupons.** Sliding, rotating and press-fit gauges at 0.10–0.50 mm clearances in each filament you'll use. Everything else inherits these numbers. *(1–2 days)*
2. **The shelf test: a dummy closed book.** Tray with page edges, cover with gold relief by color swap, spine. No mechanisms. Put it on a real bookshelf and show it to people who don't know about it. **If this doesn't look premium, the business premise needs rethinking, so learn it in week 2, not month 4.** *(~1 week)*
3. **Letter reels (P4).** The highest-risk small mechanism: legibility, detents, lock-bar reliability. *(1–2 weeks)*
4. **Compass wheel pack (P2).** Feel and resistance to manipulation decide whether it's satisfying or annoying. *(1–2 weeks)*
5. **Sliding map with comb verification (P1).** The theoretical part. Prototype it as a standalone test rig and keep the magnetic-tile fallback ready. *(1–2 weeks)*
6. **Release linkages + edge compartments + spine drawer spring.** *(2 weeks)*
7. **Key and warded lock (P5).** Low risk, so last. *(days)*

Build each mechanism as a **standalone test block**, not inside the book. Iterating on a 40 g test print takes 1 hour; iterating inside the full tray takes 8.

---

## 7. Manufacturing complexity

### Material estimate (preliminary, not yet sliced)

| Part | Est. grams (240 × 160 × 56) |
|---|---|
| Body tray | 190–255 |
| Face plate | 58–70 |
| Front cover | 77–90 |
| Back cover + spine | 98–118 |
| Back-cover skin | 40–48 |
| Inner leaf + tiles + comb | 70–83 |
| Drawers / door | 55–68 |
| Mechanisms, key, disc, medallion | 60–80 |
| **Total** | **~650–810 g** + ~10% failures/purge |

This is **over the 600 g target**. The v1 size (210 × 145 × 50) was ~515–645 g; the outer shell parts grow ~28% with the larger size, while the mechanisms stay the same. Ways to recover ~60–100 g: hollow the page-edge walls (two thin skins with sparse infill instead of solid), lightening pockets in the face plate back, and 2 walls instead of 3 on hidden surfaces. A realistic target after optimization is **~570–730 g**. Slicing the first real models will settle it.

### Print time

- Visible parts at 0.12–0.16 mm layers (page edges, covers) are slow. The tray alone is ~8–10 h at 56 mm tall.
- Realistic first estimate: **20–27 h of printer time per unit**, spread over 6–8 plates.
- **One cover per plate.** A 160 mm cover leaves no room for a second one beside it on a 256 mm plate (this was also true at 145 mm). So the front cover and the back cover + spine are each a separate plate, each with its own manual filament swap for the gold relief. Small parts can share those plates around the cover.
- **Optimization levers:** 0.6 mm nozzle for hidden structure (tray interior ribs, face-plate back); variable layer height (fine only on the outer walls); batching mechanism parts and small gold-relief parts across several units per plate; and fewer color swaps by grouping all green parts.
- **Capacity:** one P2S running ~20 h/day ≈ **just under 1 unit/day → 20–25 units/month** after failures and downtime. Fine for validation, not for a holiday spike. The filament swaps mean cover plates need someone present at the swap layer, so schedule them for daytime and run unattended plates (tray, mechanisms) overnight.

### Assembly target: 25–35 min

~10 screws into heat-set inserts (insert setting can be batched in advance), ~6 magnets press-fit or glued, ~4 pins, springs, the drawer, the paper goods, then a **functional test of every lock (~5 min)** before closing it up. Don't skip that test on any unit.

### Finishing: zero painting

Color comes from filament plus layer color swaps. The only manual finish is optional Rub 'n Buff on the cover relief for a "deluxe" edition.

---

## 8. Costs and pricing

### Per-unit cost (preliminary)

| Item | Est. cost |
|---|---|
| Filament ~650–810 g + 10% waste (mixed matte PLA/PETG/silk ≈ $18/kg avg) | $13–16 |
| Hardware (magnets, pins, springs, screws, inserts) | $2–3 |
| Paper goods (journal booklet, letter, star chart, envelope, wax seal, hint booklet) | $2–4 |
| Medallion (printed silk bronze; metal coin later at MOQ ~100: $2–4) | $0.50 |
| Packaging (rigid mailer, insert, tissue, sticker) | $4–6 |
| Electricity + printer wear (nozzles, plate, maintenance) | $1–1.50 |
| **Materials subtotal** | **~$23–31** |
| Labor (assembly + QC + packing, ~45–60 min @ $20/h) | $15–20 |
| **True unit cost** | **~$38–51** |

### What a sale actually nets (Etsy, US, free shipping)

| | At $59.99 | At $84.99 |
|---|---|---|
| Etsy fees (transaction 6.5% + payment ~3% + $0.25 + listing $0.20) | –$6.20 | –$8.60 |
| Shipping (~1.2 kg boxed, US ground) | –$11 to –$14 | –$11 to –$14 |
| Materials (midpoint) | –$27 | –$27 |
| **Left to pay you and the business** | **~$13–16** | **~$35–38** |
| Offsite Ads, when triggered (12–15%) | –$7 to –$9 | –$10 to –$13 |

At $59.99 an Offsite-Ads sale earns ~$4–9 for about an hour of hands-on work plus a day of printer time. **Recommendation: launch at $84.99**, a planned "Founder's Edition" price for the first numbered 50 that sits just under Cluebox. Test $74.99 only if conversion is poor. Personalized/proposal edition: $109–$129.

Clue packs at $12–15 (~$2 cost, ships flat as a letter) and replacement parts are your high-margin lines.

---

## 9. Technical risks and mitigations

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| **Heat deformation of PLA in shipping** (delivery trucks routinely exceed 55–60 °C in summer) | Med | High (warped covers, jammed mechanisms) | Hot-car test (a parked car in summer, or an oven at 55 °C) in beta. Make latches and flexures in PETG. Consider PETG for the tray if PLA fails |
| Tolerance drift (filament brand or batch, printer wear) | High | Med | Coupons per filament batch; buy filament in bulk from one supplier; critical sliding fits get a tuning feature (sandable land or adjustable shim) |
| Large flat covers warping or curling | Med | Med | Ribs on the cover's inner face; brim; textured PEI; 3+ walls; let the bed cool before removal |
| **Players forcing locks** | High | High (returns, bad reviews) | Rule: locks never take player force (§4); steel pins at stress points; hint system so stuck players don't resort to force; hidden service override |
| PLA creep in spring-loaded catches over months | Med | Med | Metal springs, PETG catches, no constant-load PLA flexures |
| Lost or broken key | Med | Low | Thick PETG key, spare included, free replacement (STL-printed, ships as a letter) |
| Players feeling the combination by touch | Med | Low–Med | Fence lifted off the wheels except at open; tight gates. Acceptable residual: it's a game, not a safe |
| Mechanism dependencies → one failure stalls the whole game | Med | High | Service override on every lock; full lock test of every unit before shipping |
| Color swap misses or layer shifts on covers | Med | Low | One cover per plate, swap attended during the day; check the first layers after the swap; spare-part inventory |
| Print time blows the throughput target | High | Med | Expected, see §7. Plan capacity around ~1/day/printer |
| Puzzle too hard or too easy | High | High | Blind playtests with ≥10 strangers before launch (§10) |
| Paper goods look cheap | Med | Med | Heavy cream stock, real-looking wax seal (self-adhesive), aged typography. This is cheap to get right and drives perceived value |

---

## 10. Roadmap: concept → prototype → market

Assuming ~10–15 h/week of your time. Calendar estimates; adjust once phase 1 shows your real pace.

### Phase 0: Foundations (weeks 1–3)
- [ ] Choose CAD. **Recommendation: Fusion** (strong assemblies and joints, local files, cheaper commercial license than Onshape). Onshape is the alternative if you want Git-like branching. Either way, budget for a commercial license before selling.
- [ ] CAD fundamentals: sketches, constraints, parameters (put the 240/160/56 exterior, 3 mm cover overhang, wall thickness and clearances in a **parameter table** from day one, so a size change later is a single edit), assemblies, joints.
- [ ] Print the tolerance coupons in each material and record the results in `docs/tolerances.md`.
- [ ] Trademark search for the name. Decide the name before you make any branding.
- [ ] **2D layout plan** of the body face: mechanism outlines and the three linkage paths, to confirm the 240 × 160 × 56 mm size (§5).
- **Exit:** clearance numbers known; name cleared or replaced; exterior size confirmed.

### Phase 1: Shelf test + mechanism rigs (weeks 3–10)
- [ ] Dummy closed book (prototype #2 in §6). Shelf test with ≥5 people.
- [ ] Standalone rigs: reels → compass → sliding-map comb → key lock.
- [ ] **Start filming now.** Mechanism test footage is your first marketing content (build-in-public on TikTok, Shorts, Instagram, r/3Dprinting, r/puzzles, r/EscapeRoom). Open a waitlist page. You know React, so a single page is an evening's work.
- **Exit:** every mechanism works for 200+ cycles on the rig; the shelf test passes.

### Phase 2: Integrated alpha (weeks 10–15)
- [ ] 2D linkage layout first, then the full assembly in CAD.
- [ ] Alpha print in single-color "grey box" form. Full play-through by you.
- [ ] Write the full story, journal and letters (in parallel; this is your strength and needs no printer).
- **Exit:** a complete play-through with no mechanical failures.

### Phase 3: Playtesting (weeks 15–20)
- [ ] 2–3 alpha copies. **Blind playtests: ≥10 groups who don't know you well.** Watch silently; log time per puzzle, hints used and moments of confusion.
- [ ] Iterate puzzle wording, the hint system and the web hint page.
- **Exit:** median completion 35–55 min; ≥80% finish without contacting you; players say "wow" at the spine.

### Phase 4: Beta and manufacturing readiness (weeks 20–26)
- [ ] Final aesthetics: human-made art, gold relief, cover typography, paper goods.
- [ ] DFM pass: plate layouts, measured (not estimated) grams and hours per unit, an assembly jig, a written assembly SOP, a QC checklist.
- [ ] Durability: 500 open/close cycles, every lock 200 cycles, drop test in packaging, hot-car test, a real shipping test (mail 3 to friends in different states).
- [ ] Product photography and the hero video (spine-drawer reveal).
- **Exit:** a unit that survives shipping, with a known true cost.

### Phase 5: Soft launch (weeks 26–32)
- [ ] Limited **numbered Founder's Edition (50 units)** at $84.99 on Etsy plus your own site (Shopify/Stripe). Pre-orders to the waitlist first.
- [ ] Measure: conversion, return/issue rate, reviews, which videos drive sales.
- **Exit decision:** if the 50 sell within ~6–8 weeks with good reviews → plan printer #2, the proposal/personalized edition, and volume 2. If not → diagnose (price? photos? concept?) before building more.

### Phase 6: Scale (after validation)
- Second and third printers; outsourced paper goods; metal medallions.
- Clue pack #1 (re-coded compass and reels; new journal).
- Volume 2 on the platform conventions extracted from vol. 1.
- Optional digital companion (React): ambient soundtrack, progressive hints, collection tracker. Keep it optional.

---

## 11. Open questions for you

1. Is "The Printed Secret" a product you've seen? A link would let me assess it.
2. How many hours per week can you realistically commit? This sets the roadmap dates.
3. Are you comfortable at the $79–$89 price, or do you want to explore a cheaper "Pocket Edition" (smaller, 3–4 puzzles, ~$45) as a second product rather than discounting the flagship?
4. US-only at launch, or international? International shipping cost changes the pricing math.

---

### Sources
- [ForgeCore PlayBook'd on Thangs](https://thangs.com/designer/ForgeCore/3d-model/PlayBook%27d%20Cribbage-1542348) · [PlayBook'd Go](https://thangs.com/designer/ForgeCore/3d-model/PlayBook%27d%20-%20Go-1563503)
- [Etsy book-style game listing (licensed ForgeCore print)](https://www.etsy.com/listing/4450327324)
- [iDventure Cluebox retailer pricing](https://ilo307.fidelio.ca/en/Catalog/Details/IDV-LABYR-002) · [Cluebox Sherlock's Camera](https://www.nobleknight.com/P/2148353778/Sherlocks-Camera) · [Asmodee UK Pyramid of the Sun](https://www.asmodee.co.uk/products/idvpuz0197-pyramid-of-the-sun)
- Codex Silenda and Wooden City details are from general knowledge and still need checking against current listings. "The Printed Secret" was not found.
