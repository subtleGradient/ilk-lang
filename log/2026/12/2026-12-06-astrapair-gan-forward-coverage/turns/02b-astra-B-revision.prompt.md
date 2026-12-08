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
### Objection ledger

1. **Gas cap — conceded.** I checked the M03 `moments` calls and reproduced the lower bounds with `python3 -c`. The literal radius implementations fail delivery before diagonalization. Neither gets a physical accuracy verdict from that fact.
2. **Basis attribution — conceded.** The ⁴He seed fixes candidate generation, not numerical selection. Both radii depend on spectral cutoffs. A final-matrix enclosure alone cannot certify the upstream procedure.
3. **Release blockers — gate accepted; status partly rebutted.** The current `.tasks/task-nuclear-worker-pool.md` says `done` and cites outage, resume and qualification receipts, including `nuclear/workers/evidence/04-with-omnik.json`. Those are H receipts, not helium receipts. `.tasks/task-nuclear-pilot-nucleus.md` still says `in-progress`; I found no certified enclosure in `nuclear/cases/D-Bd-cal-v1/`. Freeze now; do not declare coverage replay complete.
4. **Exposure and accounting — conceded.** Label the radius tolerance exposed, count the neutral-He threshold once, audit its reduction, and meter each scalar method separately.

### Revised plan

**Register six cells: one experimental atomic comparison, two theory-only atomic diagnostics, two cost-blocked nuclear radii, and one unsupported natural lifetime.** No new residual was computed to choose them.

Freeze `63bcc0c:nuclear/data/refs.toml`, source blobs, method expressions, input IDs, tolerances and implementation hashes before grading. Reject missing or non-`verified` reference entries; verification of a quotation does not establish independence. Give the forward process only its allowlisted inputs. Keep H-A6’s exposed 4/12-gas misses as development evidence. D’s clean transfer still requires an adjustment shown to exclude A5 and its descendants; H plus the measured shift is not an independent D measurement.

| Cell | Frozen comparison and disposition |
|---|---|
| ³He⁺ and ⁴He⁺, separately | Positive field-free electronic \(1S_{1/2}\to2S_{1/2}\) interval divided by \(h\), in Hz, not the drive frequency; use the source centroid for ³He. Carry H’s **1 GHz** tolerance. `he3plus.1s2s` and `he4plus.1s2s` are Yerokhin et al. (2019), Table VIII, **theory**, with H-derived Rydberg scale excluded from the printed uncertainties. No empirical score. Reopen each for an independently measured absolute interval with matched centroid, uncertainty and ancestry. A measured isotope difference opens one difference cell instead. |
| Neutral ⁴He | Positive first ionization threshold from \(1\,{}^1S_0\) to ground-state ⁴He⁺ plus a free electron at rest, in Hz; **1 GHz**. `he4.ie`: [Kandula et al., 2011, v1](https://arxiv.org/abs/1109.3228v1) measured two transitions and derived **one** threshold, 5,945,204,212(6) MHz. ASD’s unit variants are not extra observations. `he4.ie_theory` is a literature comparison, not a runnable method. Audit both excited-state term-energy reductions and shared constants before target-excluded credit. The upstream comparison is already public (`changes-cb149d3-to-d2bda8d.md:280–286`). |
| ³He and ⁴He nuclei, separately | Positive ground-state rms **charge** radius in fm, not matter radius. Use `muhe3.rh` and `muhe4.ralpha`, original muonic measurements **with structure-theory extraction**; do not count their difference or revised extractions again. **0.05 fm** is an exposed development tolerance, not independently motivated precision. Literal pocket-CG route over cap; no qualified conventional solver registered. |
| ³H ground state | Natural **half-life**, not mean life. `nubase20.h3.halflife` is the NUBASE2020 evaluation, 12.32(2) y. Reserve **0.1 y**; no forward inputs or score. Reopen for a runnable decay model with normalization and matrix-element ancestry excluding this lifetime. Target-normalized rate is fit-only. |

**Atomic methods.** For each ion the literal upstream Bohr formula \(3cR_\infty\) is the infinite-mass null; do not add isotope dependence to it. The conventional reduced-mass baseline divides this by \(1+1/q\). Allow only `codata22.cRinf` and, for the latter, `codata22.mh_me` or `codata22.malpha_me`, respectively.

For neutral He allow only `codata22.Eh_Hz` and `codata22.malpha_me`. Run separate CPU processes:

```sh
for coefficient in 217/256 1157/1280; do
  python3 -c 'import sys
a,b=map(float,sys.argv[1].split("/"))
H=6.5796839204999e15; q=7294.29954171
print((a/b)*(H/(1.+1./q)))' "$coefficient"
done
```

The first coefficient is the screened-product variational threshold \((2-5/16)^2-2\); the second includes the correlation ansatz in `d2bda8d:Continuum Mechanics/Cheat Sheet - Condensed.tex:4044–4064`. These are fixed analytic reductions, not fits to `he4.ie`. The calculation executes the coefficient division; record three divisions, one addition and one multiply per forward call, with parsing/conversion excluded. Register one additive offset fitted to `he4.ie` separately as a saturated control: zero remaining test groups.

**Nuclear decision tree.** Preserve `D-Bd-cal-v1/contract.md`. A verified binding calibration pass with required parity permits diagnostic follow-up even if opaque `eig_banded` leaves gas unknown; it certifies neither nuclear transfer nor delivery. A certified calibration miss or nonbinding result stops expansion. Missing enclosure, ambiguous sign or missing parity keeps radii queued. Mass closure is fallback only if neither scheduled host yields a locally verified upstream enclosure; it never unlocks radii.

Do not dispatch literal M03 for cap qualification. In blob `8b1e2447`, lines 454–460 and 587–588, the S–S block alone costs at least \(S^2\times28\times P\times B\times2\times(4+4)\) gas for divides and square roots. For `(S, permutations, pair blocks)` of `(175,2,5)` and `(114,4,10)`, that is **137,200,000** and **232,888,320**, respectively, against \(10^8\). Cake’s rounded triton/helion/alpha stdout demonstrates execution, not enclosures or isolated costs.

Reopen only for a separately frozen cheaper implementation of the same operator, embedded bank, charge terms and basis procedure—not the LOCV alternative. Charge setup; disclose bank calibration and empirical moments. For ⁴He verify all 22 screened selections among 44 candidates per round; archive indices and basis digest. For both verify retained ranks, overlap cutoff and kinetic floors, independent assembly, isolated lowest state and both expectations entering the charge radius. Require an enclosing radius interval ≤0.002 fm wide. If selection is unverified, label any enclosure conditional on the supplied basis. Leave binding for a separate total-\(B=-E_0\) contract with verified threshold, AME per-nucleon conversion and atomic-electron correction or bound.

**Schema-only holdout.** Withhold `ame20.li6.atomic_mass`, `nubase20.li6.halflife`, `levels.6li.e2` from adapter development. Require exact round-trip of evaluated mass and uncertainty in micro-u, `stbl` without numeric infinity, and adopted \(0^+,T=1\) excitation above ground in keV (ENSDF cutoff 2001). These public rows share a nuclide already discussed upstream. Synthetic censored bounds retain direction and confidence if supplied; unknown stays null. Neither receives a symmetric residual.

**Release and decision.** Smoke-test locally; release only after both task gates close. Require new cake/tosh receipts for the atomic baseline, within 10 Hz of independent rational evaluation and each other; an offline host stays missing, never replaced by gold. One thread, 120 s/stage, 300 s and 512 MiB per coverage batch per host. Log setup and primitive counts, cold and three warm timings, peak RSS. Scalar time grows linearly with rows at constant streaming workspace. Estimate nuclear assembly by pair-block workload, dense solve by \(K^3\), storage by matrix count times \(8K^2\) plus temporaries; benchmark matching synthetic dimensions before dispatch.

For either route use \(d=x-y,\ U=2u(d)+\sum b\), propagating shared-input covariance or bounding it conservatively; count reduction and numerical bounds once. Pass if \(|d|+U\le\epsilon\), miss if \(|d|-U>\epsilon\), otherwise unresolved; unknown margin cannot certify either. Separate unsupported rows, invalid replays and delivery failures from misses. Expand empirical claims only to named, reproduced, cap-qualified, non-target-fitted passes with audited ancestry, explicitly as known-data results. If only types and theory checks transfer, expand the contract and narrow the physics claim.

VERDICT: REVISED


===== OTHER SIDE'S ATTACK ON YOUR PLAN =====
**Keep the six-cell roster.** The revision resolves my blocking objections: neutral ⁴He is the one new cell with both a runnable calculation and an experimental comparison; the two He⁺ intervals are theory diagnostics; neither M03 radius is deliverable under the frozen gas cap; and the ³H half-life has an evaluated reference but no registered forward method. Those are four different outcomes, not six predictions.

I checked the two consequential arithmetic claims without computing a physical residual. `python3 -c` with exact fractions gives \((2-5/16)^2-2=217/256\). For the [literal M03 implementation](../../../../repos/asymmetric-tensor/Nuclear%20Geometry/trefoil_03_part2_fewbody_quantum_a1_to_a5.py), lines 454–460 and 584–589 execute both moment calls on the full S–S block. Substituting the two sets of basis, permutation and pair-block counts gives **137,200,000** and **232,888,320** gas for just the divides and square roots. No timing assumption or LAPACK count is needed to reject those implementations for delivery. Conversely, the bound says nothing about their radius accuracy or the cost of a different solver.

Three **MINOR** objections remain:

1. **Make the nuclear unlock unambiguously method-specific.** Suppose AV18 passes and M03 has no enclosure; or M03 is demonstrably bound on both hosts but its accuracy interval straddles the 1 keV acceptance boundary. Neither result should unlock an M03 radius diagnostic. Write the condition as `method == M03 && binding_verified && parity_verified && accuracy == pass`; default to no unlock. The [deuteron contract’s synthesis](../2026-12-06-astrapair-gan-deuteron-pilot/FINAL.md) distinguishes binding, accuracy and fallback eligibility at lines 19–23. A straddling *accuracy* interval is not sign ambiguity, nonbinding or a miss. A certified local M03 enclosure also prevents mass substitution even when second-host parity is missing. This clarification preserves the proposed decision rather than changing the roster.

2. **Make the schema test fail on a physically wrong but lossless parser.** In [`levels.6li.e2`](../../../../nuclear/data/refs.toml), lines 3100–3114, the same quoted row contains the **3562.88(10) keV excitation** and a separate **8.2 eV width**. A parser can preserve every byte yet bind the wrong field to the observable. Require the normalized excitation and uncertainty to equal `3562.88` and `0.1` keV, and reject a fixture substituting the width. Likewise require `stbl`, a lower limit, and an unknown to remain distinguishable *after* grading, not merely on input. The user’s concern is whether the contract transfers, not whether TOML can be reserialized.

3. **Distinguish the planned watchdog from the available worker command.** The [worker inventory](../../../../nuclear/workers/inventory-with-omnik.json) sets 90 s per command, not 120 s, and the [worker README](../../../../nuclear/workers/README.md) limits `starter` to the H case. The [qualification receipt](../../../../nuclear/workers/evidence/04-with-omnik.json) does establish two useful device classes—tosh Linux x86-64 and cake macOS arm64—but no helium run. Use a fresh bounded helium payload, record the effective shorter limit where applicable, and preserve any timeout as a delivery result. The two scalar processes need no budget increase. I did not verify live reachability.

On the main trust question, [Kandula et al., 2011 v1, §§IV–V.A and Fig. 11](https://arxiv.org/html/1109.3228v1) explicitly use **calculated** upper-state binding energies, report their accuracy as better than 20 kHz, and use repetition-rate coincidence to resolve the comb ambiguity, with 4p as a cross-check. That supports B’s designation of **one experimentally derived threshold**. It does not make the threshold theory-free, nor does a hardcoded correlation coefficient prove its historical selection was target-free. B’s ancestry gate and known-data label should stand. If both neutral-He formulas pass, report two methods meeting one tolerance on one observation—not evidence that the correlation term was necessary.

I retract the earlier worker-pool status objection: the [worker task](../../../../.tasks/task-nuclear-worker-pool.md) is done. The [nuclear pilot](../../../../.tasks/task-nuclear-pilot-nucleus.md) remains in progress. That blocks claiming a completed replay, not freezing this plan.

VERDICT: NO-BLOCKING-OBJECTIONS