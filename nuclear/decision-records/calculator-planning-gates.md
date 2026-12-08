# Gates before another calculator run

Working note for the [calculator review](../questions/working-calculators.md), not
a prediction or the outcome of that review. The sampler is paused.

**Start smaller than an isotope survey.** Test what happens to a pair of α
clusters when a third is brought near. Use fixed geometries, no measured
energy as input, and report the change in energy relative to the isolated
pairs. This isolates the effect that the pair-only calculation omits. It does
not by itself predict a spectrum.

1. **Projection test.** At upstream `d2bda8d`, [Nuclear Geometry](../../repos/asymmetric-tensor/Nuclear%20Geometry/Nuclear%20Geometry.tex)
   lines 958–961 specify exclusion of oscillator states with `2n_r + L < 4`,
   but the displayed projector removes only 0s and 0p. Even after restricting
   to identical spin-zero clusters (even L), 1s and 0d have oscillator
   number 2 and distinguish the two readings. Feed those normalized states
   separately through both projectors before spending time on a spectrum.
   Record which operator the microscopic reference actually uses; if
   unresolved, preserve both readings rather than tuning between them.
2. **Three-cluster energy test.** Lines 1108–1112 describe an expansion in
   nucleon contractions; they do not supply a numerical potential for three
   composite α's just by naming a three-body term. With identical one-, two-
   and three-cluster conventions, subtract the pair and single contributions
   (inclusion–exclusion). Require permutation invariance and a vanishing
   connected term as one cluster is taken far away. Demonstrate numerical
   convergence before interpreting its sign or fitting a surrogate. Do not
   add that term to an already dressed pair energy without a double-counting check.
3. **Prediction and ILK gate.** If the interaction is identified and the
   limits pass, freeze a reference implementation and a non-calibration
   observable. The oxygen/neon/magnesium results were already inspected:
   use them as regression tests, not fresh independent validation. Give the
   reference a portable ILK kernel only after its inputs and error tolerance
   are explicit. Record setup cost separately from marginal cost per case;
   matching the Python answer establishes fidelity, not physical accuracy.

Until these gates are met, neither a third chart-wide fit nor a faster
implementation of a failed fit answers the scientific question.

## Scope of revisions

The continuum is the working premise. The trefoil geometry, constitutive laws,
cluster reduction, projector and numerical implementation are revisable
hypotheses, not axioms. Preserve the published version as a control. Give each
extension its own name, equation, motivation and input ledger; attribute it to
this project, not to Binyamin, unless the source actually states it.

For the three-cluster example, compare (a) the original pair-only interaction,
(b) each reading of the projector with the same interaction, and (c) a
spectator-dependent interaction with the projector held fixed. This separates
exclusion from a genuine change in interaction energy. If deriving (c) proves
impractical, a smooth, bounded response to local continuum strain is a legitimate
new hypothesis, not a result of the published theory. Specify its low-density
limit, high-density limit and any free scale before scoring it. Test combinations
only after the individual changes; keep a conventional cluster control to ask
whether the continuum construction actually adds information.

A result that suggested a change is development data for that change, even if
it was held out for the preceding version. A repair may improve the old case
and still fail as physics. Freeze the repaired version and test a different
observable or roster, recording failures as well as gains. No author approval
is required to test a labelled extension.

## Decision after the Astra review

Adopt the [synthesis](../../log/2026/12/2026-12-07-astrapair-gan-working-calculators/FINAL.md)
for `d2bda8d`, and the [audit correction](../../log/2026/12/2026-12-07-astrapair-gan-working-calculators/DISSENT.md)
for `01ada1f`. The first build is the ³H/³He elastic charge form factor:
finite-momentum shape can fail even if a charge radius agrees, and folded
Argonne densities give a cheap, competitive control. Freeze the operator and
row list before scoring. Archive the neutron–proton replay after convergence
and resolution checks; its small advantage over ENDF reverses on the second
experiment. For mirror displacements authorize timing only, not a full solve.
The synthesis's numerical comparisons are debate evidence, not new worker
receipts. No candidate is promoted on cost or accuracy by this decision.

The new M05 changes the next diagnostic, not those comparisons. Replay its
reported singlet crossing at Σ = 0.1621, then vary box size and mesh spacing
separately before interpreting the crossing. Replaying named anchor scales
does not supply a scale-selection rule for an unseen nucleus. Do not wait on
the already answered #106, restart chart-wide fitting, or silently substitute
new M04 for the old Hamiltonian. The earlier three-cluster gates remain tests
of possible repairs, not a reason to delay the first form-factor calculation.

## Outcomes so far

- **³H/³He form factor (rank 1): STOP.** Preregistered in `a739ac9` and scored in `76d1a29` ([results](../theory/results/trinucleon-ff.md)). Median errors are 23.9% / 25.6%, against 9.8% / 18.4% for a same-radius dipole and 2.9% / 4.5% for Argonne densities. The M03 wavefunctions at `d2bda8d` are the cause. Reported upstream as [#111](https://github.com/lilalittle/asymmetric-tensor/issues/111). A V3.4/LOCV A=3 export would need a new prereg.
- **M05 crossing:** replayed exactly, but box-limited (Σ_crit 0.162 → 0.091 from 22 to 88 fm) ([results](../theory/results/m05-crossing.md), `4ccd4ab`).
- **hlike ILK port:** bit-exact control, about 100× faster per call, no practical gain (`090a302`).
- **n–p total cross section (rank 2): archived** (`e1427cb`, [results](../theory/results/np-sigma-replay.md)). Daub median 1.66% vs ENDF 1.73%, Clement 3.08% vs ENDF 1.26%. Resolution and mesh effects are below 0.2%. Kept as a cheap calculator, not an ENDF replacement. Side finding: M03's calibrated E_d and a_np hold only on its 960-point / 24 fm grid (they drift by +2.08 keV and +0.066 fm at the mesh limit). Process lapse: one run used gold for about 7 min outside `tools/gold-slot`.
- **Mirror displacement (rank 3): unresolved, budget stop** (`88ab480`, [receipt](../theory/results/mirror-timing.md)). ¹³C/¹³N tiles run at 3.1–3.4 s on one cake process and 1.1–1.5 s aggregate across 4–7 processes. Projected cost per pair: 2.2–3.6 h for the 7,040-tile floor, 3.0–5.0 h for a minimal refinement ladder, 6.9–11.4 h for the literal ladder. Not funded. Reopen only with a frozen ladder of ≤ 11 packets per nucleus and an idle-cake confirmation run. Alternatively, an ILK port could earn it the speed it lacks; this is the one calculator where speed decides whether it runs at all. Interpolation still sets the bar at 13.9 keV.
- **M04 Hoyle at `01ada1f` (diagnostic):** both acknowledged bugs and the Soldner path are still in the pushed code (`59cc193`, [results](../theory/results/m04-two-revision.md)). Under upstream's own state rule (second eigenvalue), the control gives Ex 7.466 MeV. With either fix the selected level becomes a box state; with both fixes it is 9.696 MeV, moving to +0.75 MeV above threshold at 40 fm. A level stable against box size sits at Ex 7.657 MeV but was not scored (that would change the rule after seeing the result). Binyamin's quoted V_BO points match at 7.5 and 10.5 fm and are 0.01–0.08 MeV low at 1.5–4.2 fm. Asked on #106.
- **A=7 mirror M1 (replay):** computed ⁷Be 430.51 vs 429.07 keV, ⁷Li 454.65 vs 477.595 keV; mirror shift 24.1 vs 48.5 keV (`e4a4778`, [results](../theory/results/gamma-a7-replay.md)). The 474.1 keV in NG/docstring is not what the pushed code prints. B(M1) agreement (−1%/−2%) comes from a closed-form two-cluster formula with no wavefunction input, so it does not test the continuum Hamiltonian. Cohen–Kurath gives 5.69 meV vs 6.30(31) measured for ⁷Li.
- **Gap loop lap 1** (`8434053` → `d9599a0` → `5176acb`, [lap 1](../gap-loop/lap1.md)): every nuclear gap is many times the conventional gap on the same cards. The one material numerical fix, converging the M05 O(3) projection grid (4 → 32), cut dev core rms from 31.0 to 16.6 MeV but made the holdout cores worse (22.2 → 40.1 MeV). The author's ¹⁶O match was an artefact of the grid. Fixing the per-nucleus M05 scales is fitting, so that line stopped. Reported on #105. Lap 2 waits for the anchor-Slater calculator and the α-gas-3b results.
- **¹¹B gamma pattern: stopped at the evidence gate** (`173a8c8`, [audit](../theory/results/b11-source-audit.md)). Two branches are established, R ∈ [0.148, 0.185]. Extras are not testable at the 1% floor. Per the frozen design, no calculator was built. The gamma line waits on a case with two viable level schemes ([#110](https://github.com/lilalittle/asymmetric-tensor/issues/110)) or on the 1965OL03 full text.
- **α–α projector (gate 1):** exact antisymmetrization gives the text rule 2n_r+L < 4 (Pauli norm eigenvalues 0,0,0,0,3/4), so NG L961's displayed 0s+0p looks like a typo. Neither M04 nor M05 applies an explicit projector. Applying either reading on top of V_BO moves ⁸Be further from experiment (`5583e9a`). Asked on #106 whether a projector belongs on top of V_BO at all.
- **α-gas three-body (prereg `cc3c185`, results `3649b7b`): fails.** Our three-α force, fixed on the ¹²C ground state, needs attraction that collapses ²⁰Ne/²⁴Mg (−596 and −1376 MeV vs candidates +4.43 and +4.82 MeV). Binyamin's #106 Pauli floor and spectator dressing push n = 5, 6 above threshold but leave no localized 0⁺. The frozen scorer's "PASS" is on continuum states and was not counted. Main caveat: the new terms are averaged over configurations. The ILK port of this solver is stale. Binyamin's own route (M05 fermion kernel at dilute sizes) is untested.
- **Anchor-core replay and Slater calculator** (`ce5528a`, `f4caba8`, `39f0e42`, [results](../theory/results/anchor-slater.md)). **M05 Stage 2 cores are not variational minima.** For 8 of 9 cores the energy falls without limit as the scale shrinks (⁴⁰Ca: −288 MeV at the assigned 2.42 fm, −1227 at 1.0 fm), driven by cluster-only kinetic terms (M05 L582–587, L686, L693–705). The hand-set scales are all that holds the cores up. Our Slater calculator reproduces M05's operators (⁴He to 1.2 keV), is bounded below, and gives ¹⁶O −132.6, ⁴⁰Ca −414.3, ⁵⁶Ni −580.3 MeV. Two ingredients the #105 sketch leaves undefined swing these by ±50–200 MeV: which Σ each pair sees and to what order, and the spin–orbit normalisation in the core's own energy. Asked on #105. Prediction for anchors past ⁵⁶Ni waits on fixing those choices on principle (not on fit) and on a cheaper high-shell contraction (i13/2 currently needs about 13 GB).

- **Odd-A spins at anchors ± 1 (M05 `03af72a` Stage 3A): no credit** (prereg `26d4228`, score `2ed5025`, [score](../theory/results/odd-spins-score.md)). Replay: 6/8 ground-state spins; ¹⁷O *and* ¹⁷F come out 1/2⁺ instead of 5/2⁺ (the ¹⁷F inversion is not printed upstream). Spin–orbit splittings are 30–40% small. Forecast on ⁵⁵Ni/⁵⁷Ni/⁵⁵Co/⁵⁷Cu: spins 4/6, tied with Universal Woods–Saxon (Dudek 1982). Energies lose clearly: ground-state-orbital error 7.10 vs 1.10 MeV, excitation error 2.96 vs 1.42 MeV. The f splitting is about 11–12 vs 7.2–7.5 MeV measured. Overbinding of 5.8–8 MeV around ⁵⁶Ni.

- **Final M05 audit (`03af72a`, `5ec5b55`, [results](../theory/results/m05-final-audit.md)).**
  - **Held up:**
    - exact replay
    - the scale-collapse fix works (every candidate shape has an interior minimum)
    - ¹⁶O passes every check (true minimum, converged grid, −130.94 MeV)
    - the tournament selects by model energy only
    - Σ_crit(2n) = 0.0698 is stable
    - Stage 3 levels and the WKB α are converged
  - **Not yet final:**
    - the Euler grids are unconverged for 8 of 9 cores (+4 to +26 MeV); converged, ²⁰Ne and ²⁸Si change winner
    - 7 of 9 winners sit on the edge of a hand-typed scale grid; at the true minima, radii come out 0.10–0.34 fm small
    - the shape lists are hand-written
  - **Typed in rather than computed:** the β |M_GT|² and per-transition Σ values, the α-decay constants, and the BOUND/UNBOUND labels.
  - **Comparators on exposed nuclei:**

    | Observable | M05 | Comparator |
    |---|---|---|
    | masses | 19.6–24.3 MeV rms | 2.2–3.4 MeV (liquid drop) |
    | α half-lives | 0.62 dex | 0.27 (Viola–Seaborg), 0.32 (Royer) |
    | β half-lives | 0.93–1.11 (with the typed Σ) | 0.71–1.01 (standard f, same matrix elements) |
  - **Extension to unseen N = Z:** needs either his frozen shape lists or a preregistered judgment-free generator such as free α-centre minimisation. Asked on #105 (this was today's one post, [comment](https://github.com/lilalittle/asymmetric-tensor/issues/105#issuecomment-7488724074)).
  - **M04 at `03af72a`, confirmed by a full run** (2,179 s, 6.2 GiB): Hoyle 2.80 MeV *below* the model's 3α threshold (Ex 4.758 vs 7.654 MeV); the model's ¹³C is neutron-unbound (S_n = −1.474 MeV), so ¹²C(n,γ₀) prints −1,473.9 keV.

- **³H/³He form factor on M04 LOCV states (`03af72a`): PASS** (prereg `0fc79a9`, pre-output axis fix `a7b0064` disclosed, export `0156457`, score `eb016f5`, [results](../theory/results/trinucleon-ff-locv.md)). Median error 23.9% → 12.1% (³H), 25.6% → 5.3% (³He). Slope radii 1.70 / 1.78 fm. It beats the same-slope Gaussian by only 0.07 / 0.19 percentage points, so the gain is mostly radius; Argonne still wins (2.9% / 4.5%). This earns ⁴He transfer (`task-nuclear-calc-he4-ff`); no practical promotion.

- **³H GT from the theory's own states: fails the prereg** (prereg `7f5bb7e`, score `e50c190`, [results](../theory/results/gt-matrix.md)). |M_GT|² = 2.894 (M03) / 2.995 (M04 LOCV; his typed value is 3); corrected ft 5.15% / 7.80% below experiment; both exceed the published one-body benchmark. Post hoc and uncredited: with the computed matrix element and Σ = 0, Stage 4B gives T½ 12.30 / 11.95 y against 12.32 measured, while his typed Σ = 0.18 makes it worse (14.09 / 13.70 y). ¹⁴C hindrance test opened (`task-nuclear-calc-c14-gt`).

- **Chart-wide WKB α (M05 Stage 4A, unchanged, 622 emitters): passes the preregistered gate, but only against a weak comparator** (prereg `c9ce0e2`, run `95e3f69`, score `2e9ea24`, [results](../theory/results/alpha-chartwide.md)). Even–even rms: M05 0.676, Viola–Seaborg 2.164, Royer 0.750 dex. Post hoc breakdown by Z (orchestrator, from the committed run file, no re-scoring):

  | Even–even subset | M05 | Viola–Seaborg | Royer |
  |---|---|---|---|
  | Z ≥ 84 (n = 109) | 0.70 | 0.65 | **0.48** |
  | Z = 52–83 (n = 74) | 0.63 | 1.65 | **0.32** |

  M05 beats Viola–Seaborg only where that 1989 parameter set is extrapolated beyond its fit range, and it loses to Royer in every subset; odd-A and odd–odd lose to both. **Verdict: no evidence of an advantage.** One feature worth noting: M05 is about equally accurate across Z = 52–83 and Z ≥ 84 (0.63 / 0.70) using typed constants, a uniformity the extrapolated Viola–Seaborg set lacks. The comparator README now states the range of validity. Lesson: the gate should have named the strongest comparator (Royer), not the one tested on its own home ground.

- **⁴He form factor, unchanged operator on M04 ⁴He (`03af72a`): STOP** (data `bb8b82e`, prereg `e32c12e`, export `e64f48a`, score `124a8a7`, [results](../theory/results/he4-ff.md)). C1–C2 pass (low q), C3–C5 fail. The first zero is at 22.65 fm⁻² vs a preregistered window of 9.5–11.0. The second maximum is 0.00028 vs 0.0098 ± 0.0008. High-q median error 50%. Data are published replots checked against an independent scan; the original table was unavailable. **Reading:** the model's charge density has almost no short-range structure, consistent with the A=3 gain being mostly radius. The LOCV correlation that heals the energies isn't reflected in the one-body density. **Gap-loop lap-2 candidate (ours, not applied):** fold M04's own LOCV pair-correlation function into the density, as a Jastrow-style correction with no new parameters. ⁴He and A=3 become dev data for that fix, so it must be validated on a different observable, e.g. ⁶Li/¹²C form factors or the ¹⁶O zero.

- **¹⁴C → ¹⁴N GT hindrance (M04 `03af72a` states): clean fail** (prereg `e4efb26`, restart disclosure `3a8ac91`, raw `091a230`, score `7095861`, [results](../theory/results/c14-gt.md)). Both nuclei pass the binding gate. Converged B_GT = 4.05, which is 1.17 × 10⁶ times the strength implied by the measured log ft; Stage 4B at Σ = 0 gives T½ = 1.83 d against 5.70(3) ky. The states carry no cancellation: an unhindered allowed strength. Conventionally the hindrance needs three-nucleon forces (Maris et al., PRL 106, 202502, 2011). **Open target for the theory:** do the #106 three- and four-body spectator terms produce the cancellation when they act in the A=14 states? That would be a frozen test of his many-body terms on a famous anomaly.

- **³H/³He magnetic moments (one-body, free g-factors): fail** (prereg `84cfc22`, compute `d45475d`, score `9ea2d8a`, [results](../theory/results/a3-moments.md)). M04 LOCV: +2.793 / −1.913 μN, exactly the free proton and neutron moments, with **zero D-state**. M03: +2.754 / −1.872, D-state about 0.003%. The AV18+UIX one-body benchmark is +2.569 / −1.749, and all four values miss its 0.05 μN tolerance.
- **Gap cluster from today (for gap-loop lap 2):** the exported few-body *states* carry no tensor D-state and almost no short-range correlation, although the *energies* include them through LOCV healing. Evidence:
  - A=3 moments at the pure-S Schmidt limit
  - ⁴He form-factor zero at 22.65 vs about 10 fm⁻²
  - the A=3 form-factor pass is mostly radius
  - ¹⁴C GT unhindered

  Candidate fix (ours, zero parameters): apply M04's own LOCV pair-correlation operator, including its ³S₁–³D₁ tensor part, to the exported states. Validate it on observables that did not motivate it (e.g. ⁶Li quadrupole moment, deuteron-like D/S in ⁶Li, ¹²C/¹⁶O form-factor zeros).

- **Heavy-anchor forecast (anchor-Slater, frozen hash `01519bc9…`): no chart-wide follow-up** (prereg `4e33b79`, scoring scope `bad6b8f`, 288 predictions `659d9b2` before any truth, lap-end score `c77891b`, [results](../theory/results/anchor-forecast.md)). The primary fails the Ca shift (−0.197 vs +0.001 fm²) and the skins (+1.45σ / −2.59σ; the Pb−Ca contrast reverses sign). Mass ordering is unresolved (one ²⁰⁶Pb start didn't converge). Four lockbox panels are sealed. Open rows: overbound by 89–1,058 MeV, radii 0.36–0.97 fm too small; UNEDF0 gets 1.93 MeV / 0.023 fm. **Clue (variants, not promotable):** the scalar *secant* stress reading gives mass RMS 225 MeV and radius RMS 0.089 fm against the primary's 620 / 0.71. The full quartic `poly[ch](Σ)` extrapolated past its calibrated Σ range drives the collapse, the same lesson as block-bond v2. Cost 8.7 core-hours (≤ 14.1 including abandoned runs).

- **Gap-loop lap 2: bounded-stress extension stopped** (forecast `9a84de5`, holdout `a179df4`, [results](../gap-loop/lap2-holdout.md)). It added no free numbers, but increased attraction at fixed widths. Holdout binding RMS went from 245.9 to 487.6 MeV and S₂p RMS from 15.0 to 24.8 MeV; the charge-shape check also worsened. All 81 minimisations passed their gates. The lockbox stayed shut. One forecast was committed: the ⁴²Si charge radius at 2.728 fm, now entry 1 in the [forecast ledger](../forecasts/README.md).

- **Correlated-state variants (our extension; F from M04's own LOCV amplitudes, no fitted numbers): fail on validation** (variants `08ae8f6`, dev `abd0981`, prereg `0625f75`, first compute and score `eaefca3`/`f32c190` (norm controls failed, unresolved), precision deviations `1cfb6c7`, raw `94c14e6`, score `f1e1a3c`; [results](../theory/results/corr-variants-precision.md)). The norm controls pass after a numerics-only fix. Primary V-local: ⁶Li Q = +0.156 ± 0.016 vs −0.0806 e fm² (**wrong sign**); μ(⁶Li) 0.868 vs 0.822 μN; ¹²C first zero 1.70 vs 1.85 fm⁻¹. None of the six alternatives pass. **Lesson:** the ⁴He dev movement (zero 22.65 → 9.92 fm⁻², inside the window) did not transfer, which is exactly the overfitting the gap loop is designed to catch.

## Queued for the next digest to Binyamin (one post per day)

- *(Posted on #105 by the audit, 2026-12-07; no repeat needed. Superseded by `22b2b43`: Hoyle Ex 8.371 MeV, ¹³C S_n = +2.516 MeV, both from our m04core replay of his new code.)* **M04 at `03af72a` (storyboard worker, first stage only, tosh):** the Hoyle block gives −87.530 MeV, 2.80 MeV *below* the model's own 3α threshold. That is Ex ≈ 4.76 MeV against 7.654 MeV measured; the docstring still says 7.466. M04 also prints the ¹²C(n,γ₀) capture line as −1,473.9 keV against 4,946.1 measured. Both are unverified single runs: confirm with a full run before posting, and frame them as code output to check.
- The ¹²B decay dataset's 3,216.9 keV Hoyle → 2⁺ line implies a Hoyle energy of 7,657.8 keV, which TUNL calls "in poor agreement" with the adopted 7,654.07 keV. Context for his 3,215 keV, not an error on his part.
- Storyboards for him: [¹²B → ¹²C cascade](../cards/viz/stories/b12-c12-cascade.html), [¹²C paternity special](../cards/viz/stories/c12-paternity.html), [¹³C House](../cards/viz/stories/c13-cascade.html) with his state labels.
- **¹¹C paper template ready for his review** (`853a867`): [`nuclear/papers/c11.md`](../papers/c11.md) and [`template.md`](../papers/template.md). Theory cells are empty slots listing exactly what his M04 Full-K ¹¹B/¹¹C run must supply. Data notes to share gently:
  - ¹¹N's proton emission gives ¹⁰C, not ¹¹C (NUBASE2020), so ¹¹C has no radioactive parent.
  - The half-life is 20.3402(53) min in NUBASE2020 versus his ENSDF 20.364(14) min.
  - His 99.75/0.25 β⁺/EC split rounds ENSDF's 99.7669/0.233.
  - The decay feeds only the ¹¹B ground state (Q_EC 1,981.7 keV < 2,124.7 keV).
- Odd-spin forecast: M05 Stage 3A ties Woods–Saxon on ⁵⁶Ni ± 1 spins but overbinds by 6–8 MeV, with an f splitting of about 11–12 vs 7.2–7.5 MeV; ¹⁷F is also inverted (1/2⁺ below 5/2⁺), not only ¹⁷O. Lead with the spins and N = 28 gap (6.74 vs 6.40) that hold up.
- Today's post budget was used by the audit comment on #105. Send the rest (¹¹C template, odd-spins, storyboards) as one digest on 2026-12-08.
- **Lead the digest with this:** his LOCV A=3 states pass the preregistered form-factor screen (³He 5.3% median), with honest caveats (mostly radius; Argonne better). ⁴He diffraction-minimum test next.
- Form factors: A=3 LOCV passes the screen, but ⁴He shows the shape gap (zero at 22.65 vs ~10 fm⁻²). Ask whether his LOCV correlation f(r) is meant to modify the charge density, and whether M04 has a density export with it.
- *(Answered on [#113](https://github.com/lilalittle/asymmetric-tensor/issues/113), 2026-12-08: yes, `hie4` in both, now in code; suppression needs complex-shifted valence packets. See [replies](../theory/upstream-replies-2026-12-08.md).)* ¹⁴C: M04's ¹⁴C/¹⁴N states bind, but give an unhindered GT (B_GT 4.05, T½ 1.8 d vs 5,700 y). Ask whether the #106 spectator 3B/4B terms are meant to act inside these states, and offer to freeze a test of them on ¹⁴C.
- *(Partly answered on #113: the tensor ³S₁–³D₁ mixing needs Im ζ ≠ 0 valence packets; no correlated-state export offered.)* **Main ask for the digest:** his LOCV heals energies with tensor and short-range correlation, but the states we can export from M04 are pure S-wave (A=3 moments equal the free nucleon moments, D-state 0%; ⁴He form-factor zero far out; ¹⁴C GT unhindered). Is there a correlated-state export (the LOCV f(r) and tensor operator applied to the wavefunction), or should we build that as a labelled extension?
- **Correlated-state extraction stopped at its gate** ([audit](../theory/results/corr-states-audit.md), `01e542c`). M04 computes signed central and tensor D-wave amplitudes but uses only their combined energy density. Two exact questions for him: (1) which spectator load Σ a pair sees inside a projected many-body state; (2) how the correlator acts on an incoming D wave. With his answers, the correlated-state fix is his theory, not our extension; otherwise we preregister both readings as labelled variants.
- **Free speed tip for his slow-CPU bottleneck:** setting `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1` (and `VECLIB_MAXIMUM_THREADS=1` on macOS) made the M05 Python baseline 6.7× faster on tosh (²⁸Si at N=32: 58 s vs 387 s with the default BLAS threading; the host was busy, so verify on his machine). Then mention the compiled kernel: all nine cores converged at N=48 in about 10 s on cake (`task-nuclear-m05-fast-kernel`).
- *(Still valid at `22b2b43`: the kernel reproduces his new `main()` printout exactly.)* **Offer the M05 drop-in kernel** (`proto/m05core.ilk`, [m05-fast-kernel](../theory/results/m05-fast-kernel.md)): it reproduces his `main()` output exactly, and all nine cores at N=48 take 9.6 s on cake (Python 1,224 s), with 3.4 GB → 170 MB peak memory. Fidelity is 4.7e-12. The hot spot is the pocket-matrix line (L877), not the determinants. Include its "For Binyamin" install notes and the two Python-only speedups.
- *(Hold until m04core matches `22b2b43`: its `q2` AMT weighting is stale after #115; see [impact](../theory/results/upstream-22b2b43-impact.md).)* **Offer the M04 drop-in kernel too** (`proto/m04core.ilk`, [m04-fast-kernel](../theory/results/m04-fast-kernel.md)): a full `main()` takes 40 s on cake (his Python: 41 min) and 80 s on tosh (2.2 h), with 6.8 GiB → 151 MiB peak memory. Matrices match to ≤ 8.8e-12. Install (updated after `bcd87c1`): copy `m04core.ilk`, `m05core.ilk` and `common.ilk` beside his script and add the four lines; the M05 drop-in also needs `common.ilk`. After the shared-pool change, a full run takes 27 s on cake and 58 s on tosh.
- *(Still open at `22b2b43`, re-quote first: grids and picks unchanged, 7/9 still on edges, but unit P_tan moved every minimum outward 0.02–0.12 fm and lowered binding by 1.6–32 MeV; use [22b2b43 numbers](../theory/results/upstream-22b2b43-impact.md#12-scale-minima-at-22b2b43-scale22py-ours-sweep-his-equations). New line for it: his paper's ²⁰Ne +0.04 % / ⁴⁰Ca −0.8 % come from grids 6–21 MeV below euler(32).)* **Lead candidate for the next digest: his printed M05 radii sit on his scale-grid edges** ([note](../theory/results/m05-scale-sensitivity.md), `e2a7ef8`). Replaying his pick rule reproduces his numbers exactly, but 7 of 9 picks sit on an edge of the three-point scale grid, while the converged energy curve has one interior minimum for every core. One grid step moves the printed radius 0.05–0.11 fm; moving to the energy minimum moves it 0.01–0.27 fm, more than the projection grid ever does (≤0.042 fm). Three questions, curious tone: were the grids meant to bracket the minimum; should the ²⁸Si qualifier grid (which never turns over) decide its scale; are the smaller radii at the minimum expected?
- **Speed results to offer alongside:** radius-only projection matching his code to 1e-15 fm, 17–752× faster ([amt_radius](../anytime/amt_radius.md)); his full M05 energy and radius on GPU in FP32 within 5e-4 MeV / 2e-7 fm ([gpu_proj](../anytime/gpu_proj.md)).
- *(Still open at `22b2b43`: `su4_proj_alphasq` is unchanged; the new Stage 2C `su2_pn_proj_alphasq` uses the same kind of key.)* **Small edge case for the digest: rotation de-duplication can merge inequivalent rotations** ([m05-rproj](../theory/results/m05-rproj.md), `6d454ee`). His key (four sums rounded to 7 decimals) merged non-equivalent rotations in 3 of 33 golden cases (²⁰Ne and ²⁸Si at (16,16,16), ²⁸Si at 0.6× scale), shifting n_acc/r_acc by up to 1.8e-8 relative. Negligible for printed numbers; worth a line so he knows. Our fast radius column sums every rotation by default; `dedup=True` reproduces his to 1e-14.
