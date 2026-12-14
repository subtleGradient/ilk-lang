You are side A (astra-A); the other side is astra-B.

ROLE: synthesizer. Below is the QUESTION and both sides' final plans plus the last attacks. Write the
single plan both sides could act on: keep what survived attack, drop what did not, and where they still disagree,
choose with a reason and list the disagreement under a final heading "Open disagreements". The result must stand
alone as the deliverable. End with the line: VERDICT: SYNTHESIS

Repository root: /home/tom/Work/tries/2026-12-05-assembly-code-wt/nuclear. Run directory (read-only for you): log/2026/12/2026-12-07-astrapair-gan-gamma-patterns.

Your final message must contain your complete reply; it is saved verbatim.


===== QUESTION =====
# Can M04 predict a gamma pattern, not just one selected line?

Planning question, not a preregistration. Keep the dataset paused. For the
observational side run `python3 nuclear/theory/gamma_lines.py Li --mass 7`
from the root; omit `--mass` for all represented isotopes, or add `--level`
with the initial level index to isolate a state. The [catalogue](../cards/data/ensdf/README.md)
contains adopted transitions, not source-specific photon yields. Frequency
is photon energy divided by Planck's constant, not an independent test.

**Prior:** the A=7 mirror M1 pair in [M04](../../repos/asymmetric-tensor/Nuclear%20Geometry/trefoil_04_part2_quantum_gcm_z3_to_z7.py)
(`01ada1f`, `lab_rows`) is a tractable replay, not an unseen spectrum. Trace
the two calculated energies and M1 matrix elements separately from literals
used for comparison. Test whether the mirror shift as well as the absolute
energies is right. Do not count a capture cascade sum, E0 excitation or
particle-dominated resonance as a single bright photon at the level spacing.
The [previous rotor](../theory/results/cluster-rotor.md) missed all 16 held-out first-2+ energies.

**Decision requested before building:** choose one light system and preparation
with multiple identifiable branches, a pinned conventional shell-model
interaction/operator and published line assignments independent of the fit.
Can the continuum Hamiltonian generate initial and final states without using
their measured energies? Specify recoil treatment, transition operators,
multipole mixing, competing channels and which inputs were calibrated. Compare
branching within the same initial state; require explicit populations and
detector response before comparing peak heights across initial states.

**Required review output:** commit a fixed energy window, line eligibility,
one-to-one matching rule, energy and relative-strength thresholds, treatment
of unresolved or unplaced lines and upper limits, a cost budget and stop rule
before scoring. Penalize both missing and extra detectable lines. If it beats
the comparator, freeze a forecast for a separate uncertain assignment:
energy interval, multipolarity and a companion branch that could distinguish
two level schemes. Record what observation would rule it out. Ask Binyamin
which ambiguity a spectroscopy measurement could actually resolve, without
using the eventual comparison spectrum to choose tolerances.

Asked upstream in [asymmetric-tensor #110](https://github.com/lilalittle/asymmetric-tensor/issues/110).

## Context added 2026-12-07, before the design debate

- Binyamin's [#110 reply](https://github.com/lilalittle/asymmetric-tensor/issues/110) proposes ¹¹B/¹¹C bound states (presence or absence of companion lines; primary) and ¹⁰B 1⁺ vs 2⁺ (relative intensity, with a double-escape trap; secondary). It also supplies an exposure ledger. A=11 is in our ENSDF snapshot (76 gamma rows), so label it model-unseen, not blind. The evaluated J^π are public.
- The [A=7 replay](../theory/results/gamma-a7-replay.md) found ⁷Li computed at 454.65 vs 477.595 keV, mirror shift 24.1 vs 48.5 keV. B(M1) comes from a closed form, not a wavefunction matrix element. Any branching prediction therefore needs a transition operator acting on computed states, which may be our addition.
- The [gap-loop rules](../gap-loop/README.md) apply: committed forecasts are the real test.



===== CONTEXT FILE nuclear/theory/results/gamma-a7-replay.md =====
# A = 7 mirror M1 lines from M04 at `01ada1f`: replay

Task: [gamma A=7 replay](../../../.tasks/task-nuclear-calc-gamma-a7-replay.md). Question:
[gamma patterns](../../questions/gamma-patterns.md). Code:
[`trefoil_04_part2_quantum_gcm_z3_to_z7.py`](../../../repos/asymmetric-tensor/Nuclear%20Geometry/trefoil_04_part2_quantum_gcm_z3_to_z7.py)
at upstream `01ada1f` (sha256 `de3fe4ec…`). Line numbers refer to that file.

**This is a replay, not a prediction.** Binyamin's own exposure ledger
([#110, 2026-12-07 08:42Z](https://github.com/lilalittle/asymmetric-tensor/issues/110)) lists:

> **Previously benchmarked transitions (treat as known/replay, NOT blind):** […]
> **${}^7\mathrm{Li} / {}^7\mathrm{Be}$:** $1/2_1^- \to 3/2_1^-$ mirror $M1$ lines ($477.6$ & $429.1\text{ keV}$, $B(M1)$) — `M04` (your control).

The same ledger states that only (G_S, C_FB) were calibrated, at A = 2, and that no γ energy or
B(Mλ) was fitted. Nothing below tests that statement beyond what the code shows.

## Bottom line

- **Computed:** the two excited-level energies, and therefore both γ energies and the mirror
  shift. They come from a GCM diagonalization (18 hand-placed α + t/h configurations each).
  - ⁷Be*: **430.51 keV vs 429.07 ENSDF (+1.44 keV, +0.34%)**.
  - ⁷Li*: **454.65 keV vs 477.595 (−22.95 keV, −4.81%)**.
  - Mirror difference E_γ(⁷Li*) − E_γ(⁷Be*): **24.13 keV vs 48.53 (−24.39 keV)**. The model
    gets the sign and half the size.
- **Upstream's ⁷Li claim is not reproduced by its pushed code.** The docstring, NG L734,
  L1199, L1318 and L1497 all claim 474.1 keV (−0.73%) for ⁷Li*. The code at `01ada1f` prints
  454.6 keV. At `d2bda8d` the same rows printed 486.6 / 468.3 keV
  ([cake receipt](../../upstream/replay/cb149d3/cake/trefoil_04_part2_quantum_gcm_z3_to_z7.out)).
- **Not computed from any wavefunction:** B(M1), τ(⁷Li*) and the moments printed with them.
  - B(M1) is the textbook single-configuration (L = 1, S = ½) point-cluster formula,
    (g_s − g_l)²/2π.
  - Its inputs are a cluster g_s built from the measured proton or neutron moment plus a model
    offset, and g_l = Z/A.
  - It agrees with ENSDF to −1.0% (⁷Li) and −2.1% (⁷Be). Using the *measured* ³H/³He moments in
    the same formula gives the same numbers to 0.2%.
  - So the B(M1) agreement tests the cluster-limit formula plus the triton and helion moments,
    not the continuum Hamiltonian.
- **Conventional comparator** (Cohen–Kurath p-shell shell model, as tabulated by Pervin et al.
  2007): Γ_M1(⁷Li*) = 5.69 meV, i.e. B(M1) ≈ 4.46 μ_N² against measured 6.30(31) meV. M04's
  closed-form 4.87 μ_N² is closer, but it is not the same kind of calculation (above). No
  published CK value for ⁷Be* was found in that table.

## 1. Trace of `lab_rows` (L2444–2455) and its inputs

| Quantity | Where | Computed or literal | Value at `01ada1f` |
|---|---|---|---|
| ⁷Li/⁷Be configurations | L1966–1975 | **hand-chosen inputs**: α at −3r/7, t/h at +4r/7 on z, r ∈ {1.60, 2.25, 3.00, 3.90, 5.05, 6.50} fm × three 3N "modes" (b, b′, dz) from L1956 | 18 each |
| E(3/2⁻), E(1/2⁻) ⁷Li | L1977–1980 (`run_ax_z3`, J = 3/2, 1/2, π = −; `solve_hw_spectrum` lowest root) | **computed** | −38.35627, −37.90161 MeV |
| E(3/2⁻), E(1/2⁻) ⁷Be | L1978, L1981–1982 | **computed** | −36.57247, −36.14194 MeV |
| E_γ = ΔE − ΔE²/2M_A (`lkev`, L1728) | L2437–2438 | **computed** (recoil from the model's own mass) | 454.646 / 430.514 keV |
| Reference E_γ 477.6 / 429.1 keV | L2445–2446 | **literal** (measured) | — |
| Notes "mirror B(M1)=3.63", "tau=107.1 fs" | L2445–2446 | **literal strings**, not formatted from variables | — |
| g_l = 3/7, 4/7 | L1984 | **literal** (Z/A) | — |
| Δμ_IV = μ_p^mod − μ_p^emp | L1985 | literal model constant 2.9814 (L59, NG Table L561 "circulation subtotal") minus measured 2.79284734 | 0.18855 μ_N |
| B(M1; ⁷Li*) = (2(μ_p^emp + Δμ_IV) − 3/7)²/2π | L1987 | **closed form**, no wavefunction | 4.8745 μ_N² |
| B(M1; ⁷Be*) = (2(μ_n^emp − Δμ_IV) − 4/7)²/2π | L1988 | **closed form**, no wavefunction | 3.6283 μ_N² |
| τ(⁷Li*) | L1989–1991 | closed form from B(M1) and the **literal measured energy 0.47761 MeV**, not the computed 454.6 keV | 107.09 fs |
| μ(⁷Li), μ(⁷Be) = μ_{p,n}^emp + Z/A | L1986 | closed form from measured nucleon moments | +3.2214, −1.3416 μ_N |
| Table 10 g.s. references −39.245, −37.600 MeV | L2396, L2398 | **literal** | — |

We checked the B(M1) identification numerically, outside M04. For an l = 1 point cluster with
spin ½, μ = g_l L + g_s S, the quantity (3/4π)Σ|⟨3/2 M_f|μ_q|1/2 M_i⟩|² equals (g_s − g_l)²/2π
to 10⁻¹⁴. With M04's g_s and g_l it reproduces 4.87455 and 3.62827 μ_N². The effective cluster
moments 2.9814 and −2.1016 μ_N (NG eq. bth_mirror_moments, L1004) are close to the measured
μ(³H) = +2.978962 and μ(³He) = −2.127625 μ_N (CODATA 2018: Tiesinga et al., Rev. Mod. Phys. 93,
025010 (2021)). With those measured moments the same formula gives 4.8660 and 3.7078 μ_N².

**Our observation, not upstream's (no change made):** the orbital g-factor of α–t relative
motion is (Z₁A₂² + Z₂A₁²)/(A·A₁A₂) = 34/84 = 0.405 for α + t and 50/84 = 0.595 for α + h, not
3/7 and 4/7. Substituting these moves B(M1) by +0.9% (⁷Li) and +1.0% (⁷Be), the same size as
the residuals. This is a sensitivity, not a correction to score.

## 2. Comparison with ENSDF

Observed values come from `python3 nuclear/theory/gamma_lines.py Li --mass 7` and `Be --mass 7`
(adopted gammas: Tilley et al., ENSDF cut-off 23-Aug-2001). The catalogue carries no energy or
B(M1) uncertainties for these rows, so none are quoted. AME2020 binding energies are computed
from [ground-states.csv](../../atlas/ground-states.csv) atomic masses, with M(¹H) = 1007825.03190
μu and m_n = 1008664.91606 μu.

| Observable | M04 `01ada1f` | Observed | Residual |
|---|---:|---:|---:|
| B(⁷Li g.s.), MeV | 38.3563 | 39.2451 (AME2020) | −0.889 (−2.26%) |
| B(⁷Be g.s.), MeV | 36.5725 | 37.6008 (AME2020) | −1.028 (−2.73%) |
| B(⁷Li) − B(⁷Be), MeV | 1.7838 | 1.6442 | +0.140 |
| ⁷Li 1/2⁻ level, keV | 454.662 | 477.612 | −22.950 |
| ⁷Be 1/2⁻ level, keV | 430.528 | 429.08 | +1.448 |
| **E_γ ⁷Li\* → g.s., keV** | **454.646** | **477.595** | **−22.949 (−4.81%)** |
| **E_γ ⁷Be\* → g.s., keV** | **430.514** | **429.07** | **+1.444 (+0.34%)** |
| **Mirror shift E_γ(Li) − E_γ(Be), keV** | **24.132** | **48.525** | **−24.393** |
| B(M1↓; ⁷Li\*), μ_N² (closed form) | 4.8745 = 2.722 W.u. | 2.75 W.u. = 4.924 | −1.0% |
| B(M1↓; ⁷Be\*), μ_N² (closed form) | 3.6283 = 2.026 W.u. | 2.07 W.u. = 3.706 | −2.1% |

1 W.u.(M1) = 45/(8π) μ_N² = 1.7905 μ_N². τ is not in our ENSDF catalogue. Pervin et al. (below)
quote Γ_M1 = 6.30(31) meV, which gives τ = 104.5 fs. M04's 107.09 fs uses the literal energy.
With its own computed 454.6 keV, the same formula would give 124.1 fs (E³ scaling).

The excited levels sit 0.866 MeV (⁷Li) and 1.030 MeV (⁷Be) above the observed absolute levels.
The level *spacings* are what the γ lines test, and the ground-state errors mostly cancel in them.

## 3. Conventional comparator

Pervin, Pieper and Wiringa, *Phys. Rev. C* 76, 064319 (2007),
[arXiv:0710.1265](https://arxiv.org/abs/0710.1265), Table IV, gives electromagnetic widths in
eV. Their CK column is Cohen and Kurath, *Nucl. Phys.* 73, 1 (1965). We converted with
λ(M1) = 1.779 × 10¹³ E³ B(M1) s⁻¹, E in MeV, B in μ_N².

| ⁷Li(1/2⁻) → ⁷Li(3/2⁻) M1 | Γ (10⁻³ eV) | B(M1) at 477.595 keV, μ_N² |
|---|---:|---:|
| Cohen–Kurath shell model | 5.69 | 4.46 |
| GFMC, impulse approximation (Type I) | 4.58(3) | 3.59 |
| Experiment, as quoted there | 6.30(31) | 4.94(24) |

For ⁷Be(1/2⁻) → ⁷Be(3/2⁻) M1 the same table gives GFMC 2.62(1) and experiment 3.43(45) × 10⁻³ eV,
i.e. 2.83 and 3.71(49) μ_N², with no CK entry. We did not find a published conventional
shell-model ⁷Be B(M1) in this pass; a web search was unavailable (HTTP 402), and arXiv API
searches found none. The authors attribute the impulse-approximation deficit to missing
meson-exchange currents, expected at about 20%.

## 4. Runtime

| Run | Host | Wall | Peak RSS |
|---|---|---:|---:|
| Full pushed `main()` (both tasks) | cake (M4), 2026-12-07T08:57Z | 2815.5 s | 6435 MiB |
| M04 `main()` truncated before the ⁷Li configurations (checks, ⁸Be/Hoyle, ²H/³H/³He) | cake, 2026-12-07T09:48Z | 29.0 s | |
| Same, truncated before ⁶Li (adds the ⁷Li/⁷Be GCM and B(M1) formulas) | cake | 51.3 s | 317 MiB |
| **Marginal A = 7 block** | cake | **22.3 s** | |

The truncated run ([m04_a7_replay.py](../machines/m04_a7_replay.py)) reproduces every A = 7
value of the full run bitwise. Raw output: [a7-replay-cake.json](m04-work/a7-replay-cake.json)
and [run-01ada1f-cake.json](m04-work/run-01ada1f-cake.json) (`a7`, `lab_rows`). Cake was shared
with another worker's job (load ≈ 8–9 of 10 cores), so these times are upper bounds.

## 5. Verdict and what is open

- **Energies:** a replay with one hit and one miss. ⁷Be* is within 1.5 keV. ⁷Li* misses by
  23 keV, so the mirror shift comes out at half its observed size. That is a genuine
  model-vs-data difference: the Coulomb and isospin structure that splits the mirror pair is
  only half captured. Neither line was blind.
- **B(M1):** a closed-form cluster-limit replay that is insensitive to the Hamiltonian. It does
  not count as evidence for the wavefunctions.
- **Open:**
  - Whether the 474.1 keV in NG comes from an unpushed version. This was raised briefly on
    [#106](https://github.com/lilalittle/asymmetric-tensor/issues/106#issuecomment-7478133518).
  - A GCM-wavefunction M1 matrix element, which M04 does not compute.
  - A conventional ⁷Be B(M1) with reference.



===== CONTEXT FILE nuclear/theory/upstream-replies-2026-12-07.md =====
# Binyamin's replies of 7 December 2026: what each changes

Read in full on 2026-12-07 (UTC) from [asymmetric-tensor #103–#110](https://github.com/lilalittle/asymmetric-tensor/issues/103).
#103 and #105 each carry a formatting-only repost. **#104 (moments) and #107
(decay/fission) are unanswered.** Upstream code is at `01ada1f`. These are the
author's statements. Our checks of them are tracked as tasks; none is verified
here.

| Issue | What he says | What we do with it |
|---|---|---|
| [#103](https://github.com/lilalittle/asymmetric-tensor/issues/103) | NG V3.4 is authoritative for A ≥ 2; the M0x scripts at `d2bda8d` lag it. Drop Soldner α_s¹ everywhere, keeping Helmholtz α_s² = (1+Σ)⁻¹. Freeze (G_S, C_FB) = (144.80, +41.61), G_B ≡ 0, G_M = 15.171 "MeV/fm". M02 is only a topological scaffold. *Cavitation Mechanics* is the **newer** zero-parameter A = 1, 2 derivation, but must not be mixed with NG's A ≥ 3 bank. LOCV block energies are α −28.243249, t −8.287, h −7.419 MeV; M03's −25.951/−8.117/−7.346 MeV are pre-LOCV values. | Trinucleon prereg documents the lag and the energies. **G_M units:** (9/10)√α·ħc is MeV·fm, not MeV/fm (M05 task checks the code). Our earlier reading of CM as a simplified note was wrong; fix in [assumptions](assumptions.md) when next touched. |
| [#105](https://github.com/lilalittle/asymmetric-tensor/issues/105) | Rigid 4.20 fm bond counting is not the method. Build each nucleus from the nearest 0⁺ anchor ⊕ particles / ⊖ holes, choosing the channel variationally. Anchor list runs ⁴He…²⁰⁸Pb; protons and neutrons close separately. Gives Σ̄ formulas, with values 0.213/0.37/0.43/0.46 for ⁴He/¹⁶O/⁴⁰Ca/⁵⁶Ni. **Heavy-nucleus prescription:** a nonlocal Slater determinant, direct + exchange traces with `poly[ch](Σ)` from `STEP12_BANK_B85`, V_LS and anti-screened Coulomb, minimizing E(b_p, b_n). He says the symmetry energy (32–38 MeV) follows from the A = 2 bank. M05 does not loop over the chart. | This is the first target-independent heavy-nucleus rule we have: new tasks `calc-anchor-slater-*`. M05's named anchor scales (DISSENT) remain replay. Anchors past ⁵⁶Ni were never computed upstream, so they can be preregistered. |
| [#106](https://github.com/lilalittle/asymmetric-tensor/issues/106) | The Coulomb join and K = 2 were bugs. Hoyle +0.372 vs +0.3795 MeV "confirms" (our label: exposed replay). Helmholtz changes V_BO at five radii. χ₁/χ₂ for α, t, h and 2N tables; Σ_crit(2n) = 0.1621, Σ_crit(2p) = 0.3647. Compact cores (¹⁶O–⁵⁶Ni) need the full 4N_α-fermion SU(4) kernel (M05 Stage 2) and come with energies. The 5–7α collapse comes from a missing Pauli floor ΔK = +4·max(0, N_α−4). Explicit 3-body and 4-body nucleon-level values and an α-level spectator term ΔV_spec. | Sent to the M04, M05 and α-gas-3b workers as published variants to test alongside our own. The relayed review's α-response mismatch (−34.26 vs −34.07 MeV at 0.75) stays open until the M05 trace settles it. |
| [#108](https://github.com/lilalittle/asymmetric-tensor/issues/108) | Get odd-A spins from h_rel(μ±) roots over the Pauli-orthonormalized core density; don't hard-code the order. M05 Stage 3A gives ⁴¹Ca 7/2⁻ and ³⁹K 3/2⁺. In ¹⁶O, 1s½/0d5/2 are inverted (a residual he asks us to report). Spherical seniority-1 only; deformed mid-shell needs Nilsson/K projection. | New task `calc-odd-spins`, after the anchor cores exist. Conventional comparators get these spins cheaply, so the bar is high. |
| [#109](https://github.com/lilalittle/asymmetric-tensor/issues/109) | Use reduced mass everywhere. QED/Lamb and hyperfine terms are outside the theory. Finite nuclear size from the theory's own r_E is optional. The (1s)² formula holds across Z; He 79.0085 vs 79.0052 eV. | Our choices stand. **His own expansion gives 0.15390625 against the exact Hylleraas constant 0.15766643**, so the formula approximates the 1/Z series and does not reproduce it exactly; our He-sequence result already treats it that way. ILK worker told to confirm reduced mass in the port. |
| [#110](https://github.com/lilalittle/asymmetric-tensor/issues/110) | Primary gamma test: ¹¹B (2α+t) and mirror ¹¹C bound states. In the 6.7–6.8 MeV region, the 7/2⁻ vs 1/2⁺ assignments are told apart by whether companions to 1/2⁻₁ (~4.6 MeV) or 5/2⁻₁ (~2.3 MeV) are present. Secondary: ¹⁰B 1⁺ vs 2⁺ by relative branch to 0⁺₁(T=1), with a double-escape coincidence trap (1021.80 vs 1022.00 keV). He supplies an exposure ledger and lists what is untouched upstream: ¹¹B, ¹¹C, ¹³N, ¹⁸F, ¹⁹F, ²⁰Ne…³⁹K excited states. | **Untouched upstream ≠ blind to us:** our ENSDF snapshot already holds 76 A = 11 gamma rows, and dossier `nuc-6-5` (¹¹C) exists. Neither has been used by any model, so label it "model-unseen, publicly evaluated", not blind. Its evaluated assignments are public, so the test is whether the model reproduces them, not an open assignment. Feeds `calc-gamma-pattern-design`, then `calc-b11-gamma`. |



===== CONTEXT FILE nuclear/gap-loop/README.md =====
# Gap loop: calculate the zoo, find gaps, fix, recalculate

The user's proposal (2026-12-07): compute everything we can for the card zoo, measure the gaps,
guess causes, make the smallest code fix that closes them, find the theory change that implies
that fix, then recalculate everything. Repeat. The rules below keep it from turning into curve
fitting.

## Rules

1. **Frozen split.** [`holdout.py`](holdout.py) puts about 20% of cards in the holdout, keyed on
   card ID. Its rule was committed before any loop fix. Fixes are chosen by looking at **dev**
   cards only. Look at the holdout only at a lap's end, once per lap, with the lap's fixes already
   committed. Earlier models (block-bond, cluster-rotor and others) saw residuals for every card,
   so the holdout guards against *future* tuning only. Post-2020 measurements and never-computed
   observables are a stronger test.
2. **Second observable.** A fix aimed at one observable (say masses) must be checked on another it
   wasn't aimed at (radii, separation energies, levels, moments). A fix that helps only its target
   is a fit.
3. **Baseline gap, not zero.** Report each gap beside a conventional model's gap on the same
   cards (liquid drop, the published tables in `cards/data/models/`). If the conventional model
   misses by just as much, the gap is a measurement or scope problem, not a theory clue.
4. **Price every fix.** Record how many free numbers each fix adds, and whether it touches the
   published theory, a gap-fill of ours, or only numerics (box size, mesh, basis). Numerical fixes
   come first and cost nothing. They aren't physics.
5. **Theory lift.** Before recalculating, write the code fix as a change to an equation, with its
   motivation from the continuum picture and its limits (low density, high density, A → 1). Label
   it ours. If the only motivation is "it closes the gap", record it as fitted.
6. **Ledger.** Each lap commits: gaps before (dev), the hypotheses, the fix, its price, gaps after
   (dev), then the holdout and second-observable scores in a separate later commit.

## The goal: prediction on unseen samples

The user's framing (2026-12-07): treat this like training a model, where theory and code changes
are the weights. The goal is predictive value on unseen samples, not a good-looking fit. In
model-training terms:

| Training | Here |
|---|---|
| training set | **dev** cards ([`holdout.py`](holdout.py) says dev and [`lockbox.py`](lockbox.py) does not list them) |
| validation set (once per lap) | **holdout**: random ~20%. Tests *interpolation* only. |
| test set, opened rarely | **lockbox**: 726 cards at the measured edges (2 most n-rich and 2 most p-rich measured nuclides per Z, plus all post-2020 cards). Tests *extrapolation*. Open at most once every three laps, and log every opening here. List sha256 prefix `60332998bfeaf87b` at commit time. |
| deployment | **forecasts**: committed, timestamped predictions for things not yet measured (nuclides beyond the edge, unplaced levels, gamma branches). Scored when someone measures them. This is the only fully unseen test. |
| weights | theory equations, gap-fill choices, code |
| parameter count / regularization | free numbers each fix adds; prefer the fix with the best validation gain per added number |
| leakage | a fix motivated by a holdout or lockbox card; a measured value used as an input |
| early stopping | stop a line of fixes when validation stops improving, even if dev still does |

The lockbox has the same limitation as the holdout: earlier models already showed residuals there.
It guards only future tuning.

### Lockbox openings

None yet.

## Prerequisite

The loop can only work on cards some calculator covers. Today that is the light nuclei, A ≤ 4
few-body results, the H- and He-like atoms and the failed chart-wide block-bond models. Coverage
of the rest comes from the anchor-core route
([`task-nuclear-calc-anchor-slater-replay`](../../.tasks/task-nuclear-calc-anchor-slater-replay.md)).
Lap 1 therefore uses existing gaps:

- ³H/³He too extended ([form factor](../theory/results/trinucleon-ff.md))
- M05's thresholds box-limited ([crossing](../theory/results/m05-crossing.md))
- block-bond binding and radii ([v2](../theory/results/block-bond-v2.md))
- odd-A moments ([moments](../theory/results/odd-block-moment.md))



===== CONTEXT FILE nuclear/decision-records/calculator-planning-gates.md =====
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



===== CONTEXT FILE nuclear/theory/results/cluster-rotor.md =====
# Machine #3 `cluster-rotor`: results

**Verdict: fails on both properties under the preregistered rule.** On held-out nuclei
(A ≥ 32), 3 of 11 B(E2) values are hit or near (rule: at least half), and the median |ln ratio|
is 1.02 against 0.56–0.71 for the three conventional β₂ tables (rule: beat at least two). No
held-out E(2⁺) is hit or near (0/16). The rigid α-cluster rotor does well only where cluster
physics is known to work: ⁸Be/¹²C energies (+17 %, −20 %), and ²⁰Ne/²⁴Mg/⁶⁸Se B(E2) (within
×1.5, beating every conventional table on ²⁰Ne and ²⁴Mg). Above ²⁴Mg the rigid-rotor energies
are 3–12× too low, and the FCC geometry makes shapes that have little to do with measured
deformation.

- Prereg: [cluster-rotor-prereg.md](cluster-rotor-prereg.md), commit **`59bfe55`**, made before
  any E2 data was read. Spec: [machines.md, row 3](../machines.md).
- Code: [`cluster_rotor.py`](../machines/cluster_rotor.py) (sha256 `365251548d52…`, unchanged
  since the prereg) and [`cluster_rotor_score.py`](../machines/cluster_rotor_score.py) (changed
  after the prereg; fixes are listed under "Deviations").
- Outputs: [`cluster-rotor.csv`](cluster-rotor.csv) (every nucleus × {raw, scaled}),
  [`cluster-rotor-metrics.json`](cluster-rotor-metrics.json), and
  `nuclear/cards/data/derived/cluster-rotor-{e2plus,be2,q0,beta2}.json` (primary variant only).
- Run: `python3 -B nuclear/theory/machines/cluster_rotor.py --score` (stdlib, about 0.1 s for all
  24 nuclei).
- **Commit note:** coordinator commit `995113f` swept my in-progress files into its own commit
  (`cluster_rotor*.py`, `cluster-rotor.csv`, `-metrics.json`, `derived/cluster-rotor-*.json`).
  The prereg `59bfe55` predates it, so preregistration order holds. Later changes to those
  files are ordinary diffs.

## What was computed

The machine takes the α-centre coordinates from machine #1 (FCC, 4.20 fm spacing, A29) and
treats each α as a point charge 2e and a point mass M_α. From these it builds the intrinsic
quadrupole tensor and the rigid inertia tensor, and solves the rigid asymmetric-rotor J = 2
problem. It keeps only the states that are symmetric under the rotations that permute the
(bosonic) α's. E(2⁺₁) is the lowest allowed J = 2 level, and B(E2↓) = ⟨T,Q⟩²/24π times the
Plebanski factor T₂² = 0.8325 (Σ̄ = 0.240, NG L1143, L1226). Details and frozen predictions are
in prereg §3–4.

**Measured data.** E(2⁺₁) and B(E2↓) come from in-repo ENSDF (`b_e2_wu` × 0.05940 A^(4/3)). Cross-check
against Pritychenko, Birch, Singh, Horoi, *Tables of E2 transition probabilities from the
first 2⁺ states in even–even nuclei*, ADNDT 107, 1 (2016), arXiv:1312.5975v8 (Table 3,
"Adopted"; TeX source fetched 2026-12-07, sha256 of the e-print `721cc0a8…`). For the 15 α-conjugate
nuclei where both sources give a value, ENSDF and Pritychenko agree within |Δln B| ≤ 0.08, except
⁵⁶Ni (ENSDF 73.8 vs 90.6 e²fm⁴, Δln = −0.21). Pritychenko fills no gap: it has no B(E2) where
ENSDF has none (⁶⁰Zn, ⁸⁰Zr…⁹²Pd), and ⁵²Fe is in ENSDF but not in Pritychenko. With
Pritychenko values, one primary grade changes: ²⁰Ne moves from near (r = +0.42) to hit
(r = +0.40, the threshold is ln 1.5 = 0.405). ⁸⁰Zr…⁹²Pd 2⁺ assignments are tentative `(2+)`.

## Results table

x = (E_pred − E_meas)/E_meas. r = ln(B_pred/B_meas), with B in e²fm⁴ (B(E2; 2⁺₁ → 0⁺)).
"Raw" is the primary variant (theory geometry, no measured input). "Scaled" multiplies the
coordinates by s = 0.794, a factor taken from charge radii (prereg §2). Conventional
r values use |β₂| → B(E2) in the Raman convention (R₀ = 1.2 A^(1/3)). "β=0" means the table
gives a spherical shape, so it predicts no E2 strength. The set column marks the error-model
split: calibration (cal) or held out (held).

| Nucleus | set | E(2⁺) raw | E(2⁺) meas | x raw | x scaled | B_obs raw | B meas | r raw | r scaled | r FRDM | r HFB-24 | r BSkG3 | grade B / E (primary) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| ⁸Be | cal | 3553 | 3030 | +0.17 | +0.86 | 20.6 |  |  |  |  |  |  | · / hit |
| ¹²C | cal | 3553 | 4440 | −0.20 | +0.27 | 20.6 | 7.6 | +1.00 | +0.08 |  |  |  | near / hit |
| ¹⁶O | cal | — | 6917 |  |  | — | 7.4 | absent | absent | −7.10 | β=0 | −0.83 | miss (absent) / miss (absent) |
| ²⁰Ne | cal | 846 | 1634 | −0.48 | −0.18 | 99.8 | 65.5 | +0.42 | −0.50 | −1.35 | −2.45 | −1.80 | near / near |
| ²⁴Mg | cal | 648 | 1369 | −0.53 | −0.25 | 119.4 | 86.6 | +0.32 | −0.60 | −0.87 | −1.77 | −0.88 | hit / miss |
| ²⁸Si | cal | 526 | 1779 | −0.70 | −0.53 | 0 | 66.7 | absent | absent | −0.25 | −0.63 | −0.63 | miss (absent) / miss |
| ³²S | held | 401 | 2231 | −0.82 | −0.71 | 147.5 | 59.7 | +0.90 | −0.02 | −0.69 | −0.79 | −0.79 | near / miss |
| ³⁶Ar | held | 432 | 1970 | −0.78 | −0.65 | 294.2 | 57.9 | +1.63 | +0.70 | +0.02 | −0.37 | −0.91 | miss / miss |
| ⁴⁰Ca | held | 289 | 3904 | −0.93 | −0.88 | 75.1 | 17.9 | +1.43 | +0.51 | β=0 | −2.73 | β=0 | miss / miss |
| ⁴⁴Ti | held | 256 | 1083 | −0.76 | −0.63 | 38.7 | 147.6 | −1.34 | −2.26 | β=0 | −3.14 | −1.75 | miss / miss |
| ⁴⁸Cr | held | 234 | 752 | −0.69 | −0.51 | 0 | 294.3 | absent | absent | −0.89 | −0.94 | −0.61 | miss (absent) / miss |
| ⁵²Fe | held | — | 849 |  |  | — | 163.7 | absent | absent | −1.33 | +0.32 | +0.25 | miss (absent) / miss (absent) |
| ⁵⁶Ni | held | 180 | 2701 | −0.93 | −0.89 | 284.4 | 73.8 | +1.35 | +0.43 | β=0 | +0.19 | +0.32 | miss / miss |
| ⁶⁰Zn | held | 161 | 1004 | −0.84 | −0.75 | 11.1 |  |  |  |  |  |  | · / miss |
| ⁶⁴Ge | held | 153 | 902 | −0.83 | −0.73 | 11.6 | 410.6 | −3.57 | −4.49 | −0.44 | −0.14 | −0.06 | miss / miss |
| ⁶⁸Se | held | 128 | 854 | −0.85 | −0.76 | 366.2 | 445.1 | −0.20 | −1.12 | −0.08 | +0.22 | +0.22 | hit / miss |
| ⁷²Kr | held | 128 | 710 | −0.82 | −0.71 | 367.5 | 1014.2 | −1.02 | −1.94 | +0.19 | −0.57 | −0.21 | near / miss |
| ⁷⁶Sr | held | — | 262 |  |  | — | 2294.7 | absent | absent | −0.26 | −1.29 | −0.12 | miss (absent) / miss (absent) |
| ⁸⁰Zr | held | 94 | 289 (2⁺)? | −0.67 | −0.48 | 669.8 |  |  |  |  |  |  | · / miss |
| ⁸⁴Mo | held | 84 | 444 (2⁺)? | −0.81 | −0.70 | 1827.5 |  |  |  |  |  |  | · / miss |
| ⁸⁸Ru | held | 76 | 616 (2⁺)? | −0.88 | −0.80 | 3387.1 |  |  |  |  |  |  | · / miss |
| ⁹²Pd | held | 71 | 874 (2⁺)? | −0.92 | −0.87 | 2610.0 |  |  |  |  |  |  | · / miss |
| ⁹⁶Cd | held | 67 |  |  |  | 2434.7 |  |  |  |  |  |  | · / · |
| ¹⁰⁰Sn | held | 63 |  |  |  | 901.7 |  |  |  |  |  |  | · / · |

Q₀, γ and β₂ per nucleus are in prereg §4 and in `cluster-rotor.csv`. NG's own ¹²C values, for
reference: 4272.5 keV (−3.7 %) and B_obs 7.73 e²fm⁴ from bare 9.29 (NG L1219–1226). The bare
value corresponds to a triangle side d = (4π·9.29)^¼ = 3.30 fm. The scaled side is
0.794 × 4.20 = 3.33 fm. So NG's own ¹²C geometry is about 0.79× the machine #1 spacing,
consistent with the radius defect.

### Summaries (all variants)

| Variant | B(E2): n, median abs(r), rms, mean r, absent | E(2⁺): n, median abs(x), mean x, absent |
|---|---|---|
| **raw + T₂, lowest state (primary)** | 11, **1.02**, 1.48, +0.09, 5 | 19, **0.81**, −0.70, 3 |
| raw bare, lowest | 11, 1.16, 1.51, +0.27, 5 | 19, 0.81, −0.70, 3 |
| raw + T₂, strongest-E2 state | 13, 1.00, 1.45, +0.23, 3 | 19, 0.81, −0.69, 3 |
| scaled + T₂, lowest | 11, 0.60, 1.70, −0.84, 5 | 19, 0.71, −0.52, 3 |
| scaled bare, lowest | 11, 0.70, 1.62, −0.65, 5 | 19, 0.71, −0.52, 3 |
| scaled + T₂, strongest | 13, 0.70, 1.59, −0.70, 3 | 19, 0.71, −0.51, 3 |
| FRDM2012 β₂ → B(E2) | 12, 0.56, 2.17, −1.09, 3 (β = 0) | no E(2⁺) in table |
| HFB-24 β₂ → B(E2) | 14, 0.71, 1.48, −1.01, 1 | no E(2⁺) in table |
| BSkG3 β₂ → B(E2) | 14, 0.62, 0.86, −0.56, 1 | no E(2⁺) in table |

Per-nucleus B(E2) wins for the primary variant against each conventional table: 5 of 15 against FRDM2012,
5 of 15 against HFB-24 (one tie, both absent: ¹⁶O), 5 of 15 against BSkG3. The wins are ²⁰Ne and ²⁴Mg against all three
tables, plus some of ⁴⁰Ca, ⁴⁴Ti and ⁵⁶Ni where a table predicts β = 0 or is worse.

**Earned error bars (primary, written to the derived JSON).** Calibration A ≤ 28 gives
q₆₈ |r| = 0.63 (3 nuclei: ¹²C, ²⁰Ne, ²⁴Mg) and q₆₈ |x| = 0.51 (5 nuclei). Held-out coverage is
1/11 for B(E2) and 0/16 for E(2⁺). These error bars are far too narrow off the calibration set,
so treat the derived values as unreliable beyond A = 28.

**Shape sign (secondary).** Measured Q_spec(2⁺₁) exists for ¹²C, ²⁰Ne, ²⁴Mg, ²⁸Si and ³²S.
Sign of Q₀ agrees for the cluster rotor in 4/5 cases (³²S is predicted oblate but is prolate). FRDM2012
agrees in 4/4 (it gives no value for ¹²C), HFB-24 in 2/4. The ¹²C oblate sign is automatic for any
3α triangle.

## Where it wins, where it loses

**Wins.**

- **⁸Be and ¹²C energies.** Within 20 % with zero inputs from E2 data. The dimer and the triangle have
  the same perpendicular moment of inertia, M_α d²/2, so both give 3553 keV.
- **sd-shell B(E2) from raw geometry.** ²⁰Ne +0.42 and ²⁴Mg +0.32 beat all three mean-field β₂
  tables, which underpredict light-nucleus collectivity by factors of 2–12 here. ⁶⁸Se (−0.20) is a hit.
- **The radius-scaled geometry** (not a prediction: it uses measured radii) brings B(E2) to a
  median |r| of 0.60, level with the conventional tables. ¹²C (+0.08) and ³²S (−0.02) are
  essentially exact.
- **Symmetry.** The boson-symmetry rule correctly says a tetrahedral ¹⁶O has no 2⁺ in its
  ground band: its rotor band is 0⁺, 3⁻, 4⁺. The measured ¹⁶O 2⁺₁ at 6.9 MeV is indeed not a
  ground-band rotor state.

**Losses.**

- **E(2⁺) above ²⁴Mg: every held-out nucleus misses, with a mean x of −0.70.** A rigid body of point α's
  4.2 fm apart has a moment of inertia several times the empirical one. Real nuclei rotate far
  less rigidly, because of pairing and superfluidity. Scaling only partly helps (mean x of −0.52).
- **Shapes from FCC central-shell growth are wrong for closed shells.** ⁴⁰Ca and ⁵⁶Ni come out
  deformed (r = +1.43, +1.35), but they are doubly magic. ⁵²Fe and ⁷⁶Sr come out cubic, with no 2⁺,
  but they are collective. ⁶⁴Ge comes out nearly spherical (Q₀ = −26 e fm²), but it is strongly
  collective (r = −3.57).
- **"Lowest allowed state" picks a dark state for oblate ²⁸Si and ⁴⁸Cr.** For a near-axial oblate rigid
  body the K = 2 doublet lies below K = 0, and K = 2 has no E2 strength to the ground state.
  The secondary "strongest-state" rule fixes ²⁸Si (+0.93 → near) but not its energy.
- **NG's own statement at L1351** sets the intrinsic quadrupole to zero (Q₂^int ≡ 0) for the anchors ¹²C, ¹⁶O,
  ²⁸Si, ⁴⁰Ca and ⁵⁶Ni. That contradicts NG's own non-zero ¹²C B(E2) (L1226) and measured ²⁸Si
  (66.7 e²fm⁴). We did not use it. Under that reading, every anchor would be "absent".

## Assumptions (new, A-CR-*) and which ones drive the error

| Id | Assumption | Effect on the error |
|---|---|---|
| A-CR-1 | Rigid α geometry exactly as machine #1 (FCC, d₀ = 4.20 fm, central-shell growth), no zero-point motion | **Dominant for B(E2) and shape.** Q₀ ∝ d², B ∝ d⁴: the radius defect alone is −0.92 in ln B (raw → scaled). The growth rule sets the shape (and the symmetry) above ²⁴Mg. |
| A-CR-2 | Each α is a point charge 2e (exact multipoles for a spherical α) | none at this order |
| A-CR-3 | Rigid point-α moment of inertia | **Dominant for E(2⁺).** It gives the mean x of −0.70, growing with A. |
| A-CR-4 | Rigid asymmetric-top Hamiltonian, no vibration or band mixing | It cannot describe vibrational 2⁺ states (¹⁶O, ⁴⁰Ca, ⁵⁶Ni). |
| A-CR-5 | Boson-symmetry selection; E(2⁺₁) = lowest allowed J = 2 state | Gives "absent" for ¹⁶O, ⁵²Fe and ⁷⁶Sr (symmetry) and for ²⁸Si and ⁴⁸Cr (dark K = 2). |
| A-CR-6 | Σ̄ = 0.240 for every nucleus (A13 option (a); option (b), the per-nucleus wake average, was not built because NG gives no averaging rule and the α interior has Σ ≈ 1.15, L1113) | Small: a uniform −0.18 in ln B. |
| A-CR-7 | β₂ = √(5π)Q₀/(3ZR₀²), R₀ = 1.2 A^(1/3) (Raman). This is the convention used to compare with the model tables, which use their own conventions (models README). | Labels only, plus a convention mismatch in the conventional comparison. |

The older assumptions inherited through the geometry are A1, A8, A11, A13, A27, A28 and A29.

## Deviations from the prereg (all in the scorer, none in the machine)

1. **B ≈ 0 handling.** The K = 2 doublets of ²⁸Si and ⁴⁸Cr give B ≈ 10⁻⁶ e²fm⁴, rounding noise from
   the 10⁻⁴ fm coordinates. The prereg tabulated these as 0.00 and called predicted zero
   "absent". The first scorer run treated them as real numbers (r ≈ −18). The fix treats
   B < 10⁻³ e²fm⁴ as zero.
2. **Win/loss counting.** "Both absent" (¹⁶O against HFB-24) was counted as a model win. It is now a tie.
   The scorer now also reports conventional absent counts.
3. Pritychenko was read only after the ENSDF scoring, as the prereg allowed. It filled no
   gaps. The PNG plot was not made, because matplotlib is not available in this environment.

## What would change the verdict

- **Moments of inertia from the theory's own dynamics**, not rigid bodies. NG's ¹²C energy is a
  pocket-kinetic plus box decomposition (L1219–1225), not ħ²/2I. Generalizing it needs Module 05 (A10).
- **A geometry with the right size.** This needs zero-point motion or overlapping α's in machine #1, so
  that d is about 3.3 fm, and that should come from the theory rather than from the radius scale used here.
- **A placement rule that knows shell closures.** ⁴⁰Ca and ⁵⁶Ni should come out as compact,
  high-symmetry shapes; ⁵²Fe, ⁶⁴Ge and ⁷⁶Sr should come out deformed.



===== CONTEXT FILE nuclear/cards/data/ensdf/README.md =====
# ENSDF nuclear-structure data (via IAEA LiveChart API)

Evaluated nuclear-structure data (ENSDF adopted levels, γ transitions,
ground-state moments and abundances) for every nuclide served by the IAEA
LiveChart, in tidy CSVs. The format follows the [card schema](../../schema.md).
Fetched 2026-12-07 (UTC).

## Source

- API: `https://nds.iaea.org/relnsd/v1/data?fields=<group>&nuclides=<A><el>`, documented in the
  [LiveChart API guide](https://www-nds.iaea.org/relnsd/vcharthtml/api_v0_guide.html).
- Contents according to the guide: ENSDF (the guide says "April 2022 snapshot"); moments from N.J. Stone's IAEA
  tables INDC(NDS)-0794, -0816 (μ) and -0833 (Q); radii from Angeli & Marinova 2013; masses
  from AME2020; half-life seconds and some ground-state fields from NUBASE2020.
- **Edition.** The API does not give one ENSDF edition. The per-nuclide
  `ENSDF_publication_cut-off` dates run from 1990 to 2026, so the data is newer than the "April 2022 snapshot" the guide names.
  Every row keeps `ensdf_cutoff` and `ensdf_authors`. `extraction_date` (as reported by the
  API) is 2026-12-07 for every row.
- `nuclides=all` is accepted only for `ground_states`. For `levels` and `gammas` it silently returns
  the ground-states table, so levels and gammas were fetched one nuclide at a time (6 772
  requests, at most 6 concurrent, with retry).
- **The bulk `ground_states&nuclides=all` table is a different, partly wrong table**, not a
  bulk form of the per-nuclide data (see [the bulk ground-states investigation](../../weird/livechart-bulk-ground-states.md)):
  - for 460 nuclides it carries an older ENSDF cut-off than the per-nuclide `levels` rows, and 76 of
    them have a different Jπ (`bulk_vs_levels_gs.csv`);
  - it has decay modes that ENSDF does not (²²⁹Ra `A 100`);
  - it puts excited-level moments on ground states.

  `parse.py` uses it only as the nuclide index and for abundances, which the `levels`
  group lacks. The bulk abundances are used only where they equal NUBASE2020, which all 288 do;
  those rows carry flags `livechart_bulk_table;equals_nubase2020`. Ground-state Jπ, half-life and moments
  all come from the per-nuclide `levels` L0 row. The guide's return codes, sent as a bare number instead of CSV:
  `0` = valid request with no data, `1`–`5` = request errors, `6` = unknown error.
  Responses with code `0` are cached as `raw/<field>/*.invalid`. A code-`6` response (³⁸Ar gammas, transient) was
  re-fetched successfully.
- `decay_rads` (radiation from decays, by daughter) was **not** fetched. It needs one request per
  nuclide × radiation type and is not needed for the card properties here.

## Reproduce

```sh
python3 -I scripts/fetch.py          # idempotent; fills raw/ and raw/fetch_log.jsonl
python3 -I scripts/parse.py          # writes every CSV below (reads ../../build/raw/nubase_4.mas20.txt)
python3 -I scripts/crosscheck.py     # writes crosscheck_nubase.csv
gzip -n -9 -c levels.csv > levels.csv.gz; gzip -n -9 -c gammas.csv > gammas.csv.gz
```

`parse.py` also reads [`livechart-branch-audit.csv`](../../weird/livechart-branch-audit.csv) for the
`livechart_operator_lost` flags. `levels.csv` and `gammas.csv` are git-ignored; the tracked copies are the
`.gz` files.

`raw/` is git-ignored, following the same convention as `build/raw/`. `manifest.csv` lists every cached file
with its URL, fetch time (UTC), HTTP status, size and sha256, so the cache can be rebuilt and
verified.

## Files

| file | rows | content |
|---|---:|---|
| `properties_long.csv` | 11 739 | shared long format (schema §3), **the only file the merger ingests** |
| `levels.csv(.gz)` | 194 983 | one row per ENSDF adopted level (ground state = `level_idx` 0) |
| `gammas.csv(.gz)` | 299 105 | one row per γ transition between adopted levels |
| `moments.csv` | 3 916 | μ and Q for ground states and excited levels, plus an audit of the API's ground-state moment table |
| `abundances.csv` | 288 | natural isotopic abundance |
| `nubase_level_map.csv` | 2 099 | NUBASE2020 non-ground states (not IAS) matched to ENSDF levels by energy |
| `not_in_nubase.csv` | 29 | LiveChart ground states that have no NUBASE2020 entry (see below) |
| `bulk_vs_levels_gs.csv` | 460 | ground states where the bulk table's ENSDF cut-off or Jπ differs from the per-nuclide L0 row (audit only) |
| `crosscheck_nubase.csv` | 567 | ground-state Jπ disagreements with NUBASE2020 (audit only) |
| `parse_errors.csv` | 372 | values that did not parse or are physically impossible; these are left out of `properties_long.csv` |
| `manifest.csv` | 6 773 | raw cache manifest |
| `sources.csv` | 1 | `iaea-livechart-ensdf` (schema §6) |

Coverage: 3 386 ground states. 3 384 nuclides have levels; ²³⁰Rn and ²⁵¹U have none (API code 0).
2 288 nuclides have γ transitions and 1 098 have none.

### Card ids

`nuc-Z-N` for ground states and `nuc-Z-N-L<k>` for excited levels, where `k` = the API's `idx`. The
API's idx is the ENSDF energy ordering, with 0 = ground state. `gammas.csv` links start and end
levels by these ids.

### properties_long.csv

Properties: `spin_parity`, `magnetic_moment` (mu_N), `quadrupole_moment` (b),
`natural_abundance` (%), `ensdf_level_count` (1, counts the ground state too),
`ensdf_max_level_energy` (keV; highest level with an absolute energy), and `same_state_as` (on
`nuc-Z-N-m<i>` cards, value = the matching `nuc-Z-N-L<k>`). The file has ground-state
properties only, plus the `same_state_as` links. Excited-level data stays in `levels.csv`, `moments.csv` and `gammas.csv`.

`source_id` is always `iaea-livechart-ensdf`. `note_id` is always `ensdf-livechart`; that note does not exist in `notes/` yet.

**Labels.** The API has no field that says whether a value is an evaluated experimental value or an evaluator assumption.
For example, ENSDF writes `0+` for even-even nuclides nobody has observed. So the parser uses NUBASE2020 as a guard:

- the card is not in NUBASE2020 → every row on it is `conventional`, flag `not_in_nubase`;
- NUBASE2020 gives no discovery year (the nucleus has not been observed) → `spin_parity` is `conventional`, flag
  `not_observed_nubase2020` (10 rows);
- NUBASE2020 marks the ground-state Jπ with `#` (from systematics) → `spin_parity` is `conventional`, flag
  `nubase_jp_systematics` (240 rows);
- otherwise the label is `measured`. Moments (Stone's tables are experimental) and abundances stay `measured`.

### levels.csv

| column | meaning |
|---|---|
| `energy_keV`, `energy_unc_keV` | excitation energy and its 1σ (absolute keV, as served) |
| `energy_shift`, `energy_offset_keV`, `ripl_shift_keV` | for levels at "X+E" (unknown offset X): `energy_keV` is **blank**, the shift letter and E are kept, and RIPL's suggested X is given separately (never added). 16 634 levels are on an unknown offset; 4 214 of them have a RIPL value. |
| `jp`, `jp_order`, `jp_flags` | Jπ verbatim from the API (it prints ENSDF's commas as spaces: `(5+ 6+ 7+)`). Flags: `tentative` (any parentheses), `jp_multiple`, `jp_range` (`TO`), `jp_lower_limit`/`jp_upper_limit` (`GE`/`LE`), `jp_bracketed` (`[...]`), `parity_only`, `jp_no_spin`. |
| `half_life_s`, `half_life_unc_s` | half-life in seconds, converted here from the raw value and unit. The ENSDF compact uncertainty (digits refer to the last printed digits) is made absolute. Year = 365.2422 d (the same year as the API and NUBASE). Asymmetric uncertainties: the larger side goes in `half_life_unc_s`, and `unc_plus=`/`unc_minus=` go in the flags. |
| `half_life_bound_s` | for `GT/GE/LT/LE` limits the bound goes **here only**. `half_life_s` stays blank, with flag `lower_limit`/`upper_limit` (+`inclusive` for GE/LE). A width limit is the opposite bound on T½. |
| `width_keV`, `width_unc_keV` | when ENSDF quotes a width Γ (eV/keV/MeV) instead of T½. T½ = ħ ln2/Γ with ħ = 6.582119569e-16 eV s, flag `from_width`. The T½ uncertainty from a symmetric width uncertainty is first order (`unc_first_order`). |
| `half_life_raw` | operator, value, unit and compact uncertainty exactly as served |
| `half_life_flags` | also `approx` (AP: value kept), `stable`, `raw_unit=`, `unparsed` |
| `decay_modes` | up to three modes as `MODE=%(unc)`. **The API has no operator column for branches**, so ENSDF `LE`, `LT`, `GT`, `>0` and `AP` are served as bare numbers (`>0` becomes `0`). See [the dropped-branch-operators investigation](../../weird/livechart-dropped-branch-operators.md). Do not use these as values, and never sum them. |
| `decay_flags` | `no_branch_operator_in_api` on every row with branches. On L0 rows listed in `livechart-branch-audit.csv` (408 nuclides), also `livechart_operator_lost` and `audit=<detail>` (with `;` written as `|`). No branch value enters `properties_long.csv`; the deck takes branches from NUBASE2020. |
| `isospin`, `magnetic_moment_*`, `quadrupole_moment_*`, `ensdf_*` | as served |

All our half-life conversions agree with the API's own `half_life_sec` to better than 1e-6. The symmetric uncertainties agree to 2 %; `parse.py` flags and logs any disagreement, and none occurred.

### gammas.csv

Transition energy and its uncertainty (keV); `relative_intensity` (relative to the strongest γ from the same start level =
100, as in ENSDF adopted gammas); multipolarity (verbatim, flags `tentative_multipolarity` for
`(...)` and `assumed_multipolarity` for `[...]`); mixing ratio; B(Eλ)/B(Mλ) in Weisskopf units;
total conversion coefficient. Start and end level energies and Jπ are repeated for convenience.
**Caveats:** the API serves no uncertainties for B(…) values (the columns are always blank, so they are
dropped). The gammas group has **no operator columns**, so a limit in ENSDF (e.g. an intensity `<2`)
cannot be told apart from a value here. Treat single gamma values with that in mind. 936
transitions have no end level.

### moments.csv

**API defect: do not use the `ground_states` table's moments.** For about 410 nuclides the
API's `ground_states` group gives a ground-state μ or Q that belongs to an excited state. For example, the ¹²C gs (0⁺)
gets Q = 0.06 b, which is the 2⁺₁ value. ⁵⁶Fe gs (0⁺) gets the 847 keV 2⁺ level's μ = 1.02 and Q = −0.23 b. ¹⁸⁰Ta gs (1⁺) gets
Q = 4.8 b, which is the 9⁻ isomer's value. The `levels` group's L0 row does not have this problem. So:

- Ground-state moments in `properties_long.csv` come **only** from the `levels` group's L0 row
  (931 μ, 593 Q), and only when the stated Jπ allows them.
- `moments.csv` has every `levels`-group moment (`api_table=levels`, `status=adopted_level`), plus
  every `ground_states`-group value that differs from L0 (`api_table=ground_states`), with
  `status` one of:
  - `gs_table_value_of_L<k>` (412): the value equals excited level k's moment;
  - `gs_table_differs_from_levels_L0` (154): both are ground-state values, probably from two
    compilations (e.g. ⁴⁷Ti μ −0.78814 vs −0.7865). The L0 (ENSDF adopted) value is the one used;
  - `gs_table_only` (4): there is no L0 value and no excited match (e.g. ¹⁸⁰Ta μ = 4.814, probably the isomer's).
    These are not used.
- `;forbidden_by_jp` is added when the moment is impossible for every J in the stated Jπ
  (μ needs J ≥ ½, Q needs J ≥ 1; not judged for limits or ranges). Such values are excluded from
  `properties_long.csv` and logged in `parse_errors.csv`. In the `levels` group this happens
  only 5 times (⁷³Ga gs Q with Jπ 1/2⁻; ¹⁵⁴Tb gs μ with Jπ 0; ¹⁹⁶Ir gs μ with Jπ (0⁻); two excited levels).
- The API gives **no reference for each value**. The tables it cites (Stone, INDC(NDS)-0794/0816/0833) hold
  the references. Q is spectroscopic, in barn; μ is in nuclear magnetons. Signs are as served.

### nubase_level_map.csv

For each NUBASE2020 state with index 1–7, the ENSDF level of the same nuclide closest in energy, with
tolerance max(0.5 keV, 3σ combined, 1e-4·E). `match` values:

- `unique` (1 343): one level inside the tolerance. Only these produce `same_state_as` rows.
- `ambiguous` (225): more than one level inside the tolerance.
- `nearest_only` (99): no level inside the tolerance; the nearest is listed.
- `nubase_energy_estimated_or_missing` (318).
- `no_absolute_ensdf_levels` (114): the ENSDF levels are all on an unknown offset.

When energies tie, the match prefers a level with a half-life. The match uses energy only and does not check Jπ;
`nubase_jp`/`ensdf_jp` are side by side for review.

## Nuclides in LiveChart but not in NUBASE2020

These 29 ground states have ENSDF datasets but no NUBASE2020 entry. Most are bare
placeholders: ENSDF mass-chain stubs, some with an assumed `0+`. A few (⁴n, ¹⁸Mg, ¹⁴⁹Lu, ²⁰⁷Th, ²¹⁴U) carry
half-lives or widths and were probably reported after NUBASE2020. All of their rows in
`properties_long.csv` are `conventional` + `not_in_nubase`. Their levels are still in `levels.csv`.

| card | nuclide | Jπ | half-life (raw) | ENSDF cut-off |
|---|---|---|---|---|
| `nuc-0-4` | 4-n | 0+ | 1.75 MeV 37 | 25-Sept-2023 |
| `nuc-0-6` | 6-n | — | — | 15-March-2017 |
| `nuc-12-6` | 18-Mg | 0+ | 0.12 MeV 10 | 2-Feb-2022 |
| `nuc-35-66` | 101-Br | — | — | 31-JAN-2021 |
| `nuc-36-66` | 102-Kr | 0+ | — | 31-JAN-2021 |
| `nuc-37-68` | 105-Rb | — | — | 31-JAN-2021 |
| `nuc-37-69` | 106-Rb | — | — | 31-JAN-2021 |
| `nuc-38-70` | 108-Sr | 0+ | — | 31-JAN-2021 |
| `nuc-39-71` | 110-Y | — | — | 31-JAN-2021 |
| `nuc-39-72` | 111-Y | — | — | 31-JAN-2021 |
| `nuc-40-74` | 114-Zr | 0+ | — | 31-JAN-2021 |
| `nuc-41-76` | 117-Nb | — | — | 31-JAN-2021 |
| `nuc-71-78` | 149-Lu | (11/2-) | 0.45 us +17-10 | 23-Aug-2022 |
| `nuc-72-79` | 151-Hf | — | — | 3-JAN-2020 |
| `nuc-90-117` | 207-Th | — | 10 ms +46-5 | 31-AUG-2022 |
| `nuc-92-122` | 214-U | 0+ | 0.52 ms +95-21 | 1-May-2021 |
| `nuc-92-152` | 244-U | 0+ | — | 31-Aug-2017 |
| `nuc-92-153` | 245-U | — | — | 14-Feb-2023 |
| `nuc-92-154` | 246-U | 0+ | — | 31-Jul-2022 |
| `nuc-92-155` | 247-U | — | — | 23-Jun-2015 |
| `nuc-92-156` | 248-U | 0+ | — | 30-Jun-2024 |
| `nuc-92-157` | 249-U | — | — | 12-Oct-2023 |
| `nuc-92-158` | 250-U | 0+ | — | 23-Jun-2015 |
| `nuc-92-159` | 251-U | — | — | — (no per-nuclide data) |
| `nuc-92-161` | 253-U | — | — | 23-Jun-2015 |
| `nuc-92-162` | 254-U | 0+ | — | 31-Jan-2019 |
| `nuc-92-163` | 255-U | — | — | 23-Jun-2015 |
| `nuc-98-138` | 236-Cf | — | — | 1-Apr-2022 |
| `nuc-116-178` | 294-Lv | 0+ | — | 31-Jan-2019 |

## Other caveats

- ENSDF systematics markers (`#`) never appear in the API's Jπ or level fields. If the evaluator
  used systematics, the API does not show it (see Labels above for the NUBASE guard on ground states).
- Ground-state Jπ differs from NUBASE2020 for 567 of 2 816 nuclides (`crosscheck_nubase.csv`). Most
  differences are tentative in one source and firm in the other, or come from evaluation dates. All 288 abundances match
  NUBASE2020 exactly.
- `parse_errors.csv`: 357 impossible moments (see moments.csv above), four `?` half-lives, two values with no unit (¹³Be gs `0.43 20`, ¹⁷⁵Tm gs
  `15.2 5`), five asymmetric width uncertainties whose lower side reaches zero width (T½ kept,
  uncertainty dropped), and two uncertainties with no value.
- New flag tokens used here, for adding to schema §3: `not_in_nubase`, `not_observed_nubase2020`,
  `nubase_jp_systematics`, `jp_multiple`, `jp_range`, `jp_lower_limit`, `jp_upper_limit`,
  `jp_bracketed`, `parity_only`, `jp_no_spin`, `includes_ground_state`,
  `levels_with_unknown_offset=n`, `delta_keV=x`.
- The moment audit only catches misplaced values that equal another level's value or break the Jπ rule.
  Spot checks are recommended before quoting a single excited-level moment.



===== PLAN A (astra-A) =====
**Objection ledger**

- **Numerical near-tie — conceded.** A 2.1% change in the branch ratio can reverse the advantage over equal \(B(M1)\). Keep the physical tolerances; require the *decision* to survive numerical refinements and experimental uncertainty.
- **Wrong transition vector — confirmed.** [M04](repos/asymmetric-tensor/Nuclear%20Geometry/trefoil_04_part2_quantum_gcm_z3_to_z7.py) clamps the requested root at L622 and independently takes `vcs[:,0]` at L946. Remove both behaviors; test an excited-to-ground transition within one \(J^\pi\) sector.
- **Breakup threshold — conceded.** The global box eigenvalue selection (L1381–85) and Gordon factor (L1581–85) need not separate into fragment contributions. Test the asymptote, not just isolated fragment energies.
- **Cascade summing — conceded as an audit requirement, not an established bias.** A proton gate does not prevent summing into the reference peak.
- **Absolute normalization and M2 — adopted.** Report the unscaled width; compute or bound M2, including transitions for which it is the leading multipole.

**Decision: authorize a two-person-hour source audit only. Keep the dataset paused.** Choose \(^{10}\mathrm B(d,p_3)^{11}\mathrm B^*(3/2^-_2)\). The measured 5.02-MeV excitation identifies the experimental gate; it must not select or shift a calculated root. This is one publicly evaluated, model-unseen parent with one independent measured branch ratio, not a blind spectrum.

**Basis for the decision.** The requested `python3 nuclear/theory/gamma_lines.py Li --mass 7` and arithmetic command were denied shell permission; the cached Li row confirms 477.595 keV. The [A=7 replay](nuclear/theory/results/gamma-a7-replay.md) traces calculated Li/Be photons of 454.646/430.514 keV versus comparison literals 477.6/429.1. The mirror shift is 24.132 versus 48.525 keV. The two \(B(M1)\) values, 4.8745/3.6283 \(\mu_N^2\), are cluster formulas, not eigenvector contractions; the Li lifetime uses the measured energy. Frequency supplies no further test.

**Audit deliverable.** [Kelley and Sheu, adopted \(^{11}\)B, cutoff 1-Jan-2011](https://www.nndc.bnl.gov/nudat3/getdataset.jsp?nucleus=11B&unc=nds), assign M1+E2 primaries of 2895.30 and 5018.98 keV to \(1/2^-_1\) and ground, with intensities 14.4(6) and 85.6(6). These energies derive from recoil-corrected level differences. [Reaction 27](https://nucldata.tunl.duke.edu/nucldata/HTML/A=11/11B_2012.shtml#27) documents proton-group population, not a complete \(p_3\)-gated photon search. Archive original experimental placements independent of the proposed calculation, limits with operators and denominators, gate purity, efficiency, angular corrections, resolution and sensitivity across the fixed window. The 2895.30 + 2124.473 cascade sums within 0.793 keV of the direct ground-state photon: require a geometry-specific correction, bound, or independent unbiased ratio. Another preparation can corroborate branching, not establish this gate’s completeness. The [catalogue](nuclear/cards/data/ensdf/README.md) loses inequality operators. Without two quantitative placements and coverage to the floor, stop: **two assigned branches; extras not testable.** No replacement parent.

**Calculations conditional on audit success.** Comparator: unscaled Cohen–Kurath potential interaction, KSHELL [`ckpot.snt`, blob `bcd04f312f6e7adf158b85b849e50a7e3562af49`](https://api.github.com/repos/GaffaSnobb/kshell/git/blobs/bcd04f312f6e7adf158b85b849e50a7e3562af49), full \(0p\) space outside \(^{4}\)He, free nucleon \(g\)'s, E2 charges \(1.5e,0.5e\), \(\hbar\omega=41A^{-1/3}\) MeV. Flag possible historical fit overlap and absent positive parity.

Candidate: **our extension**, not an existing M04 branching calculator. Freeze `01ada1f` full-\(K\), parity-projected \(2\alpha+t\), `hc3 + vl + dtb + dgh`, C3 on, radial-only box, rotational-only Gordon term, LS once. Order both alphas first; mask two nucleons per species per alpha; zero box term for isolated \(A\le4\). Ledger inherited widths, bank and empirical nucleon constants; upstream attributes \(G_S,C_{FB}\) calibration to A=2. No A=11 fit. Before timing, commit collinear/triangular coordinates, spinors, widths, quadratures, norm cuts and refinements. Generate both parities through \(7/2\); require correct ground identity and take the second \(3/2^-\) strictly by ordinal.

For \(\alpha+{}^7\)Li and each potentially lower channel compare the separated parent-channel kernel to isolated fragment energies, subtracting relative localization kinetic energy and interfragment Coulomb explicitly. Double separation until the corrected residual stabilizes; include its magnitude, separation drift and fragment/parent refinement shifts against the binding margin. Unchecked channel or nonpositive worst-case margin: **binding unresolved; no bound-pattern score**.

Use calculated \(E_\gamma=\Delta E(1-\Delta E/2M_ic^2)\), model mass for candidate, \(11u\) for CK recoil. Contract intrinsic proton E1/E2 and free intrinsic orbital/spin M1 with the candidate states; compute or bound M2 and omitted higher multipoles below decision sensitivity. Sum angle-integrated multipole widths with \(E_\gamma^{2L+1}|\langle f\|T_L\|i\rangle|^2/(2J_i+1)\) and standard electromagnetic factors; record signed mixing ratios. Compare summed absolute photon width with 1.97(7) eV as a diagnostic, accounting for conversion and internal pair emission before interpreting a total-width residual. No E0 photon, escape peak or cascade-sum credit; no cross-parent peak heights without populations, feeding, alignment and detector response.

**Implementation and budget gates.** Operators consume indexed norm-normalized vectors directly from the energy solve; missing root fails. In a two-root same-\(J^\pi\) fixture with \(N=I\), diagonal ordered \(H\), and transition matrix \(\left(\begin{smallmatrix}1&3\\3&2\end{smallmatrix}\right)\), require contracted magnitude 3, not 1 or 2. Include \(2J+1\) in normalized projectors; check cross-\(J\) reduced strength against magnetic-substate summation to \(10^{-5}\) relative, matched axial A=7 spacings to 1 keV, and alpha exchange on an asymmetric triangle to 1 eV and \(10^{-5}\) relative in nonzero widths. Price all sectors, asymptotes, transition tiles, validations and refinements with a 15-minute cake pilot at actual concurrency. Allow ≥1.5× sampled kernel cost plus overhead; cap at one engineer-day, four cake wall-hours including pilot, four workers and 8 GiB aggregate. Unknown or excessive cost stops production.

**Fixed score.** Direct rest-frame photons, 0.25–6.00 MeV inclusive, ≥5% of that parent’s strongest direct photon on each list. Match firm daughter \(J^\pi\) and ordinal one-to-one within 150 keV; maximize count then minimize total absolute energy error, no offsets. Unmatched detectable predictions are FP; unmatched eligible observations FN. Freeze symmetric resolution masks before scoring; unresolved or unplaced lines earn no individual credit. Limits are inequalities, not detections; a prediction allowed by a limit above the floor is undecidable. Withhold verdict if censoring changes it.

Pass requires zero FP/FN, compatible firm multipolarities and ratios to the ground branch within ×2. Rank by FP+FN then summed absolute energy and log-ratio errors normalized by 150 keV and \(\ln2\). Separately compare branching error against CK and equal-\(B(M1)\) controls using each model’s own roots and energies, all other strengths zero. Test packet, angle and norm-cut refinements separately and jointly. Drift >30 keV or >20% in ratio stops scoring. Even below these ceilings require unchanged roster, matches, pass and strict advantage throughout refinements and the audited joint 95% experimental uncertainty range; otherwise **indistinguishable**.

**Forecast only after a robust combined win over CK and a branching win over CK and the phase-space controls.** Ask Binyamin which still-uncertain placement has two viable schemes and an achievable discriminating coincidence gate—not the evaluated A=11 doublet. Before new data, timestamp the preferred placement, primary and companion energies (calculated centers ±150 keV), multipolarities and companion floor (half predicted ratio). Incompatible placement, multipolarity, out-of-interval energy or corrected 95% upper limit below the floor refutes it. Without such a case, report only the exposed benchmark.

VERDICT: REVISED


===== PLAN B (astra-B) =====
**Objection ledger**

1. **Sensitivity — conceded.** The triton gate establishes two branches, not completeness at 1%. A 575-keV photon at 3% of the ground-state line is neither detected nor excluded. Keep the floor; with present evidence, do not time the calculation.
2. **Superiority — conceded.** Compare both models against the *same* correlated experimental interval, including numerical variation. An energy win cannot earn branching credit.
3. **Binding — conceded.** Refine both breakup coordinates and the fragment bases outward. Test the asymptote of the actual box-corrected Hamiltonian; a stable discrete eigenvalue alone does not establish a bound emitter.
4. **Cost — conceded.** Price the enlarged basis and ordered transition kernels. Measure peak memory for the actual operator implementation, not an unrepresentative orientation slice.

**Decision: authorize a half-day source audit only.** Keep the dataset paused. Select \(^{7}\mathrm{Li}(^{7}\mathrm{Li},t)^{11}\mathrm B^*\), tagging the 5.02-MeV parent experimentally by triton kinematics. In both calculations select the **second \(3/2^-\) eigenstate**, never the root nearest 5.02 MeV. The assignments are public and model-unseen for M04, not blind.

**What M04 already demonstrates.** The requested Li CLI was permission-denied; the [raw Li row](nuclear/cards/data/ensdf/raw/gammas/003-004_7li.csv) confirms 477.595 keV. In the [A=7 replay](nuclear/theory/results/gamma-a7-replay.md), M04 `01ada1f` independently diagonalizes Li and Be, yielding recoil-corrected 454.646 and 430.514 keV; 477.6 and 429.1 are comparison literals. The mirror shift has the right sign but is 24.132 versus 48.525 keV. Neither strength is a computed transition matrix element: separate cluster \(g\)-factors in \((g_s-g_l)^2/(2\pi)\) give 4.875 and 3.628 \(\mu_N^2\); the Li lifetime uses measured energy. Frequency adds no test. The [rotor](nuclear/theory/results/cluster-rotor.md) missed 16/16 held-out energies.

**Evidence gate.** [1968AJ02, reaction 8](https://nucldata.tunl.duke.edu/nucldata/HTML/A=11/11B_1968.shtml#8) explicitly attributes ground, 2.12- and 4.44-MeV daughter branches of \(85(5)\%,15(5)\%,<5\%\) to the triton–γ experiment of [Carlson and Norbeck (1963)](https://doi.org/10.1103/PhysRev.131.1204). The last limit is about 5.9% of ground at central normalization. Audit that acquisition and successors for parent isolation, feeding, efficiency, background, resolution, angular and Doppler corrections, and a documented 95% exclusion sensitivity of **1% of the strongest direct photon throughout [0.30, 6.00] MeV**. Another preparation can establish intrinsic ratios, not this gate’s sensitivity. Trace [2012KE01, Table 11.19](https://nucldata.tunl.duke.edu/nucldata/HTML/A=11/11_19_2012.ps) to 1982MI08 for the precise branches; verify original limit operators and mixing-sign convention before response correction. No stronger same-preparation search is established here. If the audit fails: **two confirmed branches, completeness unresolved; stop before timing.**

**Conditional calculation.**

- Our extension of `01ada1f`: antisymmetrized \(2\alpha+t\), `run_full_k_cov`, `use_ie4=False, need_c3=True, include_tan=False`; \(H=hc3+\Delta T_{\rm box}+V_{LS}\), `sig_a0` from L1764–66, `nc_box` twice the α count. Record the bank, upstream’s claimed A=2 calibration of \(G_S,C_{FB}\), widths, basis and new operators; no A=11 energy, strength, threshold or fitted scale enters. Project both parities, \(J=1/2,\ldots,7/2\) in unit steps, covering all rank-one/two daughters. Require correct ground state in this space. Export indexed eigenpairs once; no index clamp or L944–951 root-zero substitution.
- Start with α separation and triton–pair distance each \(\{2,4\}\) fm, angle \(\{45,90\}^\circ\), α width 1.43 fm, first pushed triton mode with spin along \(z\). Add four α-separation midpoints at 3 fm. Add four outer packets: for each \(t+(\alpha\alpha)\) and \(\alpha+(\alpha t)\) partition hold pair spacing at 3 fm, spectator at 6 then 8 fm perpendicular to the pair. Extend both binary fragment meshes from \(\{2,4\}\) to \(\{2,3,4,6,8\}\) fm. Compare to the lowest computed \(\alpha+{}^7\mathrm{Li},t+{}^8\mathrm{Be},2\alpha+t\) thresholds. On separated product packets at 16 and 24 fm check composite minus corresponding fragment energies, subtracting relative packet kinetic energy and interfragment Coulomb in the same CM convention; require residuals below 25 keV in each partition, including three separated clusters. This matters because L1363–85,1410–12 use a global mass and orbital ranking. Require positive binding margin exceeding summed parent and threshold refinement shifts plus asymptote residual. Otherwise report only a truncated-basis root.
- Contract those eigenvectors with intrinsic one-body bare-proton E1/E2 and free-nucleon orbital/spin M1/M2. Test \(C^\dagger NC=I\) to \(10^{-8}\), distinct-root indexing, analytic nonzero M1 and reciprocal spin-weighted strengths to 1%. Conventional comparator: full \(0p\) on \(^{4}\)He, unchanged [CK potential interaction, verified blob](https://api.github.com/repos/GaffaSnobb/kshell/git/blobs/bcd04f312f6e7adf158b85b849e50a7e3562af49), Cohen–Kurath (1965); E2 charges \((1.5,0.5)e\), \(\hbar\omega=41A^{-1/3}\) MeV, M1 \(g_l=(1,0),g_s=(5.586,-3.826)\). Disclose historical fitting and absent positive parity.
- Use computed \(E_\gamma=\Delta E(1-\Delta E/2M_ic^2)\), model mass or \(11u\) for CK. Sum angle-integrated partial photon widths with their respective multipole constants and \(E_\gamma^{2L+1}B(XL)\); report signed mixing amplitudes separately. Higher ranks omitted. Conversion and pair emission are not photons and cancel from same-parent photon ratios. No cascade sum, E0 photon, open-channel spacing or cross-parent peak heights without populations and response.

**Cost gate.** On cake, one thread, Euler grids `(6,4)` and `(12,8)`, 16 parent packets imply 9,792 triangular Hamiltonian batches and up to 18,432 ordered batches per operator sweep (72 orientations/batch). Add fragments, asymptotes, projections, tests and solves before authorizing timing. Tile L977-style operator calls; verify against an untiled small case to \(10^{-8}\) relative norm. Pilot actual end-to-end kernels and peak RSS for ≤15 minutes. Stop if any cost unknown or projected total exceeds two developer-days, two cake wall-hours including pilot, or 8 GiB. Budget failure is not spectroscopy failure.

**Score once, after committing rules, inputs and predictions.** Within the fixed window include direct photons ≥1% of that parent’s strongest direct line. Match placements one-to-one by daughter \(J^\pi\)/ordinal within 100 keV, maximizing count then minimizing total absolute residual. Count each missing or extra detectable line once. Group instrumentally unresolved lines using measured response, summed strength and centroid; if a required placement is obscured, no verdict. Unplaced lines earn no matches or exclusions; limits constrain, never count as detections. Stop for compromised completeness.

Require zero roster errors and every independent ratio to ground within a factor two. Compare maximum energy error and maximum absolute log-ratio error separately. [Adopted rows](nuclear/cards/data/ensdf/raw/gammas/005-006_11b.csv) give \(14.4/85.6=0.1682\); under two-branch normalization, varying one fraction by ±2 quoted standard errors and taking its complement gives **[0.1521, 0.1848]**, not two independent intensity draws. Use the joint source uncertainty region including systematics; if unavailable use a conservative enclosing region. Require no worse roster or energy error than CK and **strictly lower ratio error than both CK and equal-\(B(M1)\) phase space** (all M1-allowed lower roots on each model’s own spectrum) throughout the common experimental region and numerical envelopes. Otherwise report indistinguishable or worse. Report unfitted photon width versus 1.97(7) eV separately. Vary mesh, angular grid and halved norm cuts independently; changed verdict/roster or movements >25 keV/10% in energies/ratios stop promotion.

**Forecast only after passing.** Ask Binyamin: which *still uncertain*, separately populated assignment could a placed companion or quantitative absence resolve? Exclude the publicly assigned A=11 doublet. Before new data commit both competing schemes, primary and companion endpoints, calculated energies ±100 keV, multipolarities, coincidence gate and companion/primary interval \([r/2,2r]\). Incompatible placement, energy or multipolarity, or a 95% upper limit below \(r/2\), rejects the forecast. Without such a target, stop at retrospective evidence.

VERDICT: REVISED


===== LAST ATTACK ON A =====
**Approve the two-person-hour source audit only.** I found a useful lead for the \(p_3\) gate, but not evidence that it covers the proposed 5% floor. The revision now stops at exactly that distinction. Nothing warrants timing an A=11 solve, reopening the dataset, or claiming a pattern prediction.

1. **MINOR — narrow the source audit to the evidence that can change the decision.** [1968AJ02, reaction 25](https://nucldata.tunl.duke.edu/nucldata/HTML/A=11/11B_1968.shtml#25) lists proton–γ correlation studies for \(^{10}\mathrm B(d,p)\), including 1959GA05, 1960GO11 and 1965OL03. It points to Table 11.9, which draws on more than one preparation. Trace entries to the actual reaction, proton group and photon acceptance; do not assume everything in that table was measured with a \(p_3\) gate. Likewise, the explicit 15.3-MeV coincidence result cited in [2012KE01, reaction 27](https://nucldata.tunl.duke.edu/nucldata/HTML/A=11/11B_2012.shtml#27) is **\(p_2\gamma\)**, not \(p_3\gamma\). A decisive audit question is: *could this acquisition exclude a primary near 575 keV to the \(5/2^-_1\) daughter at 5% of the ground-state photon intensity?* Good measurements of the 2.90- and 5.02-MeV peaks alone cannot answer that. Nor would a limit at 575 keV establish coverage everywhere else. If the original evidence is inaccessible or insufficient at the time cap, the proposed “two assigned branches; extras not testable” is the right outcome.

2. **MINOR — there is a cheaper stop after a successful audit.** Freeze the candidate prescription first, then run the small CK control before developing the transition kernels. Let \(R\) be the range of the one independent branch ratio over the audited joint 95% experimental region. **If \(r_\mathrm{CK}\in R\), a strict branching win throughout that region is mathematically impossible:** at the allowed observation \(r=r_\mathrm{CK}\), CK has zero absolute log-ratio error. No M04 wavefunction can do better there. This is a reason to stop a *forecast-qualification* run, not a claim that M04 failed. Do not narrow \(R\) after computing CK. As a scale check, Python gives \(14.4/85.6=0.16822\) versus \((2895.30/5018.98)^3=0.19197\); that latter number illustrates the phase-space effect at evaluated energies, not the score of a control using calculated roots.

3. **MINOR for the integrated branch score; material before reporting signed mixing.** The indexed-vector test fixes the wrong-root bug. It cannot test the *relative sign* of M1 and E2: flipping one tensor’s sign preserves every integrated width and every squared-strength check in the plan. This is a concrete implementation risk. [M04 `01ada1f`, L885–905](repos/asymmetric-tensor/Nuclear%20Geometry/trefoil_04_part2_quantum_gcm_z3_to_z7.py) obtains the top Clebsch–Gordan vector from `eigh`; the eigenvector’s overall sign is arbitrary, and lowering fixes phases **within** that ladder, not between independent rank-one and rank-two ladders. Before reporting signed \(\delta\), test an analytic mixed transition with both amplitudes nonzero against a fixed Clebsch–Gordan and radiation convention. The [adopted evaluation, cutoff 1-Jan-2011](https://www.nndc.bnl.gov/nudat3/getdataset.jsp?nucleus=11B&unc=nds) gives \(\delta=-0.036(13)\) for the ground branch. A calculation can reproduce its photon fraction while getting the mixing wrong. Report the two findings separately; do not use an unvalidated sign in an angular-response correction.

**What survives the attack.** The [A=7 replay](nuclear/theory/results/gamma-a7-replay.md) supports the plan’s distinction between calculated energies and closed-form strengths. My attempt at the requested Li command was permission-denied; the [cached row](nuclear/cards/data/ensdf/raw/gammas/003-004_7li.csv) independently confirms what the file contains, 477.595 keV, not a fresh CLI receipt. The previous wrong-root, fragment-threshold and numerical near-tie objections now have tests with consequences. The [cake timing receipt](nuclear/theory/results/mirror-timing.md) does not establish that A=11 fits four hours or 8 GiB, but the plan no longer assumes it does. The distinction that matters to Binyamin is preserved: **an unavailable exclusion limit is not an absent companion, a budget stop is not a failed Hamiltonian, and a successful retrospective ratio would belong to our operator extension, not to pushed M04.**

VERDICT: NO-BLOCKING-OBJECTIONS


===== LAST ATTACK ON B =====
**Approve the half-day source audit only. Keep the dataset paused.** I withdraw the earlier objections to taking that step: the revision no longer treats a missing catalogue row as an exclusion, a discrete eigenvalue as proof of binding, or a timing estimate as a receipt. None of those gates has *passed*.

I checked [the 1968 evaluation, reaction 8](https://nucldata.tunl.duke.edu/nucldata/HTML/A=11/11B_1968.shtml#8). It attributes \(85(5)\%\), \(15(5)\%\), and \(<5\%\) to the triton–γ coincidence study, just as B says. It does **not** give a 95% exclusion at 1% of the strongest line. A 575-keV primary at 3% of ground remains compatible with that record. The [2012 evaluation, reaction 30](https://nucldata.tunl.duke.edu/nucldata/HTML/A=11/11B_2012.shtml) identifies 1982MI08 as **β decay of \(^{11}\)Be**, not a more sensitive run of the triton experiment. I did not verify a stronger same-preparation limit; the primary 1963 article was inaccessible to me. If the audit turns up only these records, B’s decision is correct: **two established branches, completeness unresolved, no timing**.

Three remaining issues, ranked **MINOR for the audit authorization**, matter before any later promotion:

1. **Check true-coincidence summing, not just efficiency at each photon energy.** The [adopted rows](nuclear/cards/data/ensdf/raw/gammas/005-006_11b.csv) give \(2895.3+2124.473=5019.773\) keV for the two-step cascade, only **0.793 keV** from the direct 5018.98-keV line. A triton tag selects the parent of *both* paths. If one detector absorbs both cascade photons in its resolving time, counts can leave the weak primary peak and enter the apparent ground-state peak. Excluding cascade sums from the *calculation* does not remove them from the *measurement*. Ask for the summing correction or a bound from geometry, timing, and efficiency for the acquisition used for the ratio. I am not claiming significant summing actually occurred. If its possible size changes which model wins, report “indistinguishable.”

2. **A strength check cannot validate the sign of a mixing amplitude.** In [M04 `01ada1f`, L897–906](repos/asymmetric-tensor/Nuclear%20Geometry/trefoil_04_part2_quantum_gcm_z3_to_z7.py), `cg_full_k_ladder` takes a highest-weight eigenvector from `eigh` without fixing its overall sign. Lowering fixes signs *within* that ladder, not relative to a separately constructed rank-one ladder. Flipping every rank-two amplitude leaves reciprocity, \(B(E2)\), and all angle-integrated widths unchanged, but reverses the reported E2/M1 mixing sign. Before publishing signed amplitudes, check one analytically signed mixed transition in the declared convention, not just a nonzero M1 strength. This does not invalidate an angle-integrated ratio obtained independently of the model’s mixing sign.

3. **Use a cheap impossibility check before commissioning the continuum operators.** If the evidence gate passes, freeze both specifications, then evaluate the pinned CK comparator first. There is only one independent detected ratio here. If CK gives a ratio \(c\) inside the accepted experimental interval, at the admissible truth \(r=c\) its absolute log error is zero. **No continuum result can be strictly better throughout that interval.** That is an exact early stop under B’s rule, not a reason to narrow the interval. If promotion is still possible, the budget remains tight: after a non-reused 15-minute pilot, \(6300/9792=0.643\) seconds per parent Hamiltonian batch would exhaust the entire balance **before** fragments or transition operators. The [cake A=13 receipt](nuclear/theory/results/mirror-timing.md) is grounds for caution, not an A=11 measurement.

B’s strongest choices are the fixed \(3/2^-_2\) parent, the same-spectrum equal-\(B(M1)\) control, and the distinction between a retrospective branch ratio and a genuinely unresolved forecast. The requested Li CLI was permission-denied here; the [raw Li row](nuclear/cards/data/ensdf/raw/gammas/003-004_7li.csv) confirms 477.595 keV, and [the replay](nuclear/theory/results/gamma-a7-replay.md) supports B’s account of the half-sized mirror shift and closed-form strengths. No new spectrum was calculated. Even a later pass would support **this explicitly extended Hamiltonian/operator calculation on one parent**, not a claim that pushed M04 already predicts gamma patterns.

VERDICT: NO-BLOCKING-OBJECTIONS