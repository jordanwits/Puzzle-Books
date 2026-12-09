# Decision Log — Locked Chapters

Running record of design and business decisions. Newest at the bottom.
Status values: **Proposed** (awaiting your agreement), **Accepted**, **Superseded**.

| # | Date | Decision | Status | Rationale / link |
|---|---|---|---|---|
| D1 | 2026-12-08 | Book 1 architecture: rigid book-shaped enclosure with one locked inner leaf and hidden edge compartments (hybrid of options C and B) | Proposed | §2 of [concept evaluation](01-concept-evaluation-and-roadmap.md) |
| D2 | 2026-12-08 | Don't build a modular cartridge system yet. Follow platform conventions (fixed exterior, mounting grid, face plate, standard edge slots, common release interface) and extract the platform after Book 1 | Proposed | §2 |
| D3 | 2026-12-08 | Exterior standard: 210 × 145 × 50 mm for the whole collection | Superseded by D12 | §5 |
| D4 | 2026-12-08 | Launch price target: $84.99 Founder's Edition (numbered, 50 units), not $49.99 | Proposed | §8 |
| D5 | 2026-12-08 | No STL sales of the current flagship | Proposed | §1.3 |
| D6 | 2026-12-08 | Market as 14+; every magnet fully enclosed | Proposed | §1.4 |
| D7 | 2026-12-08 | Six-puzzle chain for *The Missing Professor*: Torn Survey → Compass → Cipher → Reels → Keyhole → Meridian (spine drawer) | Proposed | §4 |
| D8 | 2026-12-08 | Letter reels use 10 symbols per reel (not 26) for legibility at Ø24 mm | Proposed | §4 P4 |
| D9 | 2026-12-08 | Resettability rules: compartments close while locked; locks never take player force; every lock has a hidden service override | Proposed | §4 design rules |
| D10 | 2026-12-08 | Color without AMS: separate parts per color plus manual filament swaps at a set layer height for gold relief; page edges from vertical layer lines | Proposed | §5 |
| D11 | 2026-12-08 | Announce the 7th "collection" book only once three volumes exist | Proposed | §1.3 |
| D12 | 2026-12-08 | Exterior standard: **240 × 160 × 56 mm** (≈ 6 × 9 in large hardcover). Covers overhang the page block by 3 mm at head, tail and fore edge; page block 234 × 154 mm; 37 mm mechanism cavity. To be confirmed by the 2D layout plan in Phase 0 | Accepted (pending 2D layout check) | §5. At 210 × 145 the face was ~10 mm too narrow and the cavity too shallow for the linkages. Cost: filament ~650–810 g (over the 600 g target unless walls are hollowed), print time 20–27 h/unit, ~$2–3 more per unit |
| D13 | 2026-12-08 | Spine drawer narrowed to ~20 × 34 mm section; medallion reduced from Ø40 to Ø32, stored on edge | Proposed | §5, frees width for the compass and slider |
| D14 | 2026-12-08 | Correction: one cover per print plate (two never fit on 256 mm). Cover plates are printed attended during the day for the filament swap | Accepted (fact) | §7 |
| D15 | 2026-12-08 | CAD pipeline: build123d Python scripts are the source of truth (`cad/`); Fusion is used for inspection and experiments (STEP import, Fusion connector to read changes); Bambu Studio is used for slicing (3MF plates grouped by print setting); Blender only for decorative relief and renders | Accepted | [cad-workflow.md](cad-workflow.md). Scripts can be checked automatically (fit, collisions, mass), versioned in Git, and rebuilt from one settings file |
| D16 | 2026-12-08 | Visual direction "Observatory Gilt": an 1899 astronomer's journal in green publisher's cloth with gold line-work outside, and a brass instrument face inside. Canvas: [The Missing Professor — Visual Design](https://claude.ai/artifact/JPDkrDYKLx99EQ27QaivJS), source copy in `design/canvas/` | Proposed | Replaces the concept image's fine filigree and castle illustration, which can't be printed |
| D17 | 2026-12-08 | Palette mapped to filament: Binding Green (matte), Gilt (silk gold), Page Ivory (matte), Parchment (matte tan), Instrument Bronze (silk bronze). Wax Red and Ink are for paper only | Proposed | Four filaments plus gold; order swatches before committing |
| D18 | 2026-12-08 | Typefaces: IM Fell English (italic for titles, roman for paper), Cinzel Bold (series, spine, scales), Homemade Apple (Harrow's hand). All free for commercial use (OFL or Apache) | Proposed | Title ≥ 14 mm capitals; Cinzel ≥ 6 mm type size |
| D19 | 2026-12-08 | Gold rules: lines ≥ 0.8 mm, gaps ≥ 1.0 mm, dots ≥ 2.0 mm, one gold height per face, gold only on faces printed facing up | Proposed | Relief height pending coupon C4 |
| D20 | 2026-12-08 | **Spine becomes a separate onlay plate**, printed face up and clipped into a recess, because gold can't be swapped onto the vertical spine face. Changes the "back cover + spine" part in concept doc §5 | Proposed | Adds one part per book |
| D21 | 2026-12-08 | Fine detail goes on paper: marbled endpapers (hiding the screws), map art on adhesive paper on the tiles, the inner cipher alphabet, the journal, letter and star chart | Proposed | Detail costs nothing on paper and much in filament |
| D22 | 2026-12-08 | Collection identity: every volume shares height, gold, type and band positions, in a different cloth colour. The bottom spine panels form one continuous horizon. Medallion backs are sixths of a hexagon | Proposed | Ties to D11 |
| D23 | 2026-12-08 | Front cover: **variant A (Classic)** is the series cover. The double gold border with orbit corners, series line with keyhole, italic title and volume line stay fixed for all six volumes; only the emblem inside the ring changes per volume. B and C remain on the Cover refinement board for reference (C could return as a special edition or box sleeve) | Accepted | Chosen by you. Passes the 1.0 mm gold-gap check (worst gap 1.12 mm). Generator: `design/cover_variants.py`; chosen cover exported to `design/out/cover_A.svg` |
| D24 | 2026-12-08 | Three surface levels on covers: cloth weave (−0.15 mm), blind-stamped stars (−0.4 mm, no colour), raised gold (+0.6 mm, the only filament swap). Blind recesses keep 1.8 mm from gold | Proposed | Richness at no extra assembly cost |

