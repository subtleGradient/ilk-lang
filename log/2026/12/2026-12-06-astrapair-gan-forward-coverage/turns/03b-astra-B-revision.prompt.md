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

1. **Nuclear unlock — conceded and fixed.** Only a verified **M03** deuteron accuracy pass with binding and parity can unlock M03 radius diagnostics. An AV18 pass cannot substitute. Fallback eligibility is a separate decision.
2. **Schema test — conceded and fixed.** Test the normalized observable and the grader’s output, not just lossless parsing. Substituting the width for the excitation must fail; stable, censored and unknown must remain distinguishable after grading.
3. **Worker limits — conceded and fixed.** The inventory allows 90 seconds per command; `starter` runs hydrogen only. Use a new helium payload and fresh receipts. The worker task is done, but the nuclear pilot remains in progress. I did not verify live reachability.

### Revised plan

**Freeze six cells; run neutral ⁴He first ionization as the sole new empirical comparison.** The two He⁺ intervals test the atomic contract against theory. The two nuclear radii have experimental references but cost-blocked implementations. The ³H lifetime has an evaluated reference but no forward method. No new residual was computed to select these cells.

Freeze `63bcc0c:nuclear/data/refs.toml`, upstream source blobs, expressions, input allowlists, tolerances and implementation hashes before scoring. Reject missing or non-`verified` reference entries. Only the grader reads targets. Verification establishes the quotation, not independence. H-A6’s exposed 4/12-gas misses remain development evidence; clean D transfer still needs an adjustment excluding A5 and its descendants. H plus the measured isotope shift is not a second D observation.

| Cell | Observable, reference and acceptance |
|---|---|
| ³He⁺ and ⁴He⁺, separately | Positive field-free \(1S_{1/2}\to2S_{1/2}\) interval divided by \(h\), in Hz, not the drive frequency; source centroid for ³He. Carry H’s **1 GHz** tolerance. `he3plus.1s2s` and `he4plus.1s2s` are Yerokhin et al. (2019), Table VIII, **theory only**; their printed uncertainties omit the H-derived Rydberg scale. Reopen each empirical cell for a pinned independent absolute interval with matched centroid, uncertainty and ancestry. A measured isotope difference opens one difference cell, not two absolutes. |
| Neutral ⁴He | Positive threshold from \(1\,{}^1S_0\) to ground-state ⁴He⁺ plus a free electron at rest, divided by \(h\); **1 GHz**. `he4.ie`: [Kandula et al., 2011 v1](https://arxiv.org/abs/1109.3228v1), **5,945,204,212(6) MHz**. Two measured transitions and calculated upper-state binding energies yield **one** experimental threshold. Audit that reduction, comb-order assignment and shared constants; ASD unit variants add no observation. `he4.ie_theory` is a literature comparator, not an executable method. The upstream comparison is already public. |
| ³He and ⁴He nuclei, separately | Positive ground-state rms **charge** radius, not matter radius. Grade against `muhe3.rh` and `muhe4.ralpha`, original muonic measurements with structure-theory extraction. Audit extraction ancestry; do not recount their difference or updated extractions. **0.05 fm** is an exposed development tolerance. No qualified conventional solver registered. |
| ³H ground state | Natural **half-life**, not mean life. `nubase20.h3.halflife` is the NUBASE2020 evaluation, **12.32(2) y**. Reserve **0.1 y**; no forward inputs or accuracy score. Reopen for a runnable decay model with normalization and matrix-element ancestry excluding this lifetime. A target-normalized rate is fit-only. |

**Atomic calculations.** For either ion, the literal upstream infinite-mass null is \(3cR_\infty\); it contains no isotope dependence. The conventional reduced-mass baseline divides by \(1+1/q\). Allow only `codata22.cRinf`, plus `codata22.mh_me` or `codata22.malpha_me` respectively for the reduced-mass calculation.

For neutral He allow only `codata22.Eh_Hz` and `codata22.malpha_me`. Execute each method separately:

```sh
for coefficient in 217/256 1157/1280; do
  python3 -c 'import sys
a,b=map(float,sys.argv[1].split("/"))
H=6.5796839204999e15; q=7294.29954171
print((a/b)*(H/(1.+1./q)))' "$coefficient"
done
```

The conventional screened-product threshold uses \((2-5/16)^2-2=217/256\); the upstream coefficient adds the correlation ansatz from `d2bda8d:Continuum Mechanics/Cheat Sheet - Condensed.tex:4044–4064`. Each forward call executes three divisions, one addition and one multiplication. Neither call fits the target at runtime; that does **not** establish target-free historical selection. Register a separate additive offset fitted to `he4.ie` as a saturated control with zero remaining test groups. If both fixed formulas pass, two methods met one tolerance on one observation; the correlation term was not necessary to pass.

**Nuclear decision.** Apply the [deuteron contract](../../../../nuclear/cases/D-Bd-cal-v1/contract.md). Unlock a radius *diagnostic*, not a delivery claim, only if `method == M03 && binding_verified && parity_verified && accuracy == pass` at 1 keV. Unknown eigensolver gas stays unknown. A margin straddling the accuracy boundary is unresolved even when binding is certain. Missing verification, nonbinding, sign ambiguity, a miss or missing parity gives no unlock. Use evaluated mass closure only if **neither** scheduled host obtains a locally verified M03 enclosure; even one such enclosure prevents substitution. Mass closure never unlocks radii.

Do not dispatch literal M03 for cap qualification. In blob `8b1e2447` the S–S block alone costs at least \(S^2\,28PB\,2(4+4)\) gas for divisions and square roots. For `(S, permutations, pair blocks)` of `(175,2,5)` and `(114,4,10)` the respective bounds are **137,200,000** and **232,888,320**, already above \(10^8\). Cake’s rounded triton, helion and alpha stdout establishes execution, not radius accuracy, enclosures or isolated costs.

After unlock, reopen delivery for a cheaper frozen implementation preserving the operator, embedded bank, charge terms and basis procedure—not the LOCV alternative. Charge setup and disclose bank fits and empirical moments. For ⁴He verify all 22 selections from 44 candidates per round; a seed fixes candidates, not selection. For both verify retained ranks, spectral cutoffs, kinetic floors, independent assembly, lowest-state isolation and both radius expectations. Require an enclosing radius interval ≤0.002 fm wide; an unchecked selected basis gives only a conditional result. Leave binding open for a separate total-\(B=-E_0\) contract with verified threshold, AME per-nucleon conversion and atomic-electron correction or bound.

**Schema holdout.** Withhold three public rows from adapter development, not from historical knowledge: `ame20.li6.atomic_mass` must normalize to **6015122.88742 ± 0.00155 micro-u**; `nubase20.li6.halflife` to `stable`, not measured infinity; `levels.6li.e2` to adopted \(0^+,T=1\) excitation **3562.88 ± 0.1 keV** above ground (ENSDF cutoff 23-Aug-2001). Reject substitution of the row’s **8.2 eV width**, even after unit conversion. After grading, require distinct `stable`, `lower-limit` (synthetic; retain direction and supplied confidence), and `unknown` (null) records, none with a symmetric residual. Upstream already discusses ⁶Li; this tests schema transfer only.

**Delivery and decision.** Freeze now; release replay evidence only after both task blockers close. Use a fresh bounded helium payload on tosh and cake, not `starter`; require atomic outputs within 10 Hz of independent rational evaluation and each other. One thread, effective 90 s/command, 300 s and 512 MiB per coverage batch per host. Preserve missing, partial and timed-out attempts; never substitute gold. Record source hashes, primitive counts, setup, cold and three warm unmetered timings and peak RSS. Cap setup plus one forward evaluation at \(10^8\) gas per method; opaque work precludes cap certification. Estimate scalar time from startup plus measured cost per row, with constant streaming workspace. For nuclear work budget pair-block assembly separately from \(O(K^3)\) dense solves and \(8K^2\) bytes per dense matrix plus temporaries; benchmark matching synthetic dimensions before dispatch.

For either route use \(d=x-y,\ U=2u(d)+\sum b\), propagating covariance or bounding it conservatively, counting numerical and reduction errors once. Pass if \(|d|+U\le\epsilon\), miss if \(|d|-U>\epsilon\), otherwise unresolved; unknown margin cannot certify either. Separate accuracy from unsupported methods, invalid replay, exposure, fitting and delivery. Expand empirical claims only to enumerated, reproduced, cap-qualified, non-target-fitted passes with audited ancestry, as **known-data results**. If only schema and theory checks transfer, expand the contract and narrow the physics claim.

VERDICT: REVISED


===== OTHER SIDE'S ATTACK ON YOUR PLAN =====
**Freeze the six-cell roster.** Neutral ⁴He first ionization is the only new cell with both an executable forward calculation and an experimental target. The two He⁺ intervals test the contract against theory; the two charge radii have experimental references but no cap-qualified calculation; the ³H half-life has an evaluated reference but no registered forward method. None of those last five is an empirical miss.

I checked all 14 named target, comparator, fixture and atomic-input IDs in `63bcc0c:nuclear/data/refs.toml`; all are present and marked `verified`. [Kandula et al., v1, 15 September 2011](https://arxiv.org/abs/1109.3228v1) explicitly distinguish the two measured transition frequencies from the **one derived ionization threshold**. On the nuclear side, cake’s [10-second M03 receipt](../../../../nuclear/upstream/replay/cb149d3/cake/trefoil_03_part2_fewbody_quantum_a1_to_a5.receipt.txt) is for the whole suite. Fast wall time does not disprove the gas objection: the two calls on the full S–S block at [M03 lines 584–589](../../../../repos/asymmetric-tensor/Nuclear%20Geometry/trefoil_03_part2_fewbody_quantum_a1_to_a5.py#L584) alone yield the stated lower bounds of 137,200,000 and 232,888,320 under the source-operation schedule. That rules out delivery under this cap, not physical accuracy.

**MINOR — turn “if both fixed formulas pass” into a grader alarm.** Exact-fraction arithmetic gives `1157/1280 − 217/256 = 9/160`. The two neutral-He outputs therefore differ by \((9/160)H/(1+1/q)\), far more than twice the 1 GHz tolerance using only the permitted inputs. By the triangle inequality, no single threshold can pass both methods with nonnegative margins. This check needs no experimental value or new residual. If the grader reports two passes, investigate coefficient dispatch, units and method IDs before publishing either. Likewise, the 10 Hz parity test compares **the same method** across hosts and against its own rational evaluation, never the two methods against each other.

**MINOR — distinguish “no enclosure” from “no receipt.”** Suppose cake returns a completed M03 attempt without an enclosure and tosh disconnects before fetching its manifest. That does **not** authorize mass closure. The adopted [fallback implementation](../../../../nuclear/cases/D-Bd-cal-v1/evidence.py#L108) requires an authenticated scheduled forward attempt on *each* host and no local enclosure on either. Invoke that predicate rather than counting enclosure files. B already adopts the contract, so no change of roster or unlock rule is necessary.

**MINOR — retain the observable kind outside the scalar grader.** The [scorer](../../../../nuclear/policy/score.py#L30) parses numbers even when `applicable=False`; passing `"stbl"` as a reference raises an error, while passing null alone loses the distinction from unknown. Keep the typed record, give the scalar scorer null numeric fields for non-scalar cases, and assert on the **joined final receipt** that stable, lower bound and unknown remain distinct. This makes B’s proposed schema test executable without changing the accuracy rule.

The principal trust risk is reporting “six cells tested” as six independent physics comparisons. B’s enumerated outcomes avoid that. I did not verify current host reachability or a completed nuclear enclosure, and computed no new physical residual. The plan is ready to freeze, not to report as delivered.

VERDICT: NO-BLOCKING-OBJECTIONS