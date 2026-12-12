# Stage S1: the 1D line probes

**Status (2026-12-12 13:19): diagnostic only.** Every S1 run used artificial viscosity (c_q = 1, c_l = 0.1) and density floors, and the native runs count a wall below 0.01 a₀ as a death. Under Tom's no-fudge rule ([AGENTS.md](AGENTS.md)) none of this supports a physical conclusion; new S1 runs are gated ([SHATTER-STRICT.md](SHATTER-STRICT.md)).

2026-12-12, UNRATIFIED. **Corrected the same day** after an independent review ([REVIEW-ASTRA.md](REVIEW-ASTRA.md)): the selection flags were counted against a looser criterion than the frozen one, and the run count was mis-stated. The corrections are marked. Rules: [SHATTER-PREREG.md](SHATTER-PREREG.md) §3 (frozen before any of this ran). These runs start from a planted hollow vortex, so they are labelled `planted`: they kill nothing and score nothing (COLLIDER-PLAN §1). They are priors for the scheduler.

Receipts: `shatter/receipts/s1.json` (classes per variant and size), `s1n-*.jsonl.gz` (native runs, the ones classified), `s1-*.jsonl.gz` (the 327 numba runs made first, kept as a cross-check). Streams with profiles and states: `tosh:~/amtflow-data/shatter/streams/s1n-*`.

## What ran

- **Runs:** 924 variant-starts (66 variants × 14) and 70 ideal controls, 994 runs in all (corrected: earlier written as 66 × 14 = 994), through `crun` (proto/amtline.ilk; x86_64_v3 on tosh, c99 on cake, the same bits), each to 300 turns of the wall or to its death.
    - The variants are two bases, his defaults (A) and "all swirl loads α_s against v_s" (B), each varied one axis at a time.
    - The starts are 9 sizes, the planted wrong size 152.197, and swirl × ½ and × 2 at the neutron and electron sizes.
- **Checks:**
    - **Reproducible:** all 994 runs re-ran a stretch from a stored state bit for bit.
    - **Ideal controls:** every one persists, so the scheme loses nothing by itself.
    - **Against the oracle:** on the 327 runs made with both, native and numba give the same class every time.

## What it shows (priors)

| | proton sizes (a ≤ 1 c t_r) | electron sizes and above (≥ 137 c t_r) |
|---|---|---|
| A, his defaults (α_s from the pressure) | dies: the swirl halves in under one turn | slowly dying |
| B, all swirl against v_s (k = 1) | swirl, energy and impulse near the wall kept; the broken region's outer edge erodes, from 13 to 7 wall radii in 300 turns at the neutron's size (half-life about 800 turns) | the same with the edge moving one or two shells in 300 turns; classed "persists" at 152.197 and 300, "slowly dying" at 137.04 |

- **Survivors:** 23 variants persist at one size or more. All but two are B-based, and all have k = 1 or 2.
- **No size selection, true or planted:** under the frozen criterion (persists at the size, **dies** at both scanned neighbours) no variant selects 137.04 and none selects the planted wrong size 152.197. *Corrected:* the first version counted B.tr = 4 at 152.197, using "does not persist" for "dies"; both its neighbours are slowly dying, so it is not a hit.
- **The prereg's control:** true and planted both score zero, so the flag shows no specificity for his constant either way.
- **Two scales:** only "never heals" (B.heal = −1, k = 2). It persists at every size and every start, so it selects nothing.
- **Circulation selection:** none under the frozen criterion. *Corrected:* A.test = rate (k = 1) persists at balance at the neutron's size, but at × ½ and × 2 it is slowly dying, not dead, so it is not a hit.
- **Suspect, not yet confirmed:** at large sizes, B's "persists" versus "slowly dying" rests only on the fitted erosion of the edge. There the edge moves by one or two shells, so the split (152.197 against 137.04, with the edge in the same place) is likely grid quantisation. The frozen confirmation runs at 1200 shells and c_q = 2 were running when tosh went offline; until they are back, every large-size class of reading B is labelled **unconfirmed**.
- **Void:** B at a = 0.01 broke the 1 % book limit.

## Go or no-go (reported; the orchestrator decides)

- **SHATTER-PLAN §7 as written:** "variants hold cavities but none selects Γ or size" (now with no flag at all). The plan's next step is S2 for the ring, with Q1 and Z1 recorded as failing. The one variant that holds both scales is "never heals", which selects nothing.
- **What the probes cannot say:** wall circulation is a first-shell quantity, not total angular momentum, and sub-shell erosion is not resolved by reproducible bits (review).
- **COLLIDER-PLAN §7, which wins:** a 1D probe decides nothing. The stop rules are E1 and E3 on evidence runs, which need the 2D planar solver.
- **Our reading:**
    - Reading B is the only family that keeps spin at the scale where it was put, and its weakness is the erosion of the broken region's edge, fastest at the proton's size.
    - His own default, α_s from the pressure, keeps nothing.
    - The next informative step is the 2D planar solver of COLLIDER-PLAN on the generic ensemble, with A and B as its first two variants.
