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
