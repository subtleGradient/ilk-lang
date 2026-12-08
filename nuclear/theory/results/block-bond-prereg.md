# Block-bond (machine #1b): preregistration

Written and committed **before** any block-bond number was compared with a measured mass or
radius. Pin `d2bda8d` (theory README conventions; NG = `Nuclear Geometry.tex`). Spec row:
[machines.md row 1b](../machines.md). Gap-fills A1–A30: [assumptions](../assumptions.md).
New gap-fills for this machine are numbered A-BB-n below and repeated in the results file.

**What was already known when this was written (disclosure).** Machine #1 (α-conjugates
only) results: about −2% at ²⁸Si–⁴⁰Ca, +4% at ¹⁰⁰Sn, radii 15–21% too large. The light
replay table ([binding replay](../../atlas/binding/replay/results.md)) and the published-model
rms table (`cards/data/models/rms.csv`) were read. No block-bond output existed.

## 1. Partition rule (A8, unchanged)

n_α = min(⌊Z/2⌋, ⌊N/2⌋); leftover (z′, n′): (1,1) → d; (1, n′ ≥ 2) → t + (n′ − 2) neutrons;
(z′ ≥ 2, 1) → h + (z′ − 2) protons; remaining like nucleons pair into 2n / 2p, one odd one
stays n / p. ¹¹Li hard-coded to 3t ⊕ 2n (NG L1374–1380). (0,1)→n etc. for A ≤ 3:
²H = d, ³H = t, ³He = h.

## 2. Geometry rule (A29 extended; A-BB-1)

All blocks sit on one FCC lattice with nearest-neighbour distance d₀ = 4.20 fm (V_BO minimum,
NG L1204). The α blocks are placed first with machine #1's rule (seed at origin; innermost
shell around the seed, then most contacts, then nearest the running centroid, then
lexicographic). Non-α blocks follow in the fixed order d, t, h, 2n, 2p, n, p; each takes
the free site with (i) most α contacts, (ii) then most total contacts, (iii) then nearest
the centroid of all placed blocks, (iv) then lexicographic. If there are no α, the first
block seeds the origin. "Contact" = lattice nearest neighbours.

## 3. Energy rule

E(Z,N) = Σ_I E_I(0) + Σ_{pairs} W_IJ, B = −E (MeV, total; nuclear mass from atomic masses
as in machine #1, electron binding not removed).

**Block internal energies (A11):** α −28.243, d −2.2246, t −8.117, h −7.346, 2n +0.066,
n = p = 0 MeV. **2p: +0.066 + 0.78 = +0.846 MeV** (A-BB-2: 2n value plus the ⟨V_Coul^pp⟩ = 0.78 MeV
NG states for the α proton ridge, L950).

**Pair energies W_IJ:**
- α–α, every pair: V_BO(R) exactly as machine #1 (A27, A28; includes Coulomb).
- α–X in contact (X ≠ α): −ε_X. **ε_X comes only from NG's own computed nuclei** (A-BB-3):
  ε_X = −[E_NG(nucleus) − E_NG(core) − E_X(0)] / N_br, using the most saturated case NG gives:

  | X | source nucleus (NG Table L1232–1260) | core energy used | N_br (NG L1276–1303) | ε_X (MeV) |
  |---|---|---|---:|---:|
  | n | ¹³C −97.111 | ¹²C −92.288 | 3 | 1.6077 |
  | 2n | ¹⁴C −105.218 | ¹²C −92.288 | 3 | 4.3320 |
  | d | ¹⁴N −104.693 | ¹²C −92.288 | 3 | 3.3935 |
  | t | ⁷Li −38.451 | α −28.243 | 1 | 2.0910 |
  | h | ⁷Be −36.693 | α −28.243 | 1 | 1.1040 |
  | p | mirror of n: ε_p = ε_n, Coulomb added explicitly | | | 1.6077 |
  | 2p | mirror of 2n: ε_2p = ε_2n, Coulomb added explicitly | | | 4.3320 |

  Values for n, 2n, d, t, h already contain the α–X Coulomb at contact (they are differences
  of total energies). p and 2p get + Q_αQ_X αħc/d₀ explicitly.
- X–Y in contact, both non-α: no theory value. **Nuclear part 0** (A-BB-4); Coulomb
  Q_X Q_Y αħc/d₀.
- Every non-contact pair other than α–α: bare point Coulomb Q_I Q_J αħc/R (charges α 2, d 1,
  t 1, h 2, 2p 2, p 1, 2n 0, n 0).
- No zero-point energy, no immersion response (χ₁ = χ₂ = 0, A12), no spectator dressing (A27).

**Sensitivity variant (preregistered, reported, not primary):** BB-0r = BB-0 with ε_n, ε_2n,
ε_d taken from the *replay* M04 ordinary-GCM energies instead of the monograph numbers
(¹²C −89.506, ¹⁴C −104.477, ¹⁴N −104.824; ¹³C has no replay value, so ε_n is unchanged),
because the monograph's ¹³C/¹⁴C/¹⁴N energies are within 0.06% of experiment and were not
reproduced by running his scripts (A26). ε_2n = 5.0123, ε_d = 4.3645.

## 4. Variants and parameters

| Variant | Fitted parameters | Label |
|---|---|---|
| **BB-0** (primary) | none. All numbers above from NG text (and our A-BB fills). | `derived` |
| BB-0r | none (replay-derived ε for 2n, d) | `derived` (sensitivity only, not published to cards) |
| **BB-fit** | k = 9 linear contact energies, refit per split: ε_αα(contact, replaces V_BO(d₀); V_BO kept for non-contact α–α), ε_n, ε_p, ε_2n, ε_2p, ε_d, ε_t, ε_h, ε_XY (one value for all non-α contacts). Block internal energies, Coulomb and geometry stay fixed at BB-0 values. Ordinary least squares on total B (MeV), unweighted. | `fitted` (whole file, conservative) |

## 5. Data and splits

Truth = AME2020 masses with `mass_kind = evaluated_non_extrapolated` from
`nuclear/atlas/ground-states.csv`, domain A ≥ 2 and 0 < Z < A (2,548 nuclides).
B = Z·M(¹H) + N·M(n) − M with 931494.10242 keV/u. The 1,008 `#` (estimated) masses are
**not truth**: they are AME systematics; we report agreement/disagreement with them only.

- **Split H (hash):** fold = first byte of sha256("nuc-Z-N") mod 2. BB-fit and the refit
  liquid drop are fit on one fold and scored on the other, both ways (2-fold), so every
  measured nuclide has one out-of-sample residual.
- **Split R (region):** fit on measured A ≤ 40, score on measured A > 40 (extrapolation).
- BB-0 / BB-0r have no fit; they are scored on all measured nuclides and also reported on the
  same held-out sets for side-by-side tables.

## 6. Metrics

ΔB = B_model − B_AME in MeV (total, not per nucleon). Per region: **rms and median |ΔB|**,
mean signed ΔB, count. Regions: A 2–19, 20–59, 60–119, 120–199, 200+ (the control's bands),
plus all. Secondary: same in keV/nucleon.

**Uncertainties for published values:** per A band, unc = 68th percentile of |out-of-sample
ΔB| (BB-0: all measured residuals; BB-fit: split-H out-of-sample residuals). Coverage of the
68% band is reported per band (split-H fold swap for BB-fit).

## 7. Comparators (same nuclide sets)

1. Geant4 analytic liquid drop control, fixed coefficients from
   `nuclear/atlas/binding/control/binding-v1.json` (no refit; k = 5 fitted elsewhere).
2. **LD-refit:** the same 5-term formula (volume, surface, asymmetry, Coulomb, pairing),
   least-squares refit on exactly the BB-fit training sets (k = 5). This is the
   similar-k comparator for BB-fit.
3. Published models in `nuclear/cards/data/models/` where present for the nuclide (WS4,
   WS4+RBF, FRDM2012, FRLDM2012, HFB-24, DZ28, BSkG3, UNEDF0/1/2 and the other MassExplorer
   EDFs). Most were fit to AME masses including our held-out nuclides (in-sample for them; noted,
   not corrected). Their parameter counts are large (DZ28 28, WS4 ~ 13 + corrections, FRDM ~ 30+, HFB-24 ~ 30).

## 8. Charge radius (if feasible; same geometry, zero fitted parameters)

r_E² = (1/Z) Σ_I Q_I (|R_I − R_cm|² + r_I²) + (n_free/Z)·⟨r_n²⟩, R_cm = mass-weighted (block
nucleon number) centre, r_α 1.690, r_d 2.208, r_t 1.821, r_h 2.006, r_p 0.8195 fm (NG L861–892,
A16), r_2p := r_d (A-BB-5), ⟨r_n²⟩ = −0.11699 fm², n_free = neutrons outside α/d/t/h blocks.
Truth: `radius_val` of `nuclear/atlas/charge-radii/charge_radii.csv`. Metrics: rms and median
|Δr| (fm) per band. Comparators: r = r₀A^{1/3} with r₀ refit on split-H training folds (k = 1),
and model radii in `cards/data/models/` (ws-rch, HFB-24, BSkG3, MassExplorer).

## 9. Predictions beyond measurement

Same machine on (i) the 1,008 AME2020 `#` nuclides and (ii) every (Z,N), Z ≥ 1, where WS4 or
FRDM2012 has a value and AME has none. Reported: rms/median of (BB − AME#) and (BB − model),
and the fraction inside the earned 68% band. This is agreement, not accuracy.

## 10. Outputs

`nuclear/theory/machines/block_bond.py` (stdlib only);
`nuclear/cards/data/derived/block-bond-binding.json` (BB-0, `derived`),
`block-bond-radius.json` (`derived`), `block-bond-geometry.json` (partition label + coords),
`block-bond-fit-binding.json` (BB-fit, `fitted`); residual CSV + PNG and the write-up in
`nuclear/theory/results/block-bond*.{md,csv,png}`. Any change to the rules above after
the first comparison is reported as a post-hoc variant next to the preregistered result,
never in its place.
