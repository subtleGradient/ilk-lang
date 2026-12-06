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
**Objection ledger**

- **Promotion rule and radius null — conceded.** Freeze a pass-versus-miss decision, not a contest for smallest residual. Use the original `mud.rd` extraction as the radius null, subject to an ancestry audit; do not substitute the joint CODATA adjustment.
- **Radius certificate — conceded.** Certify the generated finite basis, discrete choices, transformed ground state and both expectations. Agreement to printed precision verifies none of those alone.
- **Delivery — conceded; blocker status partly rebutted.** Separate scalar gas certification from matrix-workload delivery. The 90-second inventory limit is real. `.tasks/task-nuclear-worker-pool.md` now says **done**, but its qualification covers the H C99 starter; `.tasks/task-nuclear-pilot-nucleus.md` remains **in-progress**.
- **Neutral-He exposure and reduction — conceded.** The discrepancy was public before tolerance selection. Kandula’s reduction uses calculated upper-state binding energies.
- **Schema interpretation — conceded.** Test parsed fields against expected physical quantities, including a deliberate excitation/width substitution.

**Decision: freeze six cells.** Two test an atomic formula against theory, one compares to an experimental determination, two conditionally replay nuclear charge radii, and one records an unsupported lifetime calculation. None is blind. H-A6’s 4- and 12-gas formulas both missed 1 GHz; D transfer remains open until an adjustment excluding the isotope-shift observation is traced. M03’s printed ³H, ³He and ⁴He energies/radii are development evidence. No new residual was computed for this design.

| Cells | Observable, grader-only reference and acceptance |
|---|---|
| ³He⁺ and ⁴He⁺, separately | Positive rest-frame \(1S–2S\) level interval divided by \(h\), Hz; spin centroid for ³He⁺, not a hyperfine component or one photon’s frequency. `he3plus.1s2s`, `he4plus.1s2s`: Yerokhin et al. (2019), Table VIII. Report theory differences against a 1 GHz use tolerance, **no empirical verdict**. Both references share an H-based Rydberg scale whose uncertainty is excluded from their quoted errors. Reopen each empirical cell with a pinned independent frequency, reduction and uncertainty. No third isotope-shift score. |
| Neutral ⁴He | Positive \(I_1/h\), \(1\,{}^1S_0\) to ⁴He⁺(1S) plus a free electron at rest at threshold; **1000 MHz** tolerance. `he4.ie` = 5945204212(6) MHz. [Kandula et al., 2011 v1, §V.A](https://arxiv.org/html/1109.3228v1) combine measured lines with calculated 4p/5p bindings stated accurate to better than 20 kHz. Trace that reduction and covariance before claiming independence; do not add an already included error. ASD repeats the observation; metastable thresholds are different. `changes-cb149d3-to-d2bda8d.md:280–286` already gives the discrepancy’s sign and scale. |
| ³He and ⁴He, separately | Ground-state rms **charge** radius, positive fm; **0.01 fm** tolerance. `muhe3.rh` (Schuhmann et al., 2025), `muhe4.ralpha` (Krauth et al., 2021): original muonic Lamb-shift extractions with nuclear theory. Not point-proton radii or independent of later re-evaluations of the same shifts. Use only the M03 correlated-Gaussian route below, never switch to LOCV. |
| ⁶He | Ground-state natural **half-life**, not mean life or width. `nubase20.he6.halflife` = 806.92(24) ms, evaluated finite lifetime. Both methods **unsupported**, not missed. Reopen at **10 ms** with a pinned target-excluded lifetime calculation, audited normalization and numerical bound. |

**Atomic worker.** Freeze source, reference-table digest, case manifest and separate solver/grader packets before comparison. Allow only verified solver IDs `codata22.Eh_Hz`, `codata22.mh_me`, `codata22.malpha_me`, as needed. Test packet isolation with synthetic values; deny network and reference-table access. Run this Python 3 binary64 baseline after freeze:

```sh
python3 -I -B - <<'PY'
H = 6.5796839204999e15
def red(m): return m/(1.0+m)
for m in (5495.88527984,7294.29954171):
    print("ion Hz: invariant, reduced", (1.5*H).hex(), (1.5*H*red(m)).hex())
for k in ((2-5/16)**2-2, 1157/1280):
    print("neutral MHz", (k*red(7294.29954171)*H/1e6).hex())
PY
```

The invariant ion null is the sheet’s leading law; reduced mass is the conventional extension. For neutral He the first coefficient is the screened single-orbital variational null; the second is the correlation ansatz in `d2bda8d` Cheat Sheet 4044–4064. Both use the same adjusted Hartree scale. Check rounding against exact rationals on the printed decimals. A separately tagged fit may use `he4.ie` to set \(k\); charge its setup and score it identically, never for transfer.

**Nuclear branch.** I found no accepted M03 enclosure in the inspected case materials. Require `nuclear/cases/D-Bd-cal-v1/contract.md`’s verified binding, calibration pass and parity before attempting either radius certificate. Absent enclosure, nonbinding, ambiguous sign, calibration miss or missing parity: retain the actual status and leave M03 radii **development-output only**. Evaluated mass closure cannot unlock them.

Allow only M03 blob `8b1e2447`’s ground-state path, embedded calibrated bank and source literals, not printed comparators. For ⁴He log generator/version, seed, candidate and basis hashes, feasibility masks and selected indices for all 22 rounds of 44 candidates. Verify discrete decisions or enclose all ambiguous alternatives. Independently bound matrix assembly, overlap ranks at \(10^{-8}\), kinetic flooring at \(10^{-12}\), transformed solve and isolated normalized ground state. Enclose both \(\lambda\) and \(r_p^2\), then propagate through \(\sqrt{(1-\lambda)r_p^2+R^2_{EP}+(N/Z)R^2_{E,n}}\) with source charge terms (M03:550–574,950–954,1034–1039). Matching cake stdout is a smoke test. A certificate for supplied matrices only is conditional on them, not verification of the generated route. Failure leaves that isotope open. The invariant null returns `mud.rd` for both; audit extraction and shared inputs before treating it as target-excluded. Defer helium binding until a discrete energy verifier and bare-nuclear versus AME atomic convention are frozen.

**Schema holdout.** Reserve three public ⁷Li rows from reader development, not from scientific knowledge. Assert `ame20.li7.atomic_mass` = 7016003.43426(450) micro-u (neutral atom); `levels.7li.e2` = \(4630\pm9\) keV above ground, \(7/2^-\) (ENSDF cutoff 23-Aug-2001), rejecting the same row’s width; `nubase20.li7.halflife` = `stbl`, no numeric lifetime. Preserve quotes, units and uncertainty. Synthetic lower-bound and unknown fixtures must preserve inequality or null and refuse scalar scoring. Neither is stable or measured infinity. Lithium overlaps upstream spectroscopy by nuclide.

**Delivery and decision.** Use bounded `tools/ilk-remote` lanes on tosh and cake; qualify actual runtimes on synthetic packets. One thread, 90 s/stage, 300 s/host batch, 512 MiB peak memory including verifier. Missing host or timeout is not a miss. Require identical scalar hex outputs; for radii require matching discrete choices or certified bounds covering alternatives on both hosts. Record cold and three warm forward times, setup and verifier separately. For atomic scalars require ≤100 weighted source gas per output including coefficient setup under `working-decisions.md`; for **both radius routes** gas is reporting-only, wall/memory gates mandatory. Never rank opaque library gas. Streaming scalar time scales as startup plus \(n\) warm evaluations, constant memory; radius cost includes matrix assembly, candidate scoring and repeated \(O(b_j^3)\) solves across rounds, final solve and verifier, with dense storage quadratic in basis dimension plus candidate workspaces. Calibrate on measured stages, not cake’s 10-second whole-batch receipt.

For either method use \(d=y-y_{\rm ref}\), \(U=2u(d)+\) justified absolute bounds counted once; propagate shared inputs jointly or conservatively bound correlations. Never inflate \(U\) by observed model error. Pass if \(|d|+U\le\epsilon\); miss if \(|d|-U>\epsilon\); otherwise unresolved. Preserve raw differences, verification, ancestry, fits, exposure and delivery separately. Expand schema use only after isolation and interpretation checks pass. Extend a physical method to another cell of **that observable** only on a verified, cap-delivered, target-excluded pass versus a similarly qualified null miss. Two passes favor the cheaper delivered route, not an accuracy advantage; absent a demonstrated cost difference retain both without preference. Unresolved ancestry, null or verification establishes no advantage. Otherwise narrow to enumerated demonstrated uses. Neither repeat hosts nor duplicate observations enlarge coverage.

VERDICT: REVISED


===== OTHER SIDE'S ATTACK ON YOUR PLAN =====
I would freeze the six-cell roster. I would not freeze the promotion rule as written. One scoring conflict remains, and the proposed remote command can report success without evaluating a cell.

**BLOCKING — the exposure disclosure and the accuracy rule give different verdicts.** The revision correctly says the neutral-He discrepancy was public before tolerance selection. The [upstream comparison, lines 280–286](../../../../nuclear/upstream/changes-cb149d3-to-d2bda8d.md#52-routes-to-roster-items-13), gives both its sign and approximate size. The [scorer policy](../../../../nuclear/policy/README.md) says to record post-comparison tolerance selection as `posthoc-tolerance`. `nuclear/policy/score.py:126–132` then sets `prereg="violated"`; lines 39–46 return `invalid` **before** testing the residual. This is intentional: `test_score.py:33–37` requires `invalid` and `known-data` even for a synthetic *exact match*. The proposed “pass if …; miss if …” omits that gate. Two graders could follow the plan and disagree on whether the same row can support expansion.

Freeze the exposure classification **per case and method**, before dispatch. An independently inherited use requirement is defensible: H already had a 1 GHz budget. But inheriting that H line budget for *neutral first ionization* is a choice; cite a rule that predates the public comparison if claiming it was predetermined for that observable. Otherwise retain \(d,U,\epsilon\) and the descriptive in/out-of-band result, mark formal accuracy `invalid` for post-comparison tolerance selection, and give it no promotion vote. Do the same audit for **0.01 fm**: M03 blob `8b1e2447`, lines 1274 and 1278, prints the helium radii beside experimental comparators. Those comparators are not the new muonic grader rows, but the scale of agreement was not hidden. Public data alone do not invalidate a replay; it is the timing of **threshold selection** that matters. A later enclosure can verify a calculation, not repair that timing.

**BLOCKING for delivery, not for the formulas — require a result, not just exit zero.** The Python snippet is executable locally. But [`tools/ilk-remote`](../../../../tools/ilk-remote) lines 75–82 and 111–118 sync the working tree and execute the remote command with stdin from `/dev/null`. Passing `python3 -I -B -` with the proposed local heredoc to that launcher can therefore execute an **empty program successfully**. The synced tree also contains the grader data; `-I` is not filesystem or network isolation. Neither two zero exits nor two matching empty outputs constitute parity.

Stage a hashed worker **file**, invoke it by path with one case/method packet, and require a receipt for each expected output key, with unit, input digest, finite hex value and independent rational check. Fail qualification if the worker receives an empty packet, can read the grader table, or ignores a changed synthetic input that its formula uses. The last test matters because the revised snippet hardcodes all three constants. Run the isolation and watchdog probes on each host; fetch the receipts explicitly. No new numerical method is needed. The [worker-pool evidence](../../../../.tasks/task-nuclear-worker-pool.md) establishes portability of the H starter, not of this worker or the radius verifier.

**MINOR — define “cheaper” for two passing routes.** A method can have less gas but greater wall time, or lower peak memory but higher setup cost. The reversal can depend on the number of requested outputs. Either register a representative workload and a primary cost metric now, or prefer a route only when it is no worse on every applicable measured cost and demonstrably better on one. Otherwise report the tradeoff. In particular, unknown dense-library gas is not zero.

**What survives the attack.** [Kandula et al., v1, 15 September 2011](https://arxiv.org/abs/1109.3228v1) explicitly derive **one** ionization energy from two measured lines; the revision counts it correctly. It also keeps the two He⁺ theory rows out of the empirical tally and the evaluated ⁶He half-life out of the miss column. I withdraw the earlier objections about the radius null, basis selection and scalar gas cap: the revision uses `mud.rd` subject to ancestry, covers M03’s 22 rounds of discrete selection and both expectations, and makes the radius wall/memory gates explicit. The [cake receipt](../../../../nuclear/upstream/replay/cb149d3/cake/trefoil_03_part2_fewbody_quantum_a1_to_a5.receipt.txt) supports a ten-second batch run, not an enclosure. Leaving those cells open costs no evidence. I did not run either host or compute any new residual.

VERDICT: BLOCKING