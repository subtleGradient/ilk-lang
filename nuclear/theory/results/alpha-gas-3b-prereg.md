# alpha-gas-3b: preregistration

Task: [task-nuclear-cards-alpha-gas-3b](../../../.tasks/task-nuclear-cards-alpha-gas-3b.md).
Parent machine: [alpha-gas](alpha-gas.md) (prereg [alpha-gas-prereg.md](alpha-gas-prereg.md), 990ec1a).
Rule being applied: [FINAL.md, Retirements: Alpha-gas](../../../log/2026/12/2026-12-07-astrapair-gan-working-calculators/FINAL.md).
Gates: [calculator planning gates](../../decision-records/calculator-planning-gates.md), gate 2. Gate 1 result:
[alpha-projector.md](alpha-projector.md).

**This is a regression test, not a blind one.** The pairwise n = 4–7 results, the ²⁰Ne/²⁴Mg
candidates (+4.43/+4.82 MeV above the nα threshold) and Binyamin's diagnosis on #106 (pairwise
bosons fall below threshold for N_α ≥ 5) were all seen before this file was written. What this
file freezes is the forms, the one fitted number, the solver settings, the selection rules and
the pass rule, before any n ≥ 4 spectrum with a new term is computed.

## 1. What was done before this commit

- `alpha_gas_3b.py checks` ([checks.json](alpha-gas-3b-work/checks.json)): σ_α(d), EOS and
  connected-term checks (§4). No spectrum.
- `alpha_gas_3b.py fit` ([fit.json](alpha-gas-3b-work/fit.json)): W3 for each a3 at n = 3 only
  (calibration on the ¹²C ground energy).
- One n = 3, K ≤ 0 smoke run of variants c and e to exercise the code (outputs discarded).
- No n ≥ 4 run of any variant other than the pairwise control already published.

## 2. Model and variants (one change at a time)

Base: n point α bosons, pairwise V_BO "text" curve (`d2bda8d` M04 kernel, A-AG-2), PHEM
hyperspherical solver [`alpha_gas.py`](../machines/alpha_gas.py) imported **unchanged**
(sha256 `ecba3459ba97…`). Extensions in [`alpha_gas_3b.py`](../machines/alpha_gas_3b.py).

| Tag | Change vs (a) | Source | Free numbers |
|---|---|---|---|
| a | none (pairwise control; must reproduce [alpha-gas §4](alpha-gas.md)) | — | 0 |
| b | Pauli hyperradial floor K → K + 4·max(0, n − 4) in every channel's centrifugal term | Binyamin, [#106 reply](https://github.com/lilalittle/asymmetric-tensor/issues/106#issuecomment-7475121913) Q21 B.1 | 0 |
| c | spectator dressing S + **connected** internal shift I (forms below), quoted χ₁, χ₂ | same reply, Q21 B.2 + Q11; pair-part subtraction is **ours** | 0 |
| c_lit | as c but internal shift taken literally, pair part kept (double counts V_BO; reported, not preferred) | same reply, literal | 0 |
| c_x | as c but dE(Σ) from M05's exact `alpha_immersion_eos` instead of the quoted χ quadratic | M05 L297–352 (`01ada1f`) | 0 |
| d | b + c | — | 0 |
| e | **ours**: W3 Σ_{i<j<k} exp(−(r_ij² + r_jk² + r_ki²)/a3²) on (a) | ours | W3 fitted; a3 fixed |

Forms for c (from the #106 reply; our readings marked):

- σ(d) = Σ_m (w_pp + w_nn + 2w_pn)_m (1 + 1.5 b²a_m)^{−3/2} exp(−a_m d²/(1 + 1.5 b²a_m)), with
  the M05 bank weights and b = 1.43 fm. It reproduces the quoted 0.3874, 0.2330, 0.0965, 0.0536,
  0.0094 at d = 0, 1.5, 2.5, 3.0, 4.2 fm to all quoted digits.
- S = Σ_{i<j} [s_ij/(1 + s_ij)·|V_nuc,att(r_ij)| + s_ij·V_C(r_ij)], where
  s_ij = Σ_{k≠i,j} σ(|½(R_i + R_j) − R_k|) and V_C(r) = 4αħc·erf(r/(2B_αα))/r (NG L960).
  *Ours:* V_nuc = V_BO − V_C and |V_nuc,att| = max(0, −V_nuc).
- I = Σ_I [dE(Σ_I) − Σ_{J≠I} dE(σ(R_IJ))], where Σ_I = Σ_{J≠I} σ(R_IJ) and
  dE(Σ) = χ₁Λ + ½χ₂Λ² + Σ⟨V_C^pp⟩, Λ = Σ/(1 + 0.21271 + Σ), χ₁ = −9.439, χ₂ = −40.531,
  ⟨V_C^pp⟩ = 0.728 MeV. *Ours:* subtracting the pair part, because V_BO is already the full
  2α energy at each R.

**Hypercentral approximation (ours, all many-body terms).** W(ρ) is the uniform average of the
term over the centre-of-mass-free hypersphere of radius ρ. It is computed by Monte Carlo
(M = 20000 configurations, seed 7) on 432 ρ points in 0.05–60 fm. W(ρ) is added to the diagonal
of every PHEM channel. For n = 3 the Gaussian 3α force is exactly hypercentral (Σ r_ij² = 3ρ²),
and the code uses the exact form there.

**Variant e calibration.** W3 is fixed so that the lowest 3α 0⁺ (K ≤ 20, h = 0.15 fm, 40 fm box)
equals the ¹²C ground energy, **−7.2747 MeV** relative to the 3α threshold (AME2020 S_3α). The
range a3 is fixed here.

| a3 (fm) | role | W3 (MeV) | 3α box eigenvalues at the fit (MeV) |
|---:|---|---:|---|
| **3.0** | **primary** | **−103.368** | −7.2747, +0.176, +0.502 |
| 2.0 | secondary | −161.374 | −7.2747, +0.367, +0.502 |
| 4.5 | secondary | −61.783 | −7.2747, −1.127, +0.502 |

No other number is fitted. The force comes out **attractive**: the pairwise model has no bound
3α state, so only attraction can reproduce the ¹²C ground energy. Our prior expectation, stated
before running: it will push the n ≥ 5 lowest states further below threshold, so e should fail.
c and b should push them up.

## 3. Solver settings (as in the alpha-gas prereg)

- K ≤ 12 and K ≤ 20 (`--kmax 6,10`); K ≤ 20 is primary.
- Sine DVR, h = 0.15 fm; box stabilization at 40/50/60 fm.
- CAP: Riss–Meyer stationary point over 18 η.
- Grid check: h = 0.10 fm at K ≤ 12 for c, d and e(3.0), n = 3 and 7.
- MC check: variant c at n = 5 and 7 repeated with seed 8.
- Batch: [`alpha-gas-3b-work/runall.sh`](alpha-gas-3b-work/runall.sh) on tosh (or cake), run
  from a private snapshot so concurrent lane syncs cannot delete outputs.

## 4. Connected-term checks (done; [checks.json](alpha-gas-3b-work/checks.json), cake, 18 s)

- **Invariance.** Under permutation, rotation and translation, S, I, I_lit and the 3α term change
  by ≤ 9e-10 relative (n = 3, 4, 5, 7; 50 configurations × 5 transforms).
- **One α receding** (n = 3: α₁, α₂ 4 fm apart, α₃ on the bisector at D):

  | D (fm) | S (MeV) | I (MeV) | I_lit (MeV) | 3α term at W3 = 1 |
  |---:|---:|---:|---:|---:|
  | 3.46 | 0.458 | −0.0067 | −0.562 | 0.0048 |
  | 6 | 0.033 | −0.0001 | −0.192 | 2e-5 |
  | 10 | 0.0008 | 0 | −0.185 | 0 |
  | 20 | 0 | 0 | **−0.185** | 0 |

  S, I and the 3α term vanish. I_lit tends to −0.185 MeV, which equals 2·dE(σ(4 fm)): the
  pair-immersion piece that V_BO already contains. This is the double count, so I_lit is not
  a connected term.
- **n = 4 → n = 3.** As the fourth α recedes to 40 fm, S, I and the 3α term equal the three-α
  values to all digits.
- **Monte Carlo noise** (20k seed 2 vs seed 3, and vs 80k), max |ΔW| over ρ = 1–10 fm:
  - c: 0.0006 (n = 3), 0.008 (n = 5), 0.067 (n = 7) MeV, where W is 155 MeV at ρ = 1 fm for n = 7.
  - 3α term (per unit W3): ≤ 0.012 MeV.
  - At ρ = 8–10 fm, the gas-state hyperradius, c differs by ≤ 0.010 MeV for n = 5 and
    ≤ 0.045 MeV for n = 7. The 3α term (per unit W3) differs by ≤ 0.006 MeV. The seed-8
    reruns (§3) measure the effect on the eigenvalues.
- **EOS.** The quoted χ₁, χ₂ quadratic does **not** reproduce Binyamin's own verification
  points. Those are exactly M05's `alpha_immersion_eos` values (−29.5924 at Σ = 0.15). The
  quadratic gives −29.419, −30.694, −32.362, −34.263 against quoted −29.592, −30.758, −32.228,
  −34.071 at Σ = 0.15, 0.30, 0.50, 0.75. It is a least-squares fit (M05 L462–466) and is worst at
  small Σ, which is the dilute regime: slope at Σ = 0.02 of −0.144 vs −0.197 MeV. Hence c_x.

## 5. Selection (unchanged; no reselection)

The selection is [`alpha_gas_collect.pick`](../machines/alpha_gas_collect.py), unchanged.
Candidates are CAP states with E_R below the K = 0 barrier top and inner c-norm fraction > 0.5.

- **D1 / "lowest"** (the card value, primary): lowest E_R.
- **"prereg"**: largest inner rms.

For variant e at n = 3, D1 selects the calibrated ground state by construction. The second 0⁺
is reported as a non-calibration Hoyle check (measured +0.379 MeV; already known).

## 6. Pass rule (FINAL.md, made mechanical in [`alpha_gas_3b_collect.py`](../machines/alpha_gas_3b_collect.py))

For each of ²⁰Ne (n = 5, candidate **+4.43 MeV**) and ²⁴Mg (n = 6, candidate **+4.82 MeV**),
using rule D1 at K ≤ 20, a variant passes for that nucleus iff all three hold:

1. E_thr > 0.
2. It is converged: |E(K ≤ 20) − E(K ≤ 12)| ≤ 0.10 MeV.
3. |E − candidate| < |E_pairwise − candidate|, with E_pairwise the published D1 value
   (−0.020 for ²⁰Ne, −0.397 for ²⁴Mg).

**The verdict for the three-α-force test is variant e at a3 = 3.0, D1: PASS only if both nuclei
pass.** The same test is reported for every other variant and for the "prereg" rule (against
the pairwise prereg-rule values +2.549/+2.594). Those rows are information, not rescues. A
variant that passes is development data for that variant, not validation: both assignments are
tentative and were inspected. ¹⁶O and ²⁸Si are reported unscored.

## 7. Deviations

Any change after this commit is logged in the results file with its reason, and both the
before and after values are kept. No change to the forms, W3, a3 or the pass rule is allowed.

## 8. Hashes at this commit

- `alpha_gas.py` sha256 `ecba3459ba9720f3c5ee8e9b060b2d31935782433d4261ed96c57b7356374c61`
  (unchanged)
- `alpha_gas_3b.py` sha256 `583aee974c54a174952fade1e812566610438196edf493cdf716f415b07b98cb`
- `alpha_gas_3b_collect.py` sha256 `27dd4023986ae6232d4a72e0cda0d19fad846b42cf93a6d7e2575c995478ea9c`
