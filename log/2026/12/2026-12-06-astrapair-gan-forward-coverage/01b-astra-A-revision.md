<!-- openai/gpt-6.2-astra#high · revise · ses_db2a7b412ffeBefwwX2wZk5Wgq · 79 s -->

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
