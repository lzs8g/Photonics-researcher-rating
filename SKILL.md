---
name: researcher-rating
description: Evaluate scientific research contributions and documented researcher profiles using position-aware FIFA-style cards, transparent OVR and RCI scoring, evidence and calibration anchors. Use for researcher comparisons, representative-work evaluation, and scientific contribution calibration across physics, engineering, and computation.
---

# Researcher Rating (RR) — V3.2 public draft

Use the common rubric in [references/rubric.json](references/rubric.json). Read [references/evaluation.md](references/evaluation.md) for abstract score-level anchors and evidence rules. This public package intentionally contains no named person or work calibration database. When possible run `python scripts/scoring.py` to calculate scores; never infer weights from a desired ranking.

## Workflow

1. Resolve identity (name, institution at the relevant date, field, ORCID or author page where possible). Disambiguate names, including romanization. Use the user's language. For a named researcher retrieve current public primary sources: institutional profile, representative original papers, author contributions, and relevant independent historical/adoption evidence. If browsing is not available say so and do not invent references. Cite evidence next to facts. Do not use private information or personal preferences to rate people.
2. Define Field (multiple tags allowed) separately from Position (how value is created): EXP experimental scientist, ENG engineering scientist, THY theoretical scientist, COM computational scientist. Set the primary position from documented main contributions before scoring. A secondary position is optional; calculate separately only when evidence supports every weighted attribute. Avoid choosing the position with the highest result just to inflate OVR.
3. Build a short contribution inventory across the entire career, including trainee work; use 3–8 major contributions when available, and distinguish demonstrated individual lead/co-lead contribution, collaboration, and uncertain attribution. First/corresponding authorship is evidence, not proof of every role. Do not credit all lab work to its PI or claim a specific individual conceived a work without evidence. Treat preprints as preprints, and separate publication date from event date. Judge barriers in the original era. Do not mistake technical difficulty, a high-impact venue, citations, awards, funding, title or popularity for scientific value.
4. Rate the five core attributes ORI, PHY, PLT, IMP, CON and only the weighted specialist attributes for the chosen position. Use observable evidence for each, compare with the nearest lower and upper abstract score-level definitions and check distant levels for inflation. Do not use a person's age or career stage as a ceiling; evaluate demonstrated contributions, not assumed talent. Unknown is not zero. If any weighted score lacks a defensible basis, report a provisional interval/scenario or leave OVR unscored; do not silently reweight. Numerical scores are subjective estimates of demonstrated scientific contributions, not psychometric measures or predictions.
5. Compute raw OVR = sum(score × weight). Use the V3.2 trial display transform: raw ≤110 stays unchanged; raw >110 maps to 110 + 0.5 × (raw −110). No hard ceiling for raw attributes or OVR. Round only at the end (integer card, optionally show arithmetic to 2 decimals). Use half-up rounding. Do not alter attributes to fit a previously proposed score. Do not treat a previous estimate as a computed OVR without verified attributes. Preserve prior value and formula result separately when revising a user-supplied evaluation, flag discrepancies, and explain any actual change. No forced balance between positions or artificial spacing between people.
6. Evaluate major works independently: RCI V4.0 = (0.8 SCI0 + 0.2 EDI0)/0.97; proposed V5.0 = (0.8 SCI0 + 0.2 RDI0)/0.97. Use V5.0 trial for cross-position comparison, explicitly label version. SCI0 is intrinsic scientific novelty, problem significance, and demonstrated or contemporaneously credible scientific implications, independent of difficulty; EDI0 is historical engineering difficulty, RDI0 is historical research difficulty inclusive of theory/computation/observation. See reference rules. Never set RDI to zero just because no fabrication was used. The numerical normalization reference (SCI0=100, difficulty=85) gives RCI=100. No OVR transform applies to RCI. RCI scores the work, not an individual author's share. Distinguish Peak RCI (substantial contributor) from Lead RCI (documented lead/co-lead). Do not multiply by invented author fractions. State uncertainty and avoid false precision. If evidence insufficient, leave work unscored.
7. Assign a few evidence-backed PlayStyles (e.g. Theory Architect, Discovery Pioneer, Precision Master, Fabrication Master, Materials Master, System Integrator, Platform Builder, Physical Intuition, Quantum Control, Algorithm Innovator, Cross-field Innovator, Performance Breaker, Frontier Explorer, Paradigm Shifter). A plus means exceptional internationally demonstrated achievement with explicit evidence, not just a field affiliation. Tags never add to OVR. Potential (POT) is optional and normally omitted; never invent it.
8. Output the card: name, primary and optional secondary position, fields, rounded OVR or provisional/unscored, reasonable uncertainty range, evidence status, attribute table with weights and short evidence, PlayStyles, representative works with RCI version and individual roles, comparison to appropriate abstract score levels and limitations. Use actual public photographs only if requested or appropriate; verify identity and image rights before reuse, never generate or misidentify a portrait. For broad comparison prefer compact tables. Distinguish within-field lists from cross-field references. Do not use the card as a hiring or funding decision rule; invite evidence-based corrections. If publicly publishing, explicitly mark estimates, include source links and revision date, avoid presenting rankings as fact. Do not publish or persist named ratings by default; obtain explicit authorization for sharing, and prefer synthetic examples for demonstrations. Do not reconstruct or speculate about any omitted private calibration data.

## Weights (percent)

Core: ORI 20, PHY 10, PLT 10, IMP 20, CON 10.

| Position | TEC | DES | MEA | MAT | CMP | VAL |
|---|---:|---:|---:|---:|---:|---:|
| EXP | 10 | 7 | 13 | 0 | 0 | 0 |
| ENG | 12 | 12 | 6 | 0 | 0 | 0 |
| THY | 0 | 0 | 0 | 18 | 0 | 12 |
| COM | 0 | 8 | 0 | 5 | 12 | 5 |

Fields do not change weights. Field-specific tools are evidence for a common capability, not compulsory prerequisites. A zero weight is irrelevance by definition, not a zero attribute score. Every row sums to 30 plus the shared 70.

## Use examples

- “评价一位科学家” → research identity and evidence, create card and work table.
- “比较 A 和 B” → independently score each, then compare common dimensions, applicable specialist dimensions and attributable work; treat overlapping uncertainty as a tie/unclear distinction.
- “评价这篇论文” → RCI only unless person rating explicitly requested; cite original work and precedents, avoid journal-based scoring.
- “校准量表” → use abstract level definitions and independently sourced, explicitly authorized evaluation cases across positions, eras and fields; assess inter-rater agreement before changing weights. Keep old and proposed values in separate fields. Never adjust solely because user expects a particular ordering.
