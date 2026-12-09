# Locked Chapters — Concept Evaluation & Development Roadmap

*Version 1.3 · 2026-12-08 · Status: pre-prototype. Nothing here has been printed or tested yet.*

*v1.3 change: every mechanism revised after the [engineering review](03-engineering-review.md) (decisions D30–D41). Puzzle 1 has a magnetic lock instead of the notch comb; the compass is built on a hollow post with a drive cam and two wheels; the meridian has decoy holes; the controls are flush with the face; the leaf is 10 mm and the cavity 36 mm. Only the reel-letter colouring is still open.*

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
| Mechanism depth | Constrained by the cartridge interface | **Poor**: a 56 mm book with 4 leaves leaves ~9–11 mm per page; thin FDM mechanisms are fragile | **Best**: ~36 mm of usable depth |
| Print / assembly | Good once it exists; expensive to design first | Many hinges and tolerance stack-up; each leaf needs a latch and a release | **Simplest**: few large parts, flat-printable, no supports |
| Durability | Good | Weakest: leaves get levered by frustrated players | **Best** |
| Puzzle variety | Risk of sameness (your own concern) | Linear by nature (page 1 → 2 → 3) | Flexible: parallel and non-linear paths are possible |
| Competitive overlap | — | **Head-on with Codex Silenda** | Low |
| Time to first product | Longest | Long | **Shortest** |

### Recommendation: C, with one locked leaf, built to platform conventions

Your concept image already shows this hybrid: a **book enclosure (C)** with **one hinged, locked inner leaf (a taste of B)**, and hidden compartments in the page edges. It gets about 80% of the "turning a locked page" magic with one extra hinge instead of four.

On modularity (A): don't build the cartridge system. Instead, build Book 1 under **platform conventions** that cost almost nothing now and become the chassis later:

- Fixed exterior: 240 × 160 × 56 mm (a standard large-hardcover size), with an identical cover, spine and hinge interface across the collection.
- A replaceable **face plate that is also the mechanism plate** (D37): every lock, linkage and catch hangs from its underside on a standard mounting grid (M3 heat-set inserts on a 10 mm grid). The whole mechanism is built and tested on the bench, then dropped into the tray, which is only a shell. Each book is mostly a new face plate plus new mechanisms.
- Standard **edge-compartment slots**: tail-edge drawer, fore-edge door, spine drawer. Each volume picks which to use.
- Standard **lock modules** with a common release interface (each lock moves a release lever by ≥4 mm, against a catch with 2 mm of engagement). The compass in Book 1 can become an astrolabe or a hieroglyph wheel in Book 3 with new artwork and a different code.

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
- Hidden items revealed during play: a sealed letter, a star chart, a cipher disc, a brass key, the final letter and the medallion (Ø30 mm)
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

### P1: The Torn Survey (sliding-tile map with a magnetic lock)

- **Player experience:** inside the cover is the locked inner leaf: Harrow's survey map of the college grounds, cut into a 3×3 sliding puzzle (8 tiles, 1 gap) and scrambled. The journal entry: *"I tore my survey so Ashcombe's men could not read it."* With the bottom row of the map restored, the brass **DRAW** tab at the bottom of the leaf slides, and the leaf swings open. Each bottom-row tile settles into its own square with a faint click.
- **Tiles:** captive on chamfered tongue-and-groove edges (the classic 15-puzzle arrangement), which print without supports. One side rail of the frame screws on after the tiles are loaded.
- **Lock (D31):** each of the three bottom-row tiles hides a 4 × 2 mm magnet, and each tile has it at a different spot (at least 12 mm apart in both directions). Under each bottom square sits a **plug**: a 4 × 2 mm magnet in a PETG cup, standing in a hole through the DRAW bar and pinning the bar to the leaf frame. Only that square's own tile puts its magnet over the plug, which lifts about 1.7 mm clear of the bar. With all three plugs lifted, DRAW slides and withdraws the leaf's latch bolt. An empty square, a tile with no magnet, or a magnet tile in the wrong square lifts nothing. DRAW has a light steel return spring, so the bolt re-extends when the tab is released.
- **Load path:** a yank on DRAW is carried by the three plug cups bearing on the leaf frame (about 1.5 MPa at a 50 N pull, against ~50 MPa yield for PETG). The tiles carry nothing, so design rule 2 holds.
- **Feel (your concern, D31):** a plug pulls back on its tile. The magnets are small and set ~3 mm apart on purpose. Estimates, to be measured on the rig: ~0.25 N of pull to start the lift, ~0.7–0.9 N once seated, and about **0.5 N (50 g) of extra push** to slide a tile out of its own square. It applies to three tiles, only in their own squares. The gap is the tuning knob: more gap, less pull. The floor is set by keeping at least 3× margin over the plug's return force.
- **Return:** a light PETG finger presses each plug down with at least 3× its weight, so the lock also works with the book held upright or upside down. If the finger relaxes over years, gravity still returns the plug whenever the book lies flat.
- **What it checks:** the bottom row only, which is 3 of the 8 tiles. The leaf can open with the top two rows unsolved. That's deliberate: it keeps the lock simple, and the route for P2 crosses the upper rows, so the player still has to finish the map to read it.
- **Status:** the sliding puzzle is **PROVEN**. Magnetic latches are **PROVEN** as a principle (child-safety cabinet locks, magnetic puzzle boxes). This three-plug, position-coded version is **ADAPTED**, and its force numbers are hand estimates until the rig measures them. *(Replaces the notch-and-comb lock, which could not tell an empty square from a correct tile; see [engineering review](03-engineering-review.md) B3.)*
- **Failure modes:** tiles binding → coupons first, 0.25–0.35 mm clearance, chamfered edges. A plug that doesn't lift → 3× force margin, and a polarity jig at assembly (a flipped magnet repels and never opens; the function test catches it). A pull that feels too strong → widen the gap. Map paper peeling where tiles rub → set the paper into a 0.3 mm recess in each tile.
- **Rig tests:** all six orders of the three magnet tiles in the bottom row; the gap in each bottom square with the other two correct; the book flat, upright and upside down; slide-out force; 200 cycles.
- **Reset:** close the leaf until it clicks (ramped latch bolt), then scramble the tiles. Assembly note: tiles go in solved, then get scrambled by sliding, so the puzzle is always solvable.

### P2: The Observatory Compass (combination lock: drive cam and two wheels)

- **Player experience:** a large bronze compass rose (≈64 mm dial, 16 points) with a ratcheting click. The dial is flush with the face and turns with a fingertip in one of four dimples, like a rotary telephone (D30). On the back of the map leaf, Harrow's note: *"My dial keeps the bearings of my last walk to the Observatory. Three turns right to the first. Left, once past it, to the second. Right to the last."* Her last walk is the red dashed route on the solved map, labelled "my walk, 13 Nov.": Chapel → Old Well → Bell Tower → Observatory, with an arrow on each leg. Read against the map's compass star, the legs run exactly NE, S and W. So: three turns right to NE, left past NE to S, right to W. A solid *clunk*, and the tail-edge drawer pops out of the bottom page edge. (The route geometry and how it's read are on the canvas's "The survey map, solved" board.)
- **Mechanism (D32, D33):** a safe lock, built the way real ones are.
  - A **fixed hollow post** (Ø16 mm) stands at the centre. The dial is a ring that turns around it. The post's bore is the keyway for P5, so the keyhole never turns with the dial.
  - A **drive cam** is fixed to the dial. Behind it, two **floating wheels** ride on the post, each with a gate in its rim. Ø3 mm steel drive pins on an 18 mm pin circle carry each wheel after about 340° of reversal, which is why the direction alternates.
  - A **lever** carries the fence and has a nose that rides on the cam's rim, holding the fence off the wheels. When both gates are under the fence, the nose can drop into the cam's notch. The player's own turn of the dial then drags the lever, which pulls a slide that trips the drawer catch. The notch is placed so this happens during the last click *into* W, and the slide stops against the chassis.
  - A steel ball and spring give the 16 clicks. The lever spring is steel and light.
- **This layout is the only one the note fits.** One part fixed to the dial plus two floating wheels needs "three right, left once past, right". A standard safe pack with three floating wheels needs four, three and two turns, and the printed note would be wrong. The demo's dial model (170° of lost motion each side) matches the pin geometry above.
- **Status:** **PROVEN** (this is how safes work). Getting a good feel at ~60 mm in plastic is **ADAPTED**.
- **Re-codable:** each wheel is a gated ring on a 16-tooth splined hub, and the cam sits on the dial through the same spline, so all three bearings can be re-indexed during service. That's what makes clue packs possible.
- **Failure modes:** players feeling the gates → the nose keeps the fence off the wheels except where the notch passes; tight gates (≈1.5× fence width); light spring. The third bearing is where the notch sits, so a player with the first two right who keeps turning will reach it. That's acceptable in a game. Wheel wobble → the Ø16 post gives wide bearing faces. Over-rotation → steel drive pins, and the slide's stop is in the chassis.
- **Reset:** close the drawer (its ramped catch re-engages), spin the dial. The notch's sloped back face lifts the nose out again.

### P3: Harrow's Cipher (Alberti-style cipher disc plus star chart)

- **Player experience:** the drawer holds a wax-sealed letter, a rolled star chart, and a two-ring **cipher disc** (Ø56 mm bronze body; outer ring A–Z and inner ring with the scrambled alphabet QXMRLBZVEKOWJGTAYDNSHCPFIU, both printed on paper, D35). The letter says: *"Set the A of my wheel beneath the initial of the Lion's heart, and read outward from the letters below,"* then gives the cipher **AMLZI**. The journal calls Regulus *Cor Leonis*, the heart of the Lion, and the chart circles and names it. Turning the inner A under the outer **R** and reading outward turns AMLZI into **REGIA** (Latin "royal"; Regulus is "the little king"). Without that setting the same letters read PCEGY.
- **Mechanism:** two printed discs on a snap pivot. Trivial. The outer alphabet sits on a paper ring in a 0.3 mm recess, like the inner one. Gold letters on bronze would be about 2.7:1 contrast and dark brown on bronze about 2.4:1; ink on cream paper is over 10:1.
- **Why it isn't "just a code on paper":** it needs three found items combined, the deduction to link "heart of the Lion" to the chart, and a physical tool. And the star chart has a second use later (P6).
- **Status:** **PROVEN** (the Alberti disc dates from the 1460s).
- **Failure mode:** puzzle frustration, not mechanics. Playtest the wording hard. This is where most hints will be used.

### P4: The Astronomer's Reels (5-reel word lock)

- **Player experience:** five bronze letter reels in a window at the top of the body face, sitting just below the surface and rolled with a thumb (D30). Dial *REGIA* and the fore-edge "pages" swing open as a hidden door, revealing a **brass key** and a slip of paper: *"Where the needle points, the lock is kept."*
- **Mechanism:** the **luggage-lock** principle. Each reel's inner hub has one notch. A **locking bar** runs along the reel axis, pulled toward the fore edge by a steel spring (~3 N) with its tabs resting against the hubs. When the fifth notch lines up, the spring drives the bar ~4 mm and it pulls the fore-edge door's release lever. Nothing else has to be pressed: the door opens as the last reel clicks home. The bar is rigid, so it can't move until all five notches line up, and a player can't feel the reels one at a time.
- **Engineering catch: legibility.** 26 letters on a reel that fits a 33 mm-deep book gives ~2.4 mm per letter. Unreadable, and impossible to print well. **Use 10 symbols per reel** on a ~24 mm reel (≈7.5 mm per face). Each reel carries only the letters needed plus decoys, which also cuts brute-force space to 10⁵.
- **Two-part reels from the start (D36):** a notched hub in PLA+ or PETG carries the load from the bar spring; a bronze letter ring sits on it through a spline. Silk filament has weaker layer bonding, so it stays cosmetic. This is also the luggage-lock clutch layout, so the reels are re-codable from version 1.
- **Status:** **PROVEN** principle. Printed reels at 24 mm are **ADAPTED**. *How the letters get their colour is still open* (coupon C5; see the note in [tolerances.md](tolerances.md)).
- **Failure modes:** reels drifting off position → a steel ball and spring under each reel, clicking into ten notches on the hub. Bar binding → a PETG bar with a generous lead-in chamfer.

### P5: The Hidden Keyhole (warded key plus concealed lock)

- **Player experience:** *"Where the needle points."* The gold star cap at the centre of the compass pivots aside on an off-centre pin and uncovers a keyhole, which nobody notices until told. The brass key goes in, turns a quarter turn, and the **meridian slider** on the face goes from rigid to free.
- **Mechanism (D32):** a **warded lock** at the bottom of the compass's hollow post. The cap and keyhole are in the post's fixed top, so the key always enters at the same angle. The key (flat, 4 mm thick, ~5 mm bit) passes down a 5 × 10 mm keyway, about 25–30 mm, to a rotor under the wheel pack. Fixed wards stop look-alike objects (a pen, a screwdriver) from turning it. A quarter turn swings a crank that draws a **Ø3 mm steel bolt** out of the slider carriage. A steel ball detent holds the rotor in each position, and the key can only be removed in the locked position.
- **The bolt:** it slides in a bore in the chassis, so a shove on the locked slider loads the chassis and the steel pin, never the rotor. The crank withdraws it positively; a spring extends it. Turned back with the slider somewhere else, the bolt rests against the carriage and snaps home when the slider returns to 0°.
- **Status:** **PROVEN**.
- **Failure modes:** **the key snapping.** It's the most-handled small part. Make it in PETG or PLA+, print it flat (its outline then carries the ward cuts in the accurate print plane), use a ≥4 mm thick shank with no thin sections, and give it a chunky bow. Include a spare in the package or offer free replacements. Losing the key is handled by the support policy plus a hidden service override (§9).

### P6: The Meridian (positional push-lock; final reveal)

- **Player experience:** the freed slider moves along a scale marked in degrees of declination, clicking at every 2°. It can be pressed in at any click, and nothing happens. The star chart (from P3) records Regulus' declination. Set the slider to that value and press: a spring pushes the **spine drawer** out of the head of the book, inside the book's own spine. It holds Harrow's final letter and the medallion.
- **Mechanism (D34):**
  - The carriage carries a sprung plunger (the flush knob, D30) with a **Ø2 mm steel pin**. A steel ball detent holds the carriage at each of the 26 positions (−20° to +30° in 2° steps, 3.6 mm apart).
  - Under the slot is a **latch plate** with a blind hole at every position. The pin drops 3 mm into any of them, so every position feels the same, and a pressed slider can't slide. Between holes the pin lands on solid plate.
  - Only the hole at **+12°** goes through. There the pin's last 2 mm pushes one arm of a **rock shaft**: a U-shaped PETG bar (10 × 10 mm section, printed flat) that pivots in two saddles and passes round the head side of the compass. Its other arm presses the spine-drawer catch down.
  - A steel compression spring under the spine drawer gives the pop.
- **Why the decoy holes:** with a single gap, pressing while sliding finds it in two seconds without the star chart. Now a brute-force attempt costs about 25 deliberate presses. That's acceptable in a game.
- **Status:** **ADAPTED** (push-button gate locks and rock shafts are common; this combination is new).
- **Failure modes:** twist in the rock shaft eating the stroke → the 10 × 10 section gives about 0.5 mm of lost motion at 2 N, against a 2 mm stroke. The spring overpowering the catch over time → PETG pawl on a steel striker pin, 2 mm engagement (see rule 5 below). A weak pop → spring choice during prototyping.
- **During play the book lies flat**, so the drawer is pushed out sideways by the spring's stroke (20–30 mm) and the player draws it the rest of the way. It only "rises" when the book is standing.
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
2. **Locks never take player force.** Whatever the player pulls, pushes or turns stops against the chassis, not against a puzzle part: the DRAW bar on its plugs in the leaf frame, the compass slide on a chassis stop, the slider on a steel bolt in a chassis bore, the plunger pin on the latch plate.
3. **Every lock has a hidden service override** (a pin hole under the back-cover label, reaching the release lever). The map leaf is on the front of the stack, so its override is different (D41): the keeper its latch bolt catches on is a slide on the face plate, and a service pin pushes that slide aside. It saves customer support and returns.
4. **Re-codable where cheap:** compass (splined wheels and cam) and reels (two-part, D36), both in v1.
5. **One catch design everywhere (D37).** Each of the three spring-loaded compartments is held by a PETG pawl hooked over a Ø3 mm steel striker pin pressed into the moving part. Engagement is 2 mm; the release lever moves ≥4 mm. The pawl hangs from the face plate with its lock, and the striker sits in a slotted block set with one screw, so the large tray's shrinkage and warp never enter the fit. No PLA face ever carries a spring's preload.
6. **Clicks come from steel (D37).** Every detent is a steel ball on a steel spring: the dial, each reel, the slider, the key rotor. Plastic flexures under constant preload relax, most of all after a hot delivery truck.
7. **Nothing stands above the face (D30).** The closed leaf lies directly on the face plate, so the dial, star cap, reels and slider knob are all flush or recessed. Nothing can snag, and nothing is pressed on in shipping.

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
| Inner leaf (sliding map and its magnetic lock; cross-section below) | 10 mm |
| Face plate (mechanism face) | 2.5 mm |
| Mechanism cavity | ~36 mm |
| Tray floor | 1.5 mm |
| Back-cover skin (green, clip-on service panel) | 2.5 mm |
| **Total** | **~56 mm** |

The 36 mm cavity has two levels. The upper level holds the reels and the compass pack (dial, drive cam and two wheels, about 16 mm deep), with the compass lever and its slide beside the pack. The lower level (~20 mm) holds the P5 lock under the compass post and the P6 rock shaft. Nothing crosses under the compass; the routing is listed after the zone table.

**Nothing stands above the face plate (D30).** The leaf lies directly on it, so every control sits in a well: the dial flush, with four fingertip dimples (Ø12 × 2.5 mm) set between the arms of the rose; the star cap flush, over a dished dial centre; the reel tops 0.5 mm below the surface in a scooped window; the slider knob flush, with a concave thumb pad.

Leaf cross-section at the bottom row (D31):

| Layer | Thickness |
|---|---|
| Tile (its magnet in the top 2 mm, under a glued cap and the map paper) | 4.0 mm |
| Sliding clearance | 0.2 mm |
| Floor | 0.8 mm |
| Space for a lifted plug (2.4 mm plug, 1.7 mm travel) | 2.6 mm |
| DRAW bar | 1.4 mm |
| Back plate | 0.8 mm |
| **Total** | **9.8 mm** (10 mm with the paper on both faces) |

**Hinges (D39).** The spine is rigid, so the front cover can't lie flat like a real book's. It turns on a full-length Ø3 mm steel rod through alternating knuckles at the spine's top outer corner, opens to about 200°, and rests with its fore edge on the table (a slope of about 19°: 52.5 mm of drop over 160 mm). The open cover then puts no load on the hinge. The leaf turns on two short Ø3 mm pins at the top of its spine-side edge, 12 mm in from the spine wall, and that edge is rounded to a 10 mm quarter-circle so it clears as it swings. Opened, the leaf lies on the open cover with Harrow's note facing up. Both hinges go into the shelf-test dummy (§6 step 2), because the knuckle line has to pass as a real book's joint groove.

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
| **Left for compass + slider** | **~99 mm** (needs ~92: Ø64 dial in its well, 18 mm slider slot, margins) |

The spine drawer ends ~155 mm from the head, so the tail drawer can span the full interior width below it.

| Zone | Approx. footprint | Notes |
|---|---|---|
| Reels | 85 × 32 mm window, 5 reels Ø24 × 15 mm wide, axis along width, tops 0.5 mm below the face | Spring-driven lock bar runs along the axis to the fore-edge door lever. Ø26 is possible if legibility needs it |
| Compass | Ø64 flush dial on a fixed Ø16 hollow post; cam and two wheels, ~16 mm deep | Keyhole in the post's top, under the star cap. The lever and slide sit beside the pack on its tail side and run straight to the tail-drawer catch. P5 lock under the post |
| Meridian slider | 18 × 90 mm slot, flush knob | Ø2 mm pin into the latch plate (26 holes, 3.6 mm apart). At +12° it presses the rock shaft, which passes round the head side of the compass to the spine-drawer catch |
| Tail drawer | ~140 × 68 × 30 mm (interior ~134 × 62 × 26) | Holds letter (folded), rolled chart, cipher disc Ø56 |
| Fore-edge door | ~24 × 110 × 32 mm cavity | Hinged on a steel pin at the tail end; key plus note |
| Spine drawer | ~20 (width) × 34 (depth) × 150 (length) mm, slides out the head of the spine | Medallion **Ø30**, standing on edge (the drawer is ~32.8 mm inside, so Ø32 would catch), plus rolled final letter |

**Linkage routing (D34, D37).** Four linkages hang from the face plate, and none crosses another:

- **Compass lever and slide:** at wheel level on the tail side of the compass, straight to the tail-drawer catch.
- **Reel bar:** along the reel axis to the fore-edge door lever.
- **P5 bolt link:** on the lower level, from the rotor under the compass post to the slider's 0° position.
- **P6 rock shaft:** on the lower level, round the head side of the compass, from under the slider's +12° position to the spine-drawer catch.

**Next step before modeling mechanisms:** draw these outlines as a 2D plan in CAD first. It should confirm 240 × 160 and the ~12 mm gap between the reels and the compass that the rock shaft needs.

### Part breakdown and print orientation

| Part | Material and color | Orientation | Notes |
|---|---|---|---|
| Body tray (page edges and floor) | Matte PLA, parchment/cream | Floor down, open top, **no supports** | Walls printed vertically: **0.12–0.16 mm layer lines become the page edges.** That gives realistic pages at no finishing cost |
| Face plate | Matte PLA, parchment tan | **Face up**; swap layer at the relief height | Wells for the dial, reel window and slider; M3 insert grid on the underside for every mechanism (D37). Lettering, rims, ticks and scales in **dark brown** (Engraving Brown) via a filament swap, not gold: gold on tan is unreadable (D26). Minor meridian ticks every 2° |
| Front cover | Matte PLA, deep green + gold | **Face up**; raised relief 0.6–0.8 mm; **manual filament swap** at the relief start height | Gold titling and filigree with no AMS. One cover per plate (two don't fit), so one swap per cover. Ironing on the top surface |
| Back cover + spine | Matte PLA, green + gold | Back cover flat, spine standing (L-profile); **spine onlay** printed separately, face up | The spine face prints vertically, so it can't take a gold swap: a 3 mm onlay printed face up with gold bands and title clips into a recess (D20). Spine drawer cavity inside |
| Back-cover skin | Matte PLA, green | Flat | Clips on; gives service access |
| Inner leaf, tiles | PLA, parchment; tiles in Page Ivory | Leaf and tiles face up | The leaf is three layers screwed together: back plate, frame (plug bores, DRAW-bar channel) and floor. Three tiles carry a capped magnet. Map art printed on adhesive paper and set into a 0.3 mm recess in each tile (D21). Frame lettering is the leaf's dark-brown swap layer. Back of the leaf carries a paper sheet with Harrow's ink sketch of the dial (the three turns, with blanks for the bearings) and her dial note (D29) |
| Mechanism parts | PETG (pawls, DRAW bar, plug cups, rock shaft, latch plate, key) / PLA+ (post, wheels, drive cam, reel hubs) / silk bronze for the dial ring and reel letter rings only (cosmetic, carries no load) | Per part | Batch by material: a single plate of mechanism parts for 3–4 units |
| Drawer, door, spine drawer | PLA parchment / green | Flat | Fronts textured like page edges |

**Hardware per unit (preliminary):**

- **Magnets:** 4× 6×3 mm (cover closure) and 6× 4×2 mm (map lock: three tiles, three plugs).
- **Steel pins:** ~12× Ø3 mm (2 drive pins, 3 striker pins, the slider bolt, leaf and door hinge pins), one Ø3 mm rod for the cover hinge, 1× Ø2 mm (slider plunger).
- **Axle:** 1× Ø6 mm, for the reels only. The compass turns on its printed post.
- **Detents:** 8× steel balls with springs (dial, five reels, slider, key rotor).
- **Other springs:** ~11 (three compartment pops, three pawls, compass lever, reel bar, DRAW return, slider bolt, plunger).
- **Fasteners:** ~14× M3 screws + heat-set inserts.
- Self-adhesive wax seal.

**Magnets are never printed in (D38).** A print pause would turn an overnight plate into an attended one. Each magnet sits in a pocket closed by a printed cap glued at assembly and pull-tested, under paper where it would show. The plug magnets are sealed inside the screwed-shut leaf.

---

## 6. What to prototype first (in this order)

Ordered by *(risk to the whole concept) × (how much of the design depends on it)*:

1. **Tolerance coupons.** Sliding, rotating and press-fit gauges at 0.10–0.50 mm clearances in each filament you'll use. Everything else inherits these numbers. *(1–2 days)*
2. **The shelf test: a dummy closed book.** Tray with page edges, cover with gold relief by color swap, spine, and both hinges (D39). No mechanisms. Put it on a real bookshelf and show it to people who don't know about it. **If this doesn't look premium, the business premise needs rethinking, so learn it in week 2, not month 4.** *(~1 week)*
3. **Letter reels (P4).** The highest-risk small mechanism: legibility, detents, lock-bar reliability. *(1–2 weeks)*
4. **Compass (P2).** Build it as specified: hollow post with a dummy keyway, flush dial with dimples, drive cam and two wheels. Feel and resistance to manipulation decide whether it's satisfying or annoying. *(1–2 weeks)*
5. **Sliding map with the magnetic lock (P1).** Measure the pull on the tiles first, because it sets the gap. Then run the rig tests listed under P1. *(1–2 weeks)*
6. **Release linkages + edge compartments:** the standard catch (rule 5), the rock shaft and the meridian's latch plate, the spine drawer spring. *(2 weeks)*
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
| Inner leaf + tiles + DRAW bar | 72–86 |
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

### Assembly target: 30–40 min

The mechanism is built upside down on the face plate (D37): ~14 screws into heat-set inserts (insert setting can be batched in advance), 10 magnets capped in with a polarity jig, ~14 pins, 8 ball detents, ~11 springs. Then a **functional test of every lock (~5 min)** on the bench, before the plate goes into the tray. Don't skip that test on any unit. Then the drawers, the leaf (tiles loaded solved, then scrambled by sliding) and the paper goods.

### Finishing: zero painting

Color comes from filament plus layer color swaps. The only manual finish is optional Rub 'n Buff on the cover relief for a "deluxe" edition.

---

## 8. Costs and pricing

### Per-unit cost (preliminary)

> **Superseded 2026-12-09.** The CAD model puts a book at ~1.13 kg of filament, 60 screws and 22 springs, so materials are now ~$30–46 and the true unit cost ~$55–98, leaving ~$22–26 at $84.99. The new breakdown is in [shopping list §5](02-prototype-shopping-list.md#5-cost-of-one-finished-book). The tables below are kept for comparison.

| Item | Est. cost |
|---|---|
| Filament ~650–810 g + 10% waste (mixed matte PLA/PETG/silk ≈ $18/kg avg) | $13–16 |
| Hardware (magnets, pins, balls, springs, screws, inserts) | $3–4 |
| Paper goods (journal booklet, letter, star chart, envelope, wax seal, hint booklet) | $2–4 |
| Medallion (printed silk bronze; metal coin later at MOQ ~100: $2–4) | $0.50 |
| Packaging (rigid mailer, insert, tissue, sticker) | $4–6 |
| Electricity + printer wear (nozzles, plate, maintenance) | $1–1.50 |
| **Materials subtotal** | **~$24–32** |
| Labor (assembly + QC + packing, ~45–60 min @ $20/h) | $15–20 |
| **True unit cost** | **~$39–52** |

### What a sale actually nets (Etsy, US, free shipping)

| | At $59.99 | At $84.99 |
|---|---|---|
| Etsy fees (transaction 6.5% + payment ~3% + $0.25 + listing $0.20) | –$6.20 | –$8.60 |
| Shipping (~1.2 kg boxed, US ground) | –$11 to –$14 | –$11 to –$14 |
| Materials (midpoint) | –$28 | –$28 |
| **Left to pay you and the business** | **~$12–15** | **~$34–37** |
| Offsite Ads, when triggered (12–15%) | –$7 to –$9 | –$10 to –$13 |

At $59.99 an Offsite-Ads sale earns ~$3–8 for about an hour of hands-on work plus a day of printer time. **Recommendation: launch at $84.99**, a planned "Founder's Edition" price for the first numbered 50 that sits just under Cluebox. Test $74.99 only if conversion is poor. Personalized/proposal edition: $109–$129.

Clue packs at $12–15 (~$2 cost, ships flat as a letter) and replacement parts are your high-margin lines.

---

## 9. Technical risks and mitigations

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| **Heat deformation of PLA in shipping** (delivery trucks routinely exceed 55–60 °C in summer) | Med | High (warped covers, jammed mechanisms) | Hot-car test (a parked car in summer, or an oven at 55 °C) in beta. Pawls in PETG on steel pins, and no plastic springs or detents (rules 5 and 6). Consider PETG for the tray if PLA fails |
| Tolerance drift (filament brand or batch, printer wear) | High | Med | Coupons per filament batch; buy filament in bulk from one supplier; critical sliding fits get a tuning feature (sandable land or adjustable shim) |
| Large flat covers warping or curling | Med | Med | Ribs on the cover's inner face; brim; textured PEI; 3+ walls; let the bed cool before removal |
| **Players forcing locks** | High | High (returns, bad reviews) | Rule: locks never take player force (§4); steel pins at stress points; hint system so stuck players don't resort to force; hidden service override |
| PLA creep in spring-loaded catches over months | Med | Med | Steel springs; PETG pawls on steel striker pins (rule 5); steel ball detents (rule 6). Run the hot-car test with every spring preloaded |
| Catch fit lost to tray shrinkage or warp | Med | High | Lock and pawl share the face plate; the striker adjusts on a slot; 2 mm engagement against ≥4 mm release travel (rule 5) |
| Map lock pull too strong (tiles stick) or too weak (a plug doesn't lift) | Med | Med | The rig measures it; the gap is the tuning knob; 3× margin; N52 magnets from one supplier |
| A magnet working loose | Low | High (safety) | Capped pockets, a pull test in QC, 14+ labelling (D6, D38) |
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
- [ ] **2D layout plan** of the body face: mechanism outlines and the four linkage paths, to confirm the 240 × 160 × 56 mm size (§5).
- **Exit:** clearance numbers known; name cleared or replaced; exterior size confirmed.

### Phase 1: Shelf test + mechanism rigs (weeks 3–10)
- [ ] Dummy closed book (prototype #2 in §6). Shelf test with ≥5 people.
- [ ] Standalone rigs: reels → compass → sliding-map magnetic lock → key lock.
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
