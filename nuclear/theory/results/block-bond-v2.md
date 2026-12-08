# Block-bond v2 (machine #1b, iteration 2): results

Chart-wide binding energy and charge radius from Binyamin's sealed-block picture. v2 replaces
v1's four-point α–α potential with the recomputed V_BO curve, puts Coulomb between every charged
block, makes each non-α block's binding depend on its environment (NG's immersion form,
calibrated only on NG's own light-nucleus energies), and optimises the geometry.
Preregistration: [block-bond-v2-prereg.md](block-bond-v2-prereg.md), commit **`7d4878f`**,
committed before any comparison. Code: [`block_bond_v2.py`](../machines/block_bond_v2.py)
(model, optimiser), [`block_bond_v2_run.py`](../machines/block_bond_v2_run.py) (chart driver),
[`block_bond_v2_score.py`](../machines/block_bond_v2_score.py) (scoring, card JSON). v1:
[block-bond.md](block-bond.md). Upstream pin `d2bda8d`.

**Bottom line: v2 fails, and fails worse than v1.** All four preregistered verdict criteria
fail (section 8 of the prereg).

| criterion | threshold | result |
|---|---|---|
| v2 improves on v1 | BB2-0 all-measured rms < 44.8 **and** split-R < 47.2 MeV | **288.3** and **303.8** MeV: fails |
| competitive at k = 0 | ≤ 14.6 MeV (fixed Geant4 drop) | 288.3: fails |
| BB2-fit like-for-like with LD-refit (k = 5) | split-H oos ≤ 3.7 **and** split-R ≤ 54.9 MeV | **27.6** and **115.4**: fails |
| drip line | counts only | 93/129 observed nuclides bound, 1/11 unbound ones unbound (LD-refit 120/129, 11/11) |

The cause is precise. NG's light-nucleus seam energies are cooperative: per-contact binding grows
with the number of contacts. Fitting NG's own immersion form S = χ₁Λ̃ − ½χ₂Λ̃² to them gives
χ₂ < 0. Extrapolated from the calibrated range (Λ̃ ≤ 0.27, at most 3 contacts) to bulk
coordination (Λ̃ ≈ 0.52), each dineutron in a heavy nucleus is bound by about 45 MeV. ¹⁴C,
where it was calibrated, gives 13 MeV, and the measured S_2n of heavy nuclei is 10–16 MeV. Binding
therefore grows almost linearly with the number of 2n blocks. That gives overbinding of
+486 MeV mean at A ≥ 200, a neutron-excess slope of 39 MeV per unit I²A, and no neutron drip
line anywhere on the chart. The geometry optimiser makes it worse, because it finds the
configurations that exploit the immersion term: dineutrons interleaved among α blocks, and in
373 nuclides α pairs stacked on top of each other through V_text's soft core.

What v2 fixed: the α–α part. With the full curve and Coulomb everywhere, α-conjugate nuclei
up to ⁴⁰Ca are within +0.3 to +5.3 MeV of experiment (v1: −0.2 to −6.2), with zero fitted
parameters. That success is confined to N = Z: ⁵⁶Ni is +18 and ¹⁰⁰Sn +74 MeV.

## 1. Binding energy on measured masses (AME2020, non-`#`, A ≥ 2, 0 < Z < A, n = 2,548)

ΔB = B_model − B_AME (MeV, total). Cells: **rms / median |ΔB| / mean ΔB**. A positive mean
means the model overbinds.

| model | k | all | 2–19 (93) | 20–59 (333) | 60–119 (665) | 120–199 (989) | 200+ (468) |
|---|---|---|---|---|---|---|---|
| **BB2-0** (preregistered, `derived`) | 0 | **288.3** / 223.0 / +234.0 | 12.8 / 4.3 / +7.8 | 35.0 / 23.9 / +28.0 | 113.5 / 98.8 / +104.4 | 301.0 / 293.9 / +292.5 | 491.7 / 490.4 / +486.1 |
| v1 BB-0 | 0 | 44.8 / 23.6 / +16.5 | 6.6 / 3.5 / +1.1 | 14.0 / 11.1 / −10.7 | 23.7 / 19.5 / −14.7 | 40.3 / 27.0 / +18.8 | 81.0 / 79.9 / +78.3 |
| Geant4 liquid drop (fixed) | 0 (5 upstream) | 14.6 / 12.1 / +11.8 | 11.1 / 4.0 / −6.7 | 5.3 / 3.7 / +2.1 | 8.5 / 8.3 / +8.0 | 14.9 / 15.0 / +14.2 | 23.3 / 24.8 / +22.7 |
| **BB2-fit**, split H out-of-sample | 5 | **27.6** / 19.8 / −6.5 | 8.3 / 4.1 / +4.3 | 14.8 / 10.7 / −7.3 | 27.7 / 24.1 / −23.1 | 30.8 / 22.2 / −5.5 | 29.7 / 20.3 / +13.6 |
| v1 BB-fit, split H oos | 9 | 23.4 / 16.3 / −5.8 | 9.8 / 5.5 / +6.7 | 14.3 / 7.5 / −8.1 | 28.5 / 25.7 / −18.9 | 20.8 / 14.3 / −8.9 | 27.5 / 19.4 / +18.6 |
| LD-refit, split H oos | 5 | **3.7 / 2.0** / +0.0 | 8.9 / 3.2 / −4.1 | 4.1 / 3.0 / +1.7 | 2.9 / 2.1 / +0.9 | 2.6 / 0.8 / −1.1 | 4.3 / 3.4 / +0.7 |

**Split R** (train A ≤ 40, n = 256; test A > 40, n = 2,292), rms / median / mean on the test set:
BB2-0 303.8 / 256.1 / +258.5; v1 BB-0 47.2 / 27.1 / +18.9; Geant4 LD 15.2 / 13.0 / +13.4;
**BB2-fit 115.4** / 70.6 / +87.5 (v1 BB-fit 89.0); LD-refit 54.9 / 29.0 / +39.1.

**BB2-fit coefficients** (scale factors on the BB2-0 terms; 1 = no change). All-data:
α–α nuclear 0.78, {n,p} 2.24, {2n,2p} 0.65, d 0.87, {t,h} 1.12. Trained on A ≤ 40:
1.09, 0.60, 0.61, 0.50, 0.85. The fit cuts the dineutron immersion by a third, but five
global scale factors cannot turn the quadratic-in-N_2n growth into a symmetry energy (section 5).

**Light nuclei.** On the 82 A ≤ 19 nuclides that are not calibration inputs, BB2-0 has
rms 13.6, median 5.3, mean +8.8 MeV. v1 had 7.0 / 4.4 / +1.1, Geant4 LD 11.8 / 5.0 / −7.4 and
LD-refit 9.5 / 4.0 / −4.7. v1's one possible win is gone. Selected cases (ΔB, MeV):
- ⁶He +1.7 (v1 +3.2)
- ¹¹Li +9.1 (v1 −22.5): X–Y wake contacts now bind the 3t ⊕ 2n halo, and overdo it.
- ¹⁶Be +41.9, ²⁴O +30.2, ⁴⁸Ca +44.3, ¹³²Sn +253, ²⁰⁸Pb +436, ²³⁸U +570.

**α-conjugate nuclei (N = Z = 2n_α, no non-α block; zero fitted parameters).** ΔB in MeV:

| nucleus | BB2-0 | v1 |
|---|---:|---:|
| ¹²C | +0.29 | −0.22 |
| ¹⁶O | +0.79 | −0.22 |
| ²⁰Ne | +2.2 | −0.2 |
| ²⁸Si | +0.77 | −5.5 |
| ³²S | +3.3 | −5.7 |
| ⁴⁰Ca | +5.3 | −6.2 |
| ⁴⁸Cr | +9.7 | −1.2 |
| ⁵⁶Ni | +18.0 | +1.8 |
| ⁶⁴Ge | +28.3 | +11.0 |
| ⁷²Kr | +39.7 | +19.5 |
| ¹⁰⁰Sn | +73.8 | +31.7 |

The recomputed curve's minimum is −2.573 MeV at 3.90 fm, deeper than v1's −2.405 at 4.20, and
its attraction reaches 6 fm. That improves A ≤ 40 and overbinds by about 3 MeV per added α beyond
⁴⁰Ca. Coulomb is now complete, so this overbinding is not a hidden Coulomb omission as it was in
v1 (driver 1 of v1).

Diagnostics for BB2-0 (rms / mean, MeV):

| group | n | rms | mean |
|---|---:|---:|---:|
| even-even | 663 | 298 | +243 |
| odd-A | 1275 | 289 | +235 |
| odd-odd | 610 | 275 | +223 |
| N = Z | 42 | 40 | +27 |
| has an h block | 54 | 13 | +9 |
| magic Z or N, A > 40 | 184 | 247 | +197 |
| non-magic, A > 40 | 2108 | 308 | +264 |

The error is so large that shell structure cannot be seen. Per-nuclide numbers:
[block-bond-v2-residuals.csv](block-bond-v2-residuals.csv). Map:
[block-bond-v2-residuals.png](block-bond-v2-residuals.png), same layout as v1. Panels are
BB2-0, BB2-fit out-of-sample, and LD-refit out-of-sample; colour saturates at ±20 MeV, red =
overbinds. All metrics: [block-bond-v2-metrics.json](block-bond-v2-metrics.json).

## 2. Variants (preregistered; same 2,548 measured nuclides)

The second column is **post hoc**, not preregistered. It is the same variant's best *lattice*
state, before the continuous relaxation that lets α pairs collapse (section 5, driver 3).

| variant | rms / median / mean (prereg) | collapsed (α–α < 1 fm) | post hoc: lattice-only rms / mean | A ≥ 200 mean (prereg) |
|---|---|---:|---|---:|
| **BB2-0** | 288.3 / 223.0 / +234.0 | 373 | 270.6 / +216.8 | +486 |
| BB2-greedy (v1 lattice, no optimisation) | 179.2 / 113.9 / +135.5 | 0 | same | +329 |
| BB2-ng15 (as-coded curve) | 608.5 / 466.1 / +489.1 | 56 | 588.5 / +478.1 | +1055 |
| BB2-lin (χ₂ = 0, saturating) | 339.8 / 164.6 / +235.4 | 1571 | 96.9 / +72.1 | +653 |
| BB2-clamp (Σ capped at k = 3) | 214.9 / 75.3 / +137.7 | 1351 | **37.5 / +20.8** | +412 |
| BB2-s06 (σ_c = 0.06) | 498.1 / 378.3 / +401.7 | 1073 | 421.7 / +340.8 | +841 |
| BB2-s24 (σ_c = 0.24) | 437.7 / 232.7 / +317.6 | 1672 | 155.5 / +122.2 | +822 |
| BB2-dress (NG anti-screening; lattice only by prereg) | **73.4** / 51.5 / −0.4 | 0 | same | +38 |

Reading:

- **Every preregistered variant fails.** The best is BB2-dress: rms 73.4 MeV with a small mean
  error, but band means of −9, −15 and +38 MeV. NG's anti-screening terms make Coulomb stronger
  in proportion to immersion, and that partly cancels the immersion overbinding. Its rms is
  still above v1's 44.8.
- **ng15 doubles the error.** 0.464 MeV/pair over every pair inside 12.42 fm is a large bias,
  which confirms that "text" is the right curve for a chart-wide machine.
- **The σ_c variants are worse on both sides.** The calibration rescales χ, so the wake strength
  does not cancel out: s06 extrapolates further in contact number, and s24 lets more neighbours
  inside the saturated region.
- **Post-hoc clamp (37.5 MeV rms) is below v1's 44.8, but it is not a result.** It combines a
  bracket chosen after seeing the calibration constants with an optimiser setting chosen after
  seeing collapse. It only points at the mechanism: when immersion cannot exceed what NG
  calibrated, the machine stops running away. Its split-H, region, drip-line and blind behaviour
  were not evaluated.
- **The optimiser residual is negligible by comparison.** On 30 nuclides (every 30th measured
  A ≥ 40), 4× moves and 4 restarts change B by rms 7.8 MeV, max 24.6, mean −0.2. That is small
  next to 288 MeV.
- **The geometry gain is real, and it goes the wrong way.** Annealing lowers E by a mean of
  81 MeV relative to v1's greedy lattice, and relaxation by another 17 MeV (rms 43).

## 3. Published models, like for like by fitted-parameter count

These are on identical nuclide sets (rms MeV). Most models were fitted to these masses;
out-of-fit rows are shown where tables flag them.

| model (k ≈) | n | model | BB2-0 | BB2-fit oos (k=5) | LD-refit oos (k=5) | v1 BB-0 |
|---|---:|---:|---:|---:|---:|---:|
| WS4 (≈ 13 + corr.) | 2457 | 0.29 | 293.5 | 28.0 | 3.20 | 45.6 |
| DZ28 (28) | 2457 | 0.43 | 293.5 | 28.0 | 3.20 | 45.6 |
| HFB-24 (≈ 30) | 2457 | 0.56 | 293.5 | 28.0 | 3.20 | 45.6 |
| FRDM2012 (≈ 30+) | 2457 | 0.61 | 293.5 | 28.0 | 3.20 | 45.6 |
| FRLDM2012 (≈ 10–20) | 2457 | 0.71 | 293.5 | 28.0 | 3.20 | 45.6 |
| UNEDF0 (≈ 12) | 2484 | 1.43 | 290.3 | 27.7 | 3.26 | 44.8 |
| FRDM2012, its 322 out-of-fit nuclides | 322 | 0.79 | 336.9 | 26.9 | — | — |

The closest like-for-like comparison is the 5-parameter liquid drop against BB2-fit (k = 5):
3.7 vs 27.6 MeV. A model with 10–30 parameters is 40–100× better than BB2-fit. At k = 0, the
Geant4 drop beats BB2-0 by a factor of 20.

## 4. Blind post-2020 masses, drip line, neutron excess, radii

**Post-AME2020 masses** (`cards/data/post2020/`, scoring picks, score.py conventions;
model − measured mass excess, so a negative mean means the model is too bound). Cells: rms / mean, MeV.

| model | blind_clean (273) | was_est (60) | was_meas_clean (215) |
|---|---|---|---|
| **BB2-0** | 216.1 / −176.2 | 265.9 / −220.3 | 198.9 / −162.5 |
| BB2-fit (all-data fit) | 21.2 / +7.5 | 17.2 / −0.8 | 22.2 / +9.9 |
| BB2-dress | 90.8 / −31.5 | 117.8 | 81.3 |
| v1 BB-0 | 25.2 / +6.5 | 21.4 / −6.2 | 26.1 / +9.9 |
| v1 BB-fit | 23.1 / +13.0 | 20.2 / +5.5 | 23.8 / +15.0 |
| Geant4 LD (fixed) | 9.2 / −7.5 | 9.8 / −7.4 | 9.0 / −7.4 |
| LD-refit (all-data) | 3.5 / +0.7 | 3.4 / +1.3 | 3.5 / +0.5 |
| WS4 | 0.37 | 0.48 | 0.33 |
| FRDM2012 | 0.64 | 0.63 | 0.64 |
| DZ28 | 0.55 | 0.69 | 0.51 |
| UNEDF0 | 1.79 | 2.33 | 1.66 |
| AME2020 itself | 0.16 | 0.32 | 0.08 |

**Drip-line existence test** (`cards/samples/post-2020-discoveries.csv`, score.py rules and
skip list):

| source | bound obs. OK (tolerant) / n | unbound predicted unbound / n | not computable |
|---|---|---|---:|
| **BB2-0** | 93 / 129 | **1 / 11** | 0 |
| BB2-fit (all-data) | 80 / 129 | 4 / 11 | 0 |
| LD-refit (all-data) | 120 / 129 | 11 / 11 | 0 |
| v1 BB-0 | 103 / 129 | 3 / 8 | 3 |
| WS4 | 128 / 129 | 7 / 7 | 4 |
| FRDM2012 | 128 / 129 | 7 / 7 | 4 |
| AME2020 (incl. #) | 43 / 43 | 8 / 8 | 89 |

BB2-0 binds every observed-unbound neutron-rich system (²⁷O, ²⁸O, ³⁰F; minimum S 6.6–10.3 MeV).
It also makes 36 observed proton-rich and superheavy nuclei proton-unbound, by 2 to 179 MeV.
Those huge negative separation energies are mainly α–α collapse (section 5, driver 3), which
varies from one nucleus to the next.
- **Example, ¹⁴⁷Yb:** S_2p = −168 MeV, because the relaxation of ¹⁴⁵Er gains 236 MeV by stacking
  α pairs.
- **Without the relaxation:** the lattice-only energies of ¹⁴⁵Er, ¹⁴⁶Tm and ¹⁴⁷Yb are smooth
  (−1322, −1316, −1321 MeV).
- **Partition switches (α ↔ t/h) add smaller jumps.** **Neutron drip line:** for Z = 8, 10, 20, 28, 40 and 50, BB2-0 has
S_2n > 0 out to the last N in the table (N = 34, 40, 72, 82, 102, 126). WS4's last bound N is
16, 24, 44, 58, 82 and 108.

**Neutron excess.** Mean ΔB by N − Z, MeV:

| model | < 0 | 0–9 | 10–19 | 20–29 | 30–39 | ≥ 40 | slope vs I²A (A ≥ 20) |
|---|---:|---:|---:|---:|---:|---:|---:|
| BB2-0 | +11 | +46 | +175 | +256 | +338 | +505 | **+38.9** |
| BB2-fit oos | −7 | −15 | −6 | −14 | −10 | +19 | +2.9 |
| v1 BB-0 | −5 | −5 | +2 | +10 | +24 | +74 | +5.7 |
| Geant4 LD | +0.4 | +4 | +10 | +14 | +15 | +23 | +1.4 |
| LD-refit oos | +0.4 | +0.6 | +0.1 | −0.3 | −1.9 | +1.5 | −0.0 |

The slope is the size of the missing symmetry term. BB2-0's is about 7× larger than v1's,
with the opposite physics from a symmetry energy: neutron excess gains binding.

**Charge radii** (907 measured, A ≥ 2; rms / median |Δr| / mean, fm):

| model | all | 2–19 | 20–59 | 60–119 | 120–199 | 200+ |
|---|---|---|---|---|---|---|
| **BB2-0** | 1.26 / 1.29 / +1.17 | 0.28 / 0.24 / +0.24 | 0.66 / 0.60 / +0.62 | 1.12 / 1.09 / +1.09 | 1.33 / 1.39 / +1.25 | 1.68 / 1.72 / +1.67 |
| v1 | 0.87 / 0.91 / +0.86 | 0.41 / 0.43 / +0.37 | 0.67 / 0.69 / +0.67 | 0.83 / 0.81 / +0.82 | 0.94 / 0.95 / +0.94 | 0.90 / 0.93 / +0.90 |
| r₀A^{1/3}, split H (k = 1) | 0.12 / 0.05 / −0.02 | 0.45 / 0.35 / −0.40 | 0.19 / 0.17 / −0.17 | 0.07 / 0.03 / −0.04 | 0.05 / 0.04 / +0.02 | 0.09 / 0.07 / +0.08 |

- BB2-0 radii have a median error of **+27%** (v1 +18%). The light band is better than v1 and
  better than r₀A^{1/3} on rms, but this is the same caveat as v1: it beats the formula's
  worst light cases, not its typical ones.
- Heavy radii are worse because the optimiser interleaves dineutrons among the α blocks, which
  dilutes the charge (²⁰⁸Pb 7.28 vs 5.50 fm).
- Model radii on the same nuclides are 0.02–0.05 fm rms.
- Post-2020 radii (43): BB2-0 rms 0.97, mean +0.88 fm; v1 0.75.

**Earned uncertainty (BB2-0, q68 of |ΔB| per band, cross-fold):**

| A band | 2–19 | 20–59 | 60–119 | 120–199 | 200+ |
|---|---:|---:|---:|---:|---:|
| q68 (MeV) | 8.3 | 34.3 | 125.6 | 327.2 | 537.2 |
| fold-swap coverage | 0.67–0.69 | 0.62–0.72 | 0.60–0.76 | 0.68 | 0.63–0.76 |

The bands are honest and useless. Agreement with AME `#` values is 401 MeV rms; agreement with
WS4 beyond AME is 850 MeV rms (v1: 64 and 143). **Block-bond v2 supplies no usable mass
information anywhere above A ≈ 20.**

## 5. Why it fails, precisely

1. **The calibrated immersion function is extrapolated about 2× beyond its data, and it is convex.**
   - **The fit.** From NG's seam energies (prereg 3.4): n: 1.03 MeV at k = 1 and 4.82 MeV at
     k = 3; d: 1.00, 2.76, 10.18 at k = 1, 2, 3. The fit gives χ₂ = −109 (n) and −479 (d). The
     2n, t and h blocks inherit n's shape.
   - **Where bulk blocks sit.** In heavy nuclei the mean immersion of a dineutron is Σ = 1.10
     (Λ̃ = 0.52). The calibration stops at Σ = 0.36 (Λ̃ = 0.265).
   - **Consequence.** S_2n(0.52) = 45 MeV, against 13.0 at the ¹⁴C calibration point.
   - **Budget for ²⁰⁸Pb (41α ⊕ 22·2n), MeV:**

     | term | MeV |
     |---|---:|
     | block internal | −1156.5 |
     | α–α, including +566.6 Coulomb | +67.5 |
     | immersion (22 × 44.9) | −988.3 |
     | steric | +4.4 |
     | **total** | **−2072.9**, vs −1636.4 measured |

   - **Same driver in ¹³²Sn and ⁴⁸Ca.** Immersion per 2n is 39.9 MeV in ¹³²Sn and 36.0 MeV in ⁴⁸Ca.
     Because each added dineutron adds ~40 MeV, there is no symmetry energy and no neutron drip
     line.
2. **The energy optimisation exploits the runaway term.**
   - Annealing moves 2n blocks into α-rich interiors, where Σ is largest: +81 MeV mean
     overbinding over v1's greedy lattice.
   - BB2-greedy (v1 lattice, same energy) has rms 179 MeV against BB2-0's 288.
   - Minimising a wrong energy function more thoroughly makes the prediction worse.
3. **α–α collapse through V_text's soft core** (a pathology of the preregistered rules, not
   patched).
   - The recomputed V_BO is at most 10.1 MeV inside 1 fm (alpha-gas A-AG-8). Wakes are additive,
     so two coincident α double the immersion of every neighbouring block.
   - The continuous relaxation finds this in 373 of 2,548 BB2-0 nuclides, and in 1,000–1,700
     for lin, clamp, s06 and s24. Lattice states, where sites are exclusive, never collapse.
   - In BB2-0 it adds about 17 MeV mean (lattice-only rms 270.6 vs 288.3). It varies from one
     nucleus to the next, up to about 240 MeV: ¹⁴⁵Er, for example. That roughness is what
     produces most of the proton-side drip-line misses.
   - In the saturating variants it is the dominant error: lin goes from 96.9 to 339.8, and clamp
     from 37.5 to 214.9.
   - NG's Saito seam projector (2n_r + L ≥ 4, L960) is supposed to forbid this. It is not in
     V_BO(R).
4. **Partition jumps** (A8 kept fixed for comparability). Moving one nucleon can replace an α
   block by a t or h block with a borrowed-shape immersion function. For example, ¹⁴⁶Tm vs
   ¹⁴⁷Yb changes the immersion by 35 MeV and adds 16 MeV of t–α Coulomb. These jumps add
   stripes to the map on top of the collapse roughness.
5. **What v2 did fix.** The α–α sector: full curve and complete Coulomb give α-conjugates to
   A = 40 within 5 MeV, at zero parameters. Charged-block Coulomb is consistent. The ¹¹Li
   underbinding (−22.5 in v1) is gone because X–Y contacts act through the wakes. None of this
   matters against driver 1.

## 6. Gap-fill assumptions (A-BB2-n; full table in the prereg, section 9)

These are the ones that decide the result, most important first.

| Id | going with | if wrong |
|---|---|---|
| **A-BB2-5** | S_X = χ₁Λ̃ − ½χ₂Λ̃², with χ fitted to NG's seam energies; 2n, t and h take n's shape | **Decides everything.** A saturating or capped S (post-hoc lattice clamp: 37.5 MeV rms) versus a convex one (288). Needs the solver's χ (A12, Q11) |
| **A-BB2-4** | additive wakes, σ_c = 0.12 per α contact (from Σ̄(¹²C) = 0.240), weights B_J/4, α not immersed | σ_c 0.06 and 0.24 both worsen. The additive form is what rewards collapse |
| **A-BB2-7 / A-BB2-1** | steric exclusion only for pairs with a non-α block; α–α relies on V_text's soft core | 373 collapsed BB2-0 nuclides. A Saito-type α–α exclusion would remove driver 3 |
| A-BB2-6 | ladder read as its static limit (core–block energy and immersion lumped into S(Σ)) | If the ladder's V_core,I saturates per anchor shell, it is the missing cap. Module 05 would settle this |
| A-BB2-9 | partition fixed (A8) | Odd-Z/odd-N jumps (stripes in the map) |
| A-BB2-10 | no 3α/4α or spectator dressing in BB2-0 | BB2-dress (NG L944–962) cuts rms from 288 to 73 |

## 7. What Binyamin's answers would change

- **#106 (Q11 χ₁/χ₂; Q21 V_BO dressing, 3B/4B)** has the largest impact.
  - **χ from his solver.** If his four-fermion solver gives χ₂ ≥ 0, or χ₁/χ₂ that saturate
    at Σ ≈ 1, driver 1 goes and the machine becomes testable again. The post-hoc clamp suggests
    the residual error would then be tens of MeV, not hundreds.
  - **Dressing and many-body terms.** If his spectator-dressed V_αα and 3B/4B terms are what
    make the seam energies look cooperative, our calibration double-counts them. In that case the
    seam energies should be divided into pair, immersion and many-body parts, not fitted by one
    convex S(Σ).
  - **Saito exclusion.** If the α–α Saito exclusion is meant to be a hard constraint, driver 3
    disappears.
- **#105 (Q7–Q9 partition, anchors, Module 05; Q12 Σ̄_core).**
  - **The ladder.** If the intended chart-wide method is the ⊕/⊖ ladder with explicit anchor
    energies, both v1 and v2 are the wrong machine. A ladder needs E_A₀ per anchor from a
    non-mass source. Module 05 would provide it.
  - **Σ̄_core.** A rule for Σ̄_core would replace our σ_c guess.
  - **Partition.** A partition-minimisation rule would remove the jumps.

## 8. Outputs

| file | content | label / per-value flags |
|---|---|---|
| `cards/data/derived/block-bond-v2-binding.json` | BB2-0 B/A (keV), 10,646 nuclides | `derived`; `in_fit: false`, `unc_calibrated: false`; measured cards' unc from the **other** H fold's q68 (a card's own mass never sets its own unc); others from all-measured q68. The build reads `audit.split` as not a calibration split, so no card is flagged `unc_calibrated_on_card` (checked with `build.unc_calibration_set`) |
| `cards/data/derived/block-bond-v2-fit-binding.json` | BB2-fit (k = 5) | `derived` per value under A-BB2-11. Measured cards carry their **split-H out-of-sample** value (`in_fit: false`, `fit_fold`), and other cards the all-data fit. `audit.fitted_parameters = 5`. Coordinator: if mass-fitted machines should be 🍍 regardless, relabel the file `fitted` |
| `cards/data/derived/block-bond-v2-radius.json` | r_E (fm) | `derived`, cross-fold unc |
| `cards/data/derived/block-bond-v2-geometry.json` | partition label; block coordinates (CM frame) for AME nuclides | `derived` |
| [metrics](block-bond-v2-metrics.json), [residuals CSV](block-bond-v2-residuals.csv), [map](block-bond-v2-residuals.png) | all numbers above | — |
| `block-bond-v2-work/` | optimiser cache, `*.jsonl.gz` per host and variant (24 MB), keys, queue scripts and run logs | — |

Reproduce: `python3 block_bond_v2_run.py keys --out work/keys.json`, then `run --variant V --set
all|variants_set --cache DIR` per variant (NumPy and SciPy; tosh i7-7700K Python 3.12 / NumPy
2.5.5, cake Python 3.13 / NumPy 2.5.3, about 1 h total), then `python3 -B block_bond_v2_score.py`.

## 9. Process notes and deviations

- **Prereg commit `7d4878f`.** The model file was hashed into the prereg (`4ce152f1…`). One code
  change came after the prereg: an incremental O(N) energy update for annealing moves
  (`IncState`). Checked against full recomputation, it agrees to 1e-13 MeV, uses the same move
  and RNG sequence, and changes no rule. About 120 heavy nuclides were computed before the
  change. Current hash: `1e3784a0…`. The run and score scripts were written after the prereg,
  as it states.
- **Disclosed partial look.** Model totals for ⁴⁸Ca, ⁵⁶Fe, ¹²⁰Sn and ²⁰⁸Pb were seen during
  development, before the prereg (prereg section 0). The primary rule was chosen before that.
- **Duplicate runs.** A slow background launcher started a second BB2-0 run on cake, and tosh's
  shard was later shared with cake (cake light-first, tosh heavy-first). The cache merge keeps
  one record per nuclide. The duplicates come from identical seeds on different NumPy builds.
- **Post hoc, labelled as such.** Lattice-only energies for the variants (section 2) and the
  α–α collapse counts (section 5).
- **Not done.** No rule was changed after comparison. In particular, an α–α steric term and a
  capped S(Σ) were *not* adopted, because both would be tuning toward the data. They are the
  obvious v3 candidates, and they should wait for Binyamin's #106 answer.
