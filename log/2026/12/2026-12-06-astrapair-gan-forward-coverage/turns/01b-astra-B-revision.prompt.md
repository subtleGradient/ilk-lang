You are side B (astra-B); the other side is astra-A.

ROLE: reviser. Below is the QUESTION, YOUR current plan, and the OTHER SIDE'S attack on it. Produce your
complete revised plan (it must stand alone; it replaces your previous one). Before it, a short ledger: each
objection -> conceded / rebutted (why) / fixed (how). You may adopt the other side's ideas. End with the line:
VERDICT: REVISED

Repository root: /home/tom/Work/tries/2026-12-05-assembly-code-wt/nuclear. Run directory (read-only for you): log/2026/12/2026-12-06-astrapair-gan-forward-coverage.

Your final message must contain your complete reply; it is saved verbatim.


===== QUESTION =====
# Which forward cells should the pilot expand to, and which should it leave open?

Decide before scoring. Evidence already public: H-A6 (closed forms 4 and 12
gas; both outside 1 GHz), D transfer (joint adjustment leaves clean branch
open), three runnable radii/energies in the upstream M03 stdout. These are
development cells, not untouched holdouts. The aim is a small honest coverage
matrix, not a catalogue mislabeled as prediction.

Prior: first test transfer of the **contract** across ³He⁺/⁴He⁺ 1S–2S
(independent measurement missing), neutral ⁴He first ionization (route in
the upstream cheat sheet), ³He/⁴He ground-state binding or radius and one
well-measured light unstable nuclide. Prefer properties of light stable atoms
and low-energy structure or natural lifetimes. No operational reactions or
application engineering. Only use sources already verified and pinned, or
declare a gap. Distinguish actual measurements, evaluated masses/levels,
stable (not a measured infinite lifetime), censored bounds, unknowns and
theory-only references. Include an executable CPU baseline for at least one
new cell, a tiny declared reference-data holdout for schema checks (identify
overlap/limitations), uncertainty and cost gates. Use the same scoring rule
for conventional and upstream routes and separate unsupported from missed.
Estimate time and memory as a function of workload, not universal gas per
nuclide. Do not compute new residuals to design the test.

Read `.tasks/task-nuclear-forward-coverage.md`, `nuclear/working-decisions.md`,
`nuclear/data/README.md`, `nuclear/upstream/history-light-results.md` and
`nuclear/upstream/changes-cb149d3-to-d2bda8d.md`. Specify exact roster, case
conventions/acceptance, references and permitted input IDs, null/fitted
alternatives and the decision that would support expanding versus narrowing.
If a nuclear pilot enclosure is not yet available, freeze conditional branches
for that result rather than assuming it passed. Name what would reopen each
important open cell. Keep it executable on one CPU in minutes, not days.



===== CONTEXT FILE nuclear/working-decisions.md =====
# Working decisions — UNRATIFIED

These are the lane's provisional choices, not `tools/gan` final audits. The two
paired runs at `3c23185` ended during attacks. At the intent holder's request
Astra continued from those transcripts without a Fable reply.

## What we will claim

Source: `log/2026/12/2026-12-06-1520-gan-*/`, then Astra xhigh continuation
`ses_db2d82c39ffeYTZb4Q6L8zjdtZ`. Follow Astra on the **uncertainty of the
difference**, since testing a residual against a larger theory error would
otherwise reward less precise methods. Given a frozen use tolerance ε, signed
residual d, and margin U (twice the joint standard uncertainty of d plus
justified absolute bounds, without double counting), pass if |d|+U ≤ ε,
miss if |d|−U > ε, otherwise unresolved. Unknown U cannot certify a pass.

Keep derivation, same-model cross-check, target adjustment, exposure, accuracy,
and resource caps as separate fields for each case × method × attempt. A fit
can miss. A known-data replay can agree without predicting anything. For public
retrodiction audit all inputs, reductions, model and threshold selection;
reserve blind credit for external evidence that output preceded disclosure.
Register the contract and implementation before comparison, preserve failures,
and count shared target observations once. A git timestamp proves neither
ignorance nor independent data.

Do not resolve the proposed two- versus ten-group domain minimum by fiat:
say “passed on [enumerated cells, independent groups, precision and caps]”
and name missing or failed cells. No generic “solved” or predictive label.

H 1S–2S with CODATA-adjusted R∞ is a calibration replay. For D the isotope
shift and the sum of that shift with a measured H frequency do not supply two
tests. Even a muonic radius can depend on electronic spectroscopy through
the theory used to extract it. Trace each edition to observations before
claiming target exclusion. The public reduced-mass comparison is exposed.

## Meter calibration only

Source: `log/2026/12/2026-12-06-1522-gan-*/`, then Astra high continuation
`ses_db2d82c24ffe7sPp9Aux2HIht2`. Follow Astra's single finite-difference
ground-state workload rather than ranking three solvers: it exercises loops,
division, precision, a pivot guard and a missing-level branch on six known
inputs without requiring a physical measurement.

Count executed binary64 source additions, subtractions, products and comparisons
at 1 each, explicit FMA 2, divide/sqrt 4, exp/log/sin/cos/general real power
32. Store distinct primitive counts. Binary32 half price; ≤64-bit integer
data arithmetic/bit operations 1. Negation, abs, conversion, control, ordinary
memory, I/O and meter overhead omitted. Charge problem-specific setup/tables
separately; opaque library work has no exact total. No clock is converted to gas.
Store cold time and warm trials from unmetered execution. W0 is a retrospective
test of numerical accuracy and cost, **not** a ranking or physical prediction.
Cross-host parity and all proposed costs remain to be verified.



===== YOUR PLAN =====
**Expand to one experimental atomic comparison, two theory-only ion checks, and conditionally two nuclear charge radii.** Include tritium’s natural half-life as an explicit unsupported cell. This tests whether the contract transfers even when the answer is “no measurement” or “no calculation.” It does not turn H, D, or the printed M03 results into holdouts.

**Cheapest first step:** freeze the following roster, input allowlists, equations, thresholds and source hashes before running a grader. Use `63bcc0c:nuclear/data/refs.toml` (the deuteron contract’s pin); fail preflight if any named entry is missing, differs from the quoted edition, or is not `verified`. Give the forward process only its allowed inputs, not the reference table. Run `python3 -B -m unittest discover -s nuclear/policy -v` and the schema fixtures below first. This is a proposal, not a completed replay; I computed no new residuals.

| Cell | Observable, reference and disposition |
|---|---|
| ³He⁺ and ⁴He⁺, two rows | Positive field-free electronic \(1S_{1/2}\to2S_{1/2}\) interval divided by \(h\), Hz, **not** the single-photon drive frequency. Use the source centroid for ³He, not an individual hyperfine component. Carry H’s **1 GHz** use tolerance. `he3plus.1s2s`, `he4plus.1s2s` are Yerokhin et al. (2019), Table VIII: theory diagnostics only, with shared H-derived Rydberg scale and uncertainties excluding that scale. No empirical score. Reopen separately for an independent absolute frequency with isotope, centroid reduction, uncertainty and input ancestry established. A measured isotope difference would instead open **one difference cell**. |
| Neutral ⁴He | Positive threshold \( [E(⁴\mathrm{He}^+,1s)+E(e^-_{\rm rest})-E(⁴\mathrm{He},1\,{}^1S_0)]/h\), with consistent energy zeros. Score in Hz, **1 GHz**, carrying the atomic resolution unchanged. `he4.ie`: Kandula et al., PRA **84**, 062512 (2011), experimental threshold derived from comb spectroscopy, 5,945,204,212(6) MHz. Audit the term-energy reduction before claiming independence. ASD’s eV and wavenumber rows repeat the observation; `he4.ie_theory` is a published QED comparison, not our executable solver. No metastable thresholds. |
| ³He and ⁴He nuclei, conditional | Ground-state rms **charge** radius in fm, positive square root, not point-proton, matter or uniform-sphere radius. Grade against `muhe3.rh` and `muhe4.ralpha`, original muonic extractions (measurement **plus** structure theory); do not average revised extractions or count radius differences again. Freeze **0.05 fm** as a structural-resolution requirement, not experimental precision. Use only M03’s standalone pocket-CG states, not the alternative ⁴He LOCV packet. These are exposed development comparisons. |
| ³H, ground state | Natural **half-life**, years, not mean life; `nubase20.h3.halflife` = 12.32(2) y, NUBASE2020 evaluation. Freeze **0.1 y** for a future tenth-year comparison. Neither the M03 bound-state energy nor its radius is a decay calculation. No forward input IDs, no score. Reopen for a pinned, runnable lifetime model with matrix-element and normalization ancestry excluding this lifetime; a target-normalized rate is fit-only. |

**Forward and control methods.** For the ions allow only `codata22.cRinf` and, for the conventional finite-mass method, the appropriate `codata22.mh_me` or `codata22.malpha_me` (\(q\)). Conventional reduced-mass Bohr gives \(3cR_\infty/(1+1/q)\); the literal upstream Bohr route gives \(3cR_\infty\) for **both**, identical to the infinite-mass null. The latter has no isotope-dependent mechanism. Do not insert recoil on the author’s behalf. H-A6’s exposed 4/12-gas misses stay on its ledger; D’s clean transfer still needs an adjustment demonstrably excluding A5 and its descendants.

For neutral helium allow only `codata22.Eh_Hz` and `codata22.malpha_me`. Here is an executable one-CPU baseline and paired upstream transcription, returning Hz, **without a target**:

```sh
python3 -c 'H=6.5796839204999e15; q=7294.29954171; s=H/(1.+1./q); print(((2.-5./16.)**2-2.)*s, (1157./1280.)*s)'
```

The first is a one-exponent screened-product variational neutral energy differenced against the hydrogenic ion, with common reduced-mass scaling; the exponent minimizes the trial energy, not the measured threshold. The second includes the correlation ansatz in `d2bda8d:Continuum Mechanics/Cheat Sheet - Condensed.tex:4044–4064`. Neither is full finite-mass QED. A one-offset fit to `he4.ie` is an explicit saturated control: one fitted parameter, zero remaining test groups. Never select the best of those methods after grading.

**Nuclear branch.** I found `D-Bd-cal-v1/contract.md` and verifier code, not a certified result in that case directory. Require the pilot’s verified M03 bound-state enclosure, parity and delivery gates before promoting its route to radius work. A calibration pass unlocks **testing**, not transferable accuracy. A certified calibration miss/nonbinding result narrows the claim to failed calibration; missing enclosure, parity or ambiguous sign leaves the radii queued. Preserve the deuteron contract’s mass-closure fallback only under its own trigger; it cannot unlock radii.

On unlock, whitelist `cb149d3` M03 blob `8b1e2447`, its embedded bank, literal nucleon charge terms and fixed basis only; extract the A=3,4 ground-state blocks, not the whole suite. Record bank fit ancestry and empirical moments. Require positive overlap on the retained subspace, isolated lowest state, independent assembly and a propagated eigenvector/expectation enclosure of radius width ≤0.002 fm; energy convergence alone is insufficient. No conventional many-body radius solver is certified here. The triton/helion/alpha energies and radii in cake M03 stdout lines 9–12 are rounded replay evidence only. Leave binding comparisons for a separate freeze with total \(B=-E_0\), verified threshold, AME per-nucleon conversion and atomic-electron correction or bound; do not substitute a mass lookup for a Hamiltonian.

**Schema holdout, not physics evidence:** reserve `ame20.li6.atomic_mass`, `nubase20.li6.halflife`, `levels.6li.e2` for adapter acceptance only: round-trip micro-u and uncertainty, `stbl` without a numeric lifetime, and ENSDF’s adopted \(0^+\) excitation above ground in keV (2001 cutoff). Same nuclide and public evaluations; upstream already discusses lithium. Test synthetic lower/upper bounds and missing values separately: preserve inequality, direction and confidence if supplied; unknown stays null. Neither gets symmetric residual scoring.

**Common decision and cost gate.** Score each *fixed formula’s output*, not a claim that omitted physics is small. Use \(d=x-y\), \(U=2u(x-y)+\sum b\) including numeric and reduction bounds once; propagate covariance or bound unknown correlations conservatively. Pass if \(|d|+U\le\epsilon\), miss if \(|d|-U>\epsilon\), otherwise unresolved. Unknown margin cannot certify either. Missing method/reference is unsupported; broken replay invalid; timeout a delivery failure. Require binary64 atomic results within 10 Hz of independent exact-decimal-input rational evaluation and across cake/tosh if reachable. Host repetition is not replication of the observation.

Budget one thread, 120 s/stage, 300 s and 512 MiB per host batch; freeze \(10^8\) weighted source gas per setup-plus-forward attempt under `working-decisions.md`. Record primitive counts, setup, cold and three warm timings and peak RSS separately; opaque library work means gas cap **unverified**. Scalar work grows linearly with rows, constant streaming workspace. For retained basis size \(K\), budget assembly by actual pair-integral workloads, dense solve time proportional to \(K^3\), storage at least \(8K^2\) bytes **per matrix** plus workspace. Benchmark synthetic matched dimensions before dispatch; the archived 10 s M03 suite is not per-radius timing.

Expand empirical coverage only on enumerated, reproduced, cap-qualified non-target-fitted passes. If only schema and theory diagnostics work, expand the **contract**, not the physics claim. Keep every miss and open row visible.

VERDICT: PROPOSAL


===== OTHER SIDE'S ATTACK ON YOUR PLAN =====
Keep the atomic roster and the ⁶Li schema checks. **Do not register the two M03 radii as candidates for cap-qualified expansion under the proposed implementation.** Source inspection settles an important part of that decision without computing a single new residual.

1. **BLOCKING — the literal radius route exceeds \(10^8\) gas before the eigensolver starts.** In `cb149d3` M03, `moments` evaluates one binary64 divide and one sqrt per basis-pair × Gaussian range (lines 123, 454–460). There are 28 ranges. `_add_pair_block` calls `moments` twice on the full S–S block (587–588), for each direct or exchange block and permutation (670, 709–725). Counting **only** those divides and square roots at 4 each under `working-decisions.md:44–49` gives:

   | Radius | S states | Permutations | Pair blocks per permutation | Gas lower bound |
   |---|---:|---:|---:|---:|
   | ³He | 175 | 2 | 5 | 137,200,000 |
   | ⁴He | 114 | 4 | 10 | 232,888,320 |

   I checked `S**2 * 28 * permutations * blocks * 2 * (4+4)` with `python3 -c`; the basis and edge counts come from M03:911–929, 944–953, 987–1036. These are **lower bounds for the literal array expressions**, not exact totals, wall-time estimates, or limits on a different implementation. They exclude the D block, enrichment, verification and all LAPACK work. Opaque LAPACK prevents an exact total; it cannot undo a known cap exceedance. Keep the cap. Mark literal M03 **delivery miss, physical accuracy not inferred**; a successful deuteron calibration could unlock a diagnostic, not make this route cap-eligible. Reopen cap qualification for a separately frozen, cheaper implementation of the same operator with parity, an enclosure and an auditable cost bound.

2. **BLOCKING for ⁴He attribution — the “fixed basis” is generated by a numerical selection.** M03:793–885, 1019 generates 44 candidates in each of 22 rounds and appends the `argmin` after screening. Pinning the seed freezes the draws under a pinned generator; it does not establish that two numerical backends picked the same winners. Further, both radius routes retain overlap eigenmodes only above \(10^{-8}\) and floor kinetic eigenvalues at \(10^{-12}\) (543–565). Two hosts could return similar radii after different selections. A positive retained overlap and an isolated final ground state would not detect that. Archive the candidate indices and basis digest, retained rank and cutoff diagnostics; require the independent assembly to verify the selected problem, including both expectations in the radius expression. If only the final matrix is certified, call it an enclosure **conditional on that matrix/basis**, not verification of the upstream selection. Charge basis generation as setup even if subsequent runs load the basis. Cake’s 10-second whole-suite receipt has no basis trace, gas or peak RSS.

3. **BLOCKING for release, not for planning — the second prerequisite is still open.** `.tasks/task-nuclear-forward-coverage.md:4–5` waits on **both** `task-nuclear-pilot-nucleus` and `task-nuclear-worker-pool`; both task files say `in-progress`. “Across cake/tosh if reachable” is not equivalent to releasing the worker-pool blocker. Freeze the cases now; permit a clearly labelled local smoke test, not a completed coverage replay. Require the qualified-worker receipts for release, preserve an offline host as missing, and do not silently substitute gold. Also spell out what “delivery gates” means for deuterium: the pilot uses opaque `eig_banded` (`D-Bd-cal-v1/forward.py:68–79`). If an unknown gas total vetoes radius dispatch, say so; if a certified energy with unknown gas permits a **diagnostic only**, say that instead. Neither is a calibration miss.

4. **MINOR for execution, consequential for interpretation — distinguish a useful tolerance from an exposed choice.** Carrying 1 GHz across the atomic rows has a documented origin. The new 0.05 fm requirement has no stated downstream use, and cake M03 stdout lines 9–12 already display model **and comparison** radii side by side. A reasonable reviewer could ask, “Would you have chosen this precision without seeing the table?” Freezing it now prevents further tuning but cannot answer that question. Keep the value if it is useful; tag it as an exposed development tolerance unless there is independent justification. Likewise, `changes-cb149d3-to-d2bda8d.md:280–286` already discusses neutral-He agreement. Report “known-data agreement of this formula at this tolerance,” not evidence that the tolerance or method generalized. For neutral He, [Kandula et al., arXiv:1109.3228v1 (2011)](https://arxiv.org/abs/1109.3228) explicitly says the comb measured **two transitions** and derived **one threshold**. The plan correctly counts one group; `refs.toml:1400` leaves its reduction ancestry unchecked. No target-excluded credit until that audit closes.

**What survives:** The neutral-He one-liner is a useful target-free arithmetic baseline, paired with the actual cheat-sheet coefficient rather than a manuscript headline. The two He⁺ theory rows, absent empirical comparator, unsupported tritium half-life, and stable/unknown/bound fixtures are sensible and cheap. Keep the common interval decision rule and the fitted-offset control. For cost receipts split the two scalar methods and declare whether their rational coefficients are precomputed setup or executed arithmetic; the joint `print` is a smoke test, not two timings. No new physical residuals were needed for this audit.

VERDICT: BLOCKING