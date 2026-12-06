You are side A (astra-A); the other side is astra-B.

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
**Expand the contract to six cells, not the prediction claim.** Run one measured atomic comparison, two theory-only atomic checks, two conditional nuclear-radius replays, and one lifetime abstention. H-A6 and D-A5 stay development controls: the 4- and 12-gas H formulas both missed the 1 GHz use tolerance; D has no clean transfer result without a target-excluded adjustment. M03’s printed ³H, ³He and ⁴He results are also exposed. None earns holdout credit.

**Cheapest first step:** freeze a manifest of the six cases below, hash `nuclear/data/refs.toml`, and export separate solver-input and grader-only packets. Reject unverified IDs, undeclared constants and reads of the full reference table by a solver. Test this separation with dummy numbers before running physics. Record equation, implementation hash, units, target ancestry, selection history, host and attempt ID. The following tolerances are *use requirements*, not estimates fitted to new residuals. I have not computed any new residual.

| Cell | Frozen observable and reference | Decision |
|---|---|---|
| ³He⁺ 1S–2S; ⁴He⁺ 1S–2S (two cells) | Positive rest-frame **level interval divided by \(h\)**, Hz, not one photon’s frequency in a two-photon experiment. Spin centroid for ³He⁺, not a selected hyperfine component. `he3plus.1s2s`, `he4plus.1s2s`: Yerokhin et al. 2019, Table VIII. | Compute both formulas below. Keep 1 GHz for continuity with H. These references are theory, sharing an H-based Rydberg scale and omitting its uncertainty from the quoted errors. Report theory differences only; no empirical pass/miss or independently scored isotope shift. Reopen each with a pinned measured frequency, centroid reduction and uncertainty. |
| Neutral ⁴He first ionization | \(I_1/h>0\), from \(1\,{}^1S_0\) to ⁴He⁺(1S) plus a free electron at threshold; MHz. `he4.ie`, Kandula et al., *PRA* **84**, 062512 (2011), 5945204212(6) MHz. | Score at **1000 MHz**. It is an experimental determination from measured lines, not a direct measurement of a continuum edge; the upper-level reduction is not fully audited. `asd.he1.ie` is the same observation, `he4.ie_theory` is theory, and the metastable thresholds are different cases. No independent-input claim until the reduction is traced. |
| ³He and ⁴He ground-state rms **charge** radii (two cells) | Positive rms in fm, not point-proton, matter or squared radius. Grader: `muhe3.rh`, `muhe4.ralpha`, original muonic extractions in the pinned table, not two observations per isotope by also counting later theory updates. | **0.01 fm**, a hundredth-fm structural test. Conditional M03 replay only; use the CG ground-state expectation for both, including source pocket and single-nucleon charge terms. Do not switch ⁴He to LOCV. These are comparisons to Lamb-shift **extractions with nuclear theory**, not direct ruler measurements. |
| ⁶He ground-state natural half-life | \(T_{1/2}\) in ms, not mean life or excited-level width. `nubase20.he6.halflife`, NUBASE2020: 806.92(24) ms, an evaluation of finite lifetime data. | Reference supported; neither route has a pinned target-excluded lifetime calculation here. **Unsupported**, not missed. Reopen at **10 ms** with a pinned natural-lifetime model, audited normalization and bounded numerical error; copying the evaluated lifetime only tests serialization. |

**Executable atomic baseline.** On Python 3 binary64, the following worker needs no reference file. Its only empirical inputs, in order, are `codata22.Eh_Hz`, `codata22.mh_me`, `codata22.malpha_me`. The common Hartree frequency \(H\) inherits the CODATA 2022 adjustment; neither route gets a cleaner normalization. Run after freeze:

```sh
python3 -I -B - 6.5796839204999e15 5495.88527984 7294.29954171 <<'PY'
import sys
H, m3, m4 = map(float, sys.argv[1:])
def red(m): return m/(1.0+m)
for m in (m3,m4):
    print("ion Hz, invariant / reduced", (1.5*H).hex(), (1.5*H*red(m)).hex())
for k in ((2-5/16)**2-2, 1157/1280):
    print("neutral MHz", (k*red(m4)*H/1e6).hex())
PY
```

The invariant ion null is exactly the isotope-independent leading law in `d2bda8d` Cheat Sheet lines 4027–4039; the reduced-mass extension is conventional, not upstream. Neutral method one is the screened one-orbital variational energy minus the ionic binding, with common mass scaling; method two is the sheet’s correlation ansatz (4044–4064), **not** its printed rounded eV target. Neither includes full QED. Recompute with exact rationals on the printed decimals to bound arithmetic. A control setting the correlation coefficient from `he4.ie` is explicitly **target-fitted**, graded identically and excluded from transfer evidence.

**Nuclear gate.** `D-Bd-cal-v1/contract.md` requires an enclosure, not just matching stdout; I found no accepted enclosure in the case materials inspected. If its M03 branch verifies the bound ground state, meets its calibration and parity gates, proceed to the two radii, *not* directly to a pass. Permit only blob `8b1e2447`’s embedded bank, literals and CG construction, no external target inputs. Extract the ground-state path, not the entire suite. Check the extraction against cake stdout lines 10 and 12 at printed precision. Require a separate bounded ground-state expectation (overlap conditioning, isolated state, operator and rounding error); an eigenvalue enclosure alone does not bound a radius. As a cheap radius null use the same `codata22.rd` converted to fm for both, explicitly an isotope-invariant empirical baseline. If the deuteron enclosure is absent, fails, misses calibration or lacks parity, retain that distinct outcome and leave M03 radii **development-output only**; mass closure is not a substitute certificate. Binding energies stay deferred until an isolated energy verifier and bare-nucleus versus AME atomic-binding convention are frozen. Never use target masses to claim predicted binding.

**Schema holdout, not a physics test:** reserve `ame20.li7.atomic_mass`, `levels.7li.e2`, `nubase20.li7.halflife` for a post-freeze reader test: neutral mass in micro-u, adopted \(7/2^-\) excitation relative to ground in keV (ENSDF cutoff 23-Aug-2001), and `stbl` with no numeric lifetime. Require lossless ID, quote, units, uncertainty and state round trip. Lithium is public and overlaps upstream spectroscopy by nuclide. Inject *synthetic* lower-bound and unknown fields: preserve inequality direction or null, reject scalar scoring; neither is stable, zero or a measured infinity. No empirical censored-row coverage claimed.

**Common decision and cost.** For either route use \(d=y-y_{\rm ref}\), \(U=2u(d)+b_{\rm numerical}\), including justified reduction bounds once. Propagate shared inputs jointly or conservatively sum absolute standard-uncertainty contributions if correlations are unavailable. Do not put the observed model discrepancy into \(U\). Pass if \(|d|+U\le\epsilon\); miss if \(|d|-U>\epsilon\); otherwise unresolved. Missing margin or verification cannot certify accuracy. Keep invalid replay, absent route, fit, exposure and cap status separate.

Use one thread, 120 s/stage, 300 s/host batch, 512 MiB peak RSS; cap scalar setup plus forward arithmetic at 100 weighted gas per output under `working-decisions.md`. Record primitive counts, cold and three warm times, setup separately; opaque library work leaves total gas unknown. For \(n\) scalar outputs estimate startup plus \(n\) times measured warm cost, constant streaming memory. For basis dimension \(b\), price matrix assembly separately, dense solve \(O(b^3)\), matrices \(O(b^2)\); measure verifier separately. Cake’s 10 s M03 receipt is for a **batch**, not a radius. Replay identical scalar packets on qualified tosh and cake, requiring identical hex outputs; unavailable second host means parity pending, never automatic gold.

Expand schema use if all type and isolation checks pass. Expand a **physical method** only for enumerated measured/extracted cells passing accuracy, ancestry, replay and resource gates beyond the cheap null; otherwise narrow to the demonstrated use or keep the cell open. No score pooling across theory tables, duplicate evaluations or hosts.

VERDICT: PROPOSAL


===== OTHER SIDE'S ATTACK ON YOUR PLAN =====
I would freeze the six-cell roster, but not its promotion rule. The atomic worker is small enough to be useful, and the split between a measured determination, two theory comparisons, two exposed radius replays and an unsupported lifetime is sound. Three things need fixing before scoring.

**BLOCKING — “beyond the cheap null” is not a decision rule.** Suppose the neutral-He worker and its null both pass at 1000 MHz, but the worker is closer. Or suppose the worker passes and the null is unresolved. The plan permits either outcome to be called a reason to expand. Worse, the comparator for the radii, `codata22.rd`, comes from a joint adjustment that **includes the μ⁴He⁺ Lamb shift**, the observation underlying the ⁴He grader (`nuclear/data/README.md:263–273`; `refs.toml:1308–1322`). That does not prove appreciable dependence of \(r_d\) on that datum, but a different isotope label does not prove target exclusion either.

Freeze a paired decision now: a verified, cap-delivered pass against a verified miss by a declared target-excluded null supports extending the method **on that observable**; two passes support the cheaper delivered method, not an accuracy advantage; missing verification, unresolved ancestry or an unresolved null establishes no advantage. Report raw accuracy even when provenance blocks promotion. Either keep `codata22.rd` as an adjustment-exposed control or audit a separately extracted input such as `mud.rd` before treating it as clean. No radius result from this pilot becomes a holdout result.

**BLOCKING — the proposed radius certificate can verify the wrong finite problem.** A tight ground-state and expectation bound on the *final supplied matrices* is not enough. In M03 blob `8b1e2447`, lines 847–885, ⁴He basis construction draws seeded candidates, applies feasibility tests and takes an `argmin` in **each of 22 rounds**. Lines 550–565 then discard overlap modes at \(10^{-8}\), floor kinetic eigenvalues at \(10^{-12}\), and solve a transformed system. Two hosts can select different bases or retained subspaces and still agree at the three decimal places in cake stdout. Also, the reported radius is a **product of two expectations**, not the expectation of a single charge operator (`:572–574,950–954,1034–1039`).

Freeze which object is certified. For the cheaper discrete replay, log candidate/basis hashes, selected indices, retained rank, cutoff decisions, both expectation enclosures and their propagation through the final square root. Require identical discrete selection, or a justified bound covering alternatives; a matching print is just a smoke test. If only a supplied basis rather than its generation is verified, label the result conditional on that basis and charge its construction separately. Absent such evidence, leave the affected isotope at `development-output only` even if the deuteron passes. This does **not** block the atomic worker.

**BLOCKING — the delivery gate is incomplete for the method whose expansion is at issue.** “100 weighted gas per output” is explicitly a *scalar* cap. Applied to the CG radius it cannot work: M03 lines 911–924 build the ³He basis alone with more than 100 scalar operations before any solve. If it does **not** apply, say whether bounded wall time/RSS with `gas=unknown` is sufficient for a resource-qualified radius result. Otherwise the decision can change after seeing the answer. Freeze gas as required or reporting-only per workload, equally for both routes; never gas-rank opaque library work. For ⁴He, include candidate generation and repeated selection solves in the workload estimate, not only the last \(O(b^3)\) solve.

There is also a real scheduling limit: both entries in `nuclear/workers/inventory.json` have `command_seconds:90`, and `workers/README.md:3,27–30` qualifies the **H C99 starter**, not arbitrary SciPy/verifier jobs. A 120-second stage cannot rely on that dispatcher as configured. Use an explicitly bounded `ilk-remote` lane or register the new workload with the lower limit; record timeout as a delivery outcome. The cake M03 receipt establishes 10 seconds **for the unverified batch**, not peak RSS or time for the independent verifier. Both prerequisites of `.tasks/task-nuclear-forward-coverage.md:5` are still marked in progress. Freeze the design now; don’t close the task or claim second-host delivery on prior receipts.

**MINOR — disclose how much of the atomic comparison is already known.** `changes-cb149d3-to-d2bda8d.md:280–286` already publishes the direction and approximate magnitude of the neutral-He closed-form discrepancy. Its new worker tests implementation and contract transfer; its tolerance is selected **after public comparison**, even if fixed before this run. Record that explicitly. The reduction gap can also be narrowed without adding a reference: [Kandula et al., arXiv:1109.3228v1 (2011)](https://arxiv.org/html/1109.3228v1) explicitly use **calculated** 4p and 5p binding energies, stated accurate to better than 20 kHz. That verifies which reduction was used, not its full covariance or independence. Don’t add the stated accuracy again if already included in the published error budget.

**MINOR — test interpretation, not just lossless copying.** A reader can preserve every byte of the ⁷Li quote yet interpret the wrong column. `refs.toml:3180–3194` contains both the adopted excitation energy and a width in the same ENSDF source line. Assert the parsed excitation, unit, uncertainty and spin against independent expected fields; reject a width substituted for the level. Keep the synthetic censoring fixtures synthetic and the ⁶He lifetime unsupported rather than missed. Those choices, the refusal to switch ⁴He to LOCV, and not counting ASD or additional hosts as fresh observations are worth retaining.

I checked the source and existing receipts, not host availability or a new enclosure; I computed no new physics residuals.

VERDICT: BLOCKING