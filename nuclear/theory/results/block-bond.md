# Block-bond (machine #1b): results

Chart-wide binding energy and charge radius from Binyamin's sealed-block picture: each
nucleus is split into α, 2n, 2p, d, t, h, n and p blocks, the blocks are placed on a lattice,
and the energy is the sum of block energies plus block–block contact energies.
Preregistration: [block-bond-prereg.md](block-bond-prereg.md), commit **`2d7d9fa`**, committed
before any comparison. Code: [`block_bond.py`](../machines/block_bond.py) (stdlib, 10.5 s for
10,618 nuclides). Inputs pinned at `d2bda8d`. Earlier gap-fills: [assumptions](../assumptions.md).
Machine spec: [machines.md](../machines.md).

**Bottom line.** Block-bond does not beat conventional systematics anywhere that counts:

- **BB-0** uses zero fitted parameters, with every energy taken from the monograph. Over the
  2,548 measured masses its rms error is **44.8 MeV**. The fixed Geant4 liquid drop gives
  14.6 MeV, and a 5-parameter liquid drop refit on held-out folds gives 3.7 MeV.
- **BB-fit** refits the 9 contact energies. Its out-of-sample rms is **23.4 MeV**, still about
  6 times worse than the 5-parameter liquid drop.

So the failure is in the functional form (contact counting on this geometry), not in the
particular contact values. BB-0's apparently moderate heavy-nucleus error comes from two large
errors that cancel; see driver 1 below. Charge radii are 18% too large (rms 0.87 fm).

## 1. Binding energy on measured masses (AME2020, non-`#`, A ≥ 2, 0 < Z < A)

ΔB = B_model − B_AME, total MeV. Cells: **rms / median |ΔB| / mean ΔB**. A positive mean means
the model overbinds.

| model | k fitted | all (2548) | A 2–19 (93) | 20–59 (333) | 60–119 (665) | 120–199 (989) | 200+ (468) |
|---|---|---|---|---|---|---|---|
| **BB-0** (preregistered, `derived`) | 0 | 44.8 / 23.6 / +16.5 | 6.6 / 3.5 / +1.1 | 14.0 / 11.1 / −10.7 | 23.7 / 19.5 / −14.7 | 40.3 / 27.0 / +18.8 | 81.0 / 79.9 / +78.3 |
| BB-0r (replay ε for 2n, d; sensitivity check) | 0 | 72.8 / 24.6 / +44.0 | 7.7 / 3.9 / +2.0 | 11.8 / 7.9 / −6.0 | 15.6 / 10.6 / −2.2 | 63.9 / 49.9 / +51.1 | 140.7 / 140.0 / +138.5 |
| Geant4 liquid drop (fixed coefficients) | 0 here (5 upstream) | 14.6 / 12.1 / +11.8 | 11.1 / 4.0 / −6.7 | 5.3 / 3.7 / +2.1 | 8.5 / 8.3 / +8.0 | 14.9 / 15.0 / +14.2 | 23.3 / 24.8 / +22.7 |
| **BB-fit**, split H out-of-sample | 9 | 23.4 / 16.3 / −5.8 | 9.8 / 5.5 / +6.7 | 14.3 / 7.5 / −8.1 | 28.5 / 25.7 / −18.9 | 20.8 / 14.3 / −8.9 | 27.5 / 19.4 / +18.6 |
| LD-refit, split H out-of-sample | 5 | **3.7 / 2.0** / +0.0 | 8.9 / 3.2 / −4.1 | 4.1 / 3.0 / +1.7 | 2.9 / 2.1 / +0.9 | 2.6 / 0.8 / −1.1 | 4.3 / 3.4 / +0.7 |

**Region split R: train on A ≤ 40 (256 nuclides), test on A > 40 (2,292).**

| model | k | all test | 20–59 | 60–119 | 120–199 | 200+ |
|---|---|---|---|---|---|---|
| BB-0 (no training) | 0 | 47.2 / 27.1 / +18.9 | 15.7 / 12.7 / −12.8 | 23.7 / 19.5 / −14.7 | 40.3 / 27.0 / +18.8 | 81.0 / 79.9 / +78.3 |
| Geant4 LD | 0 | 15.2 / 13.0 / +13.4 | 4.6 / 4.3 / +3.6 | 8.5 / 8.3 / +8.0 | 14.9 / 15.0 / +14.2 | 23.3 / 24.8 / +22.7 |
| BB-fit (trained A ≤ 40) | 9 | 89.0 / 57.1 / +67.6 | 11.5 / 7.5 / +4.8 | 34.4 / 12.7 / +21.8 | 88.7 / 70.4 / +74.6 | 143.1 / 141.6 / +140.5 |
| LD-refit (trained A ≤ 40) | 5 | 54.9 / 29.0 / +39.1 | 3.7 / 3.2 / −2.4 | 7.6 / 4.5 / +4.8 | 45.2 / 39.5 / +40.8 | 101.9 / 98.1 / +99.6 |

On their training set (A ≤ 40) the rms values are: BB-0 10.4, BB-fit 4.9, LD-refit 2.9 MeV.
Both fitted models extrapolate badly from light nuclei. BB-fit, with 9 parameters, is the worse
of the two.

**Published models, on the same nuclides** (rms / median, MeV, all measured nuclides each
model covers). These models are not like-for-like comparisons. They have tens of parameters,
and most were fit to masses that include these nuclides. Out-of-fit rows (`exp_in_fit_base`
absent) are shown where the model's table has the flag.

| model (k ≈) | n | model | BB-0 same set | BB-fit (oos) same set | LD-refit (oos) same set | out-of-fit: model vs BB-fit |
|---|---|---|---|---|---|---|
| DZ28 (28) | 2457 | 0.43 / 0.23 | 45.6 / 24.6 | 23.8 / 16.8 | 3.20 / 1.92 | — |
| FRLDM2012 (macroscopic, ~10–20) | 2457 | 0.71 / 0.41 | 45.6 / 24.6 | 23.8 / 16.8 | 3.20 / 1.92 | n = 322: 0.93 vs 29.8 |
| FRDM2012 (~30+) | 2457 | 0.61 / 0.31 | 45.6 / 24.6 | 23.8 / 16.8 | 3.20 / 1.92 | n = 322: 0.79 vs 29.8 |
| HFB-24 (~30) | 2457 | 0.56 / 0.34 | 45.6 / 24.6 | 23.8 / 16.8 | 3.20 / 1.92 | n = 121: 0.86 vs 28.4 |
| WS4 (~13 + corrections) | 2457 | 0.29 / 0.19 | 45.6 / 24.6 | 23.8 / 16.8 | 3.20 / 1.92 | n = 121: 0.37 vs 28.4 |
| UNEDF0 (EDF, ~12) | 2484 | 1.43 / 0.79 | 44.8 / 23.8 | 23.4 / 16.3 | 3.26 / 1.93 | — |
| SLy4 (EDF, not mass-fit) | 2479 | 4.76 / 3.09 | 45.0 / 24.0 | 23.4 / 16.3 | 3.25 / 1.92 | — |

Like-for-like by k:

- BB-0 (k = 0) loses to the fixed liquid drop, 44.8 vs 14.6 MeV. It is closer than the Geant4
  drop for only 519 of 2,548 nuclides.
- BB-fit (k = 9) loses to LD-refit (k = 5), 23.4 vs 3.7 MeV.
- Against DZ-style or FRLDM-style few-parameter models, the gap is a factor of 30 to 50.

Full per-model tables are in [block-bond-metrics.json](block-bond-metrics.json).

### Where block-bond is better or worse

- **Only possible win: light nuclei, A ≤ 19.** Leave out the 11 nuclides whose own monograph
  energies define the inputs (²H, ³H, ³He, ⁴He, ⁶Li, ⁷Li, ⁷Be, ¹²C, ¹³C, ¹⁴C, ¹⁴N). On the
  other 82, BB-0 has rms 7.1 MeV vs 11.7 (Geant4 LD) and 9.5 (LD-refit). Its median is
  4.4 MeV vs 4.2 and 3.4, so the lower rms comes from avoiding the liquid drop's worst
  light-nucleus failures, not from being closer on typical nuclei. BB-0 beats LD-refit on
  36 of 82. This is the regime the theory's engine was built in. It is not evidence for the
  chart-wide extension.
- **Worse everywhere for A ≥ 20.** The sign changes along the chart. BB-0 underbinds
  A 20–119 by 11–15 MeV and overbinds A ≥ 200 by about 78 MeV.
- **Neutron excess.** For N − Z ≥ 20, BB-0 overbinds by a mean of +33 MeV (rms 57). The model
  has no symmetry-energy mechanism: each dineutron gains a fixed ε per α contact, so binding
  grows linearly with the number of dineutrons. In the residual map this shows as stripes
  along N − Z.
- **Odd-even.** BB-0 means: even-even +27, odd-A +16, odd-odd +5.6 MeV. The block bookkeeping
  (t blocks on every odd-Z neutron-rich nucleus, lone n/p) gives a large spurious staggering.
  BB-fit turns it into the checkerboard in the map.
- **Light neutron-rich nuclei are the worst light cases.** ¹⁶Be +24.7, ¹¹Li −22.5 (NG's 3t ⊕ 2n
  with no t–t nuclear contact energy, A-BB-4), ¹⁵Be +19.8, ¹⁴Be +14.8 MeV.
- **Shell effects.** Not modelled, and not resolvable: the model's errors (tens of MeV) are
  larger than shell energies (up to about 10–15 MeV). BB-0's mean residual is +12.5 MeV at
  magic Z or N (A > 40) and +19.4 MeV elsewhere. The refit liquid drop shows the usual shell
  pattern (−2.7 MeV mean at magic numbers); block-bond's errors hide it.
- **N = Z nuclei** (42): rms 13.3 MeV, median 4.7. This is machine #1's regime, plus the odd-odd
  d nuclei (19 with a d block: rms 6.3 MeV).

### Residual map

[block-bond-residuals.png](block-bond-residuals.png): three panels, each with N across and Z
up. Top: BB-0. Middle: BB-fit (out-of-sample). Bottom: LD-refit (out-of-sample). Colour
saturates at ±20 MeV: red = model overbinds, blue = underbinds. The bottom strip is the colour
scale from −20 to +20 MeV. Per-nuclide numbers, including partition, contact counts, all
variants, WS4/FRDM residuals and radii, are in
[block-bond-residuals.csv](block-bond-residuals.csv).

### Uncertainty earned, and coverage

For each A band, unc = q68 of |ΔB|. BB-0 uses all measured nuclides (no fit); BB-fit uses
split-H out-of-sample residuals.

| A band | 2–19 | 20–59 | 60–119 | 120–199 | 200+ |
|---|---|---|---|---|---|
| BB-0 q68 (MeV) | 5.6 | 16.1 | 25.6 | 38.9 | 90.1 |
| BB-fit q68 (MeV) | 9.5 | 13.7 | 32.9 | 21.5 | 29.5 |
| BB-fit coverage, fold swap (fold 0→1, 1→0) | 0.65, 0.71 | 0.74, 0.62 | 0.69, 0.66 | 0.69, 0.65 | 0.58, 0.80 |

The bands are honest, but they are wide: about 1–4% of B.

## 2. Estimated (`#`) masses and the region beyond

This section measures agreement, not accuracy. AME `#` values are systematics.

| comparison (rms / median / mean, MeV) | n | BB-0 | BB-fit | LD-refit (all-data fit) |
|---|---|---|---|---|
| vs AME2020 `#` | 1007 | 63.9 / 29.3 / +41.5 | 30.8 / 23.6 / +15.2 | 5.2 / 2.7 / +0.1 |
| vs WS4 on `#` nuclides | 999 | 63.8 / 29.7 / +41.7 | 30.7 / 23.3 / +15.2 | 4.4 / 2.8 / +0.3 |
| vs FRDM2012 on `#` nuclides | 999 | 63.1 / 29.5 / +40.9 | 30.3 / 23.2 / +14.4 | 4.2 / 2.5 / −0.5 |
| vs WS4 beyond AME | 6781 | 142.8 / 126.5 / +127.5 | 179.1 / 91.5 / +135.7 | 25.1 / 15.6 / +18.0 |
| vs FRDM2012 beyond AME | 5862 | 125.8 / 117.3 / +112.6 | 141.8 / 80.7 / +109.8 | 18.4 / 11.7 / +7.9 |

For scale, AME `#` itself agrees with WS4 to 0.75 MeV rms (FRDM 1.57, HFB-24 0.83, DZ28 2.00).
Block-bond disagrees with all of these systematics by tens of MeV, and beyond AME by more than
100 MeV, overbinding the neutron-rich side. The earned 68% band contains 62% of the AME `#`
values for BB-0 and 55% for BB-fit, but only because the bands are wide. **Block-bond
supplies no usable information for the estimated or unmeasured region.**

## 3. Charge radius (zero fitted parameters)

Truth: 907 measured radii (A ≥ 2). Cells: rms / median |Δr| / mean Δr (fm).

| model | all | 2–19 | 20–59 | 60–119 | 120–199 | 200+ |
|---|---|---|---|---|---|---|
| BB-0 radius | 0.87 / 0.91 / +0.86 | 0.41 / 0.43 / +0.36 | 0.67 / 0.69 / +0.67 | 0.83 / 0.81 / +0.82 | 0.94 / 0.95 / +0.94 | 0.90 / 0.93 / +0.90 |
| r₀A^{1/3}, r₀ refit split H (k = 1) | 0.12 / 0.05 / −0.02 | 0.45 / 0.35 / −0.40 | 0.19 / 0.17 / −0.17 | 0.07 / 0.03 / −0.04 | 0.05 / 0.04 / +0.02 | 0.09 / 0.07 / +0.08 |

Published model radii on the same nuclides: WS*-rch 0.02, BSkG3 0.02, HFB-24 0.03, EDFs
0.03–0.05 fm rms. Block-bond radii are a median **18% too large**, as in machine #1. The cause:
an FCC α lattice at d₀ = 4.20 fm has nucleon density 0.076 fm⁻³, about half of nuclear
saturation density (0.16). The light band (2–19) beats r₀A^{1/3} on mean bias, but not on rms.

## 4. Gap-fill assumptions added by this machine

Each entry gives our choice, the alternatives, and the rework cost if the choice is wrong.

- **A-BB-1 — one FCC lattice for every block, greedy placement.**
  - Choice: all blocks sit on α-pocket sites at d₀ = 4.20 fm. The α core is placed first, then
    non-α blocks go to the site with the most α contacts.
  - Alternatives: block-size-dependent spacing (a dineutron is smaller than an α);
    energy-minimising placement; a compressed lattice set by saturation; NG's anchor ⊕/⊖
    ladder instead of explicit geometry.
  - If wrong: contact counts change for every non-α block; radii and Coulomb change by about
    20%. This is the core of the machine. Rework means a new geometry module; the
    energy/scoring code is reusable.
- **A-BB-2 — 2p internal energy = 2n + 0.78 MeV.**
  - Choice: the 0.78 MeV is the α ridge ⟨V_Coul^pp⟩ (NG L950).
  - Alternatives: compute it from the theory's a_pp; drop the 2p block in favour of α-holes
    (⊖).
  - If wrong: about 1 MeV per 2p; small (2p blocks occur only on the proton-rich side).
- **A-BB-3 — α–X contact energy is constant per contact.**
  - Choice: each ε is taken from NG's most saturated light nucleus (¹³C, ¹⁴C, ¹⁴N with 3
    bridges; ⁷Li, ⁷Be with 1). p and 2p are mirrors of n and 2n, with explicit Coulomb.
  - Alternatives:
    - NG's own seam energies are strongly cooperative: d gives 1.00 (1 bridge),
      1.38 (2), 3.39 (3) MeV per bridge. So per-contact constancy is false even inside NG.
    - Replay energies instead of monograph energies (BB-0r).
    - Scale t/h to 3-bridge strength.
    - Use the immersion response χ₁, χ₂ (A12).
  - If wrong: this is the largest single lever on heavy nuclei. BB-0r changes ε_2n by only
    0.68 MeV, yet moves ²⁰⁸Pb by 60 MeV and the A ≥ 200 mean from +78 to +138 MeV.
  - Provenance: the monograph's ¹³C/¹⁴C/¹⁴N energies agree with experiment to 0.003–0.06% and
    were not reproduced by running his scripts (A26). BB-0 is `derived` only in the sense that
    no measured mass is read directly.
- **A-BB-4 — no nuclear contact energy between two non-α blocks.**
  - Alternatives: geometric mean of the α–X values; NG-derived t–t from ¹¹Li (S₂n = 0.369 MeV
    only constrains the 2n); a single fitted value (BB-fit returns ε_xy ≈ 4.0 MeV, about as
    strong as α–X).
  - If wrong: ¹¹Li (−22 MeV) and every heavy nucleus with dineutron–dineutron contacts
    (²⁰⁸Pb has 21) change by about 4 MeV per contact.
- **A-BB-5 — r_E(2p) := r_E(d) = 2.208 fm, and free neutrons add (n/Z)⟨r_n²⟩.**
  - Alternatives: compute r_E(2p) from the theory's own 2p state.
  - If wrong: below 0.01 fm except for a few proton-rich light nuclei.
- **A-BB-6 — features seen in fewer than 3 training nuclides keep their BB-0 value.**
  - This is an implementation guard. It never triggered: all 9 features were fitted in every
    split.

## 5. Top three assumptions driving the error

1. **A28 (with A27): the four-point 2α potential is used for all α pairs.**
   - The piecewise-linear V_BO is 0 at 6 fm, while bare Coulomb there is +0.96 MeV. Summed
     over the α pairs beyond 6 fm, the missing α–α Coulomb is 9 MeV in ⁴⁰Ca, 22 MeV in ⁵⁶Ni,
     76 MeV in ¹⁰⁰Sn and **176 MeV in ²⁰⁸Pb**.
   - Post-hoc diagnostic (not a published variant): restoring bare Coulomb for α pairs
     beyond 6 fm makes BB-0 worse, with rms 92.6 MeV and A ≥ 200 mean **−124 MeV**.
   - So BB-0's +78 MeV heavy overbinding is a −124 MeV underbinding hidden by a +200 MeV
     Coulomb omission. The tabulated V_BO(R) curve (Q21) and the spectator dressing
     (1 + Σ_spec) on α–α Coulomb (NG L960) decide this.
2. **A-BB-3 / A12: contact energies are additive and undressed.**
   - NG's own numbers show contact energy depends strongly on how many bridges a block has.
   - The immersion response that is supposed to bind dineutrons in medium (χ₁, χ₂, Σ_crit
     ≈ 0.08, NG L975) is set to zero.
   - A 0.7 MeV change in ε_2n moves ²⁰⁸Pb by 60 MeV.
3. **A-BB-1 / A29: geometry and contact counting.**
   - At d₀ = 4.20 fm the lattice is at half saturation density, so radii are 18% too large
     and Coulomb is too weak.
   - Counting contacts on a greedy lattice gives volume- and surface-like terms but no
     (N − Z)²/A symmetry term and no shell structure. That is why even 9 free contact
     energies stay at 23 MeV out-of-sample, against 3.7 MeV for a 5-term liquid drop.

## 6. What Binyamin's answers could change (issues #103–#109)

- **Q21 (V_BO curve, dressing, 3B/4B terms):** this is the largest effect, up to hundreds of
  MeV in heavy nuclei. A tabulated V_BO(R) and the spectator rule would fix driver 1. If
  dressing increases α–α Coulomb (anti-screening, factor 1 + Σ_spec > 1), heavy nuclei become
  even more underbound unless contact energies grow with immersion.
- **Q10/Q11 (block energies and χ₁, χ₂):** non-zero χ for 2n/α would make ε depend on
  environment. This is the theory's own mechanism for cooperative binding, and the
  cooperativity seen in NG's light seam energies needs it. It would replace A-BB-3.
- **Q7/Q8/Q9 (partition, anchors, Module 05):** if the intended chart-wide route is the
  anchor ⊕/⊖ two-body ladder (NG L1359–1360), not bond counting, block-bond is the wrong
  machine. The ladder needs anchor energies E_A₀ for about one anchor per 8 nucleons, and
  those must come from somewhere other than measured masses for the result to be `derived`.
  If Module 05 exists privately, it is the thing to test.
- **Q12 (Σ̄_core):** affects radii and E2, not binding at this level.
- **A26-type provenance** of the ¹³C/¹⁴C/¹⁴N monograph energies: if those numbers are
  docstring values rather than solver output, BB-0's light-nucleus agreement is partly
  circular.

## 7. Outputs

| file | content | label |
|---|---|---|
| `nuclear/cards/data/derived/block-bond-binding.json` | BB-0 B/A (keV) for 10,618 nuclides: 2,548 measured, 1,007 `#`, 7,063 beyond (WS4 or FRDM grid); unc from the per-band q68 | `derived` |
| `nuclear/cards/data/derived/block-bond-fit-binding.json` | BB-fit (all-data fit, k = 9) B/A, same nuclides, unc from out-of-sample q68 | `fitted` (whole file) |
| `nuclear/cards/data/derived/block-bond-radius.json` | r_E (fm), unc from the per-band q68 | `derived` |
| `nuclear/cards/data/derived/block-bond-geometry.json` | partition label and contact counts for all nuclides; block coordinates (CM frame, fm) for AME nuclides | `derived` |
| [block-bond-residuals.csv](block-bond-residuals.csv), [.png](block-bond-residuals.png), [metrics.json](block-bond-metrics.json) | per-nuclide residuals and all metrics | — |

One AME `#` nuclide is not in the "vs AME `#`" row (1,007 of 1,008): ³Li (Z = A = 3) falls
outside the domain 0 < Z < A.

**Process notes.**

- The first full run had an off-by-one bug in the α-core energy cache: it gave every nucleus
  the α–α energy of n_α + 1 alphas. A per-nucleus check (⁶He showing one α–α contact) caught
  it. It was fixed, and a cross-check against machine #1's geometry and energy for
  n_α = 1, 3, 4, 13, 25 was added as an assertion.
- No preregistered rule or number was changed after the comparison. The Coulomb-restored
  numbers in §5 are a post-hoc diagnostic and are not written to any card file.
