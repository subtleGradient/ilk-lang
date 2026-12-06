You are side B (astra-B); the other side is astra-A.

ROLE: auditor. Below is the QUESTION and the SYNTHESIS written by the other side from both plans. Audit it
as an attacker would (falsification, stress test, practical/stakeholder audit), and also check that it did not drop
a correct objection or misrepresent your side's plan. End with exactly one line:
VERDICT: BLOCKING  or  VERDICT: NO-BLOCKING-OBJECTIONS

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



===== SYNTHESIS =====
**Freeze six observables; expand the contract, not the prediction claim.** Schedule six fixed-formula outputs across three atomic cells. Neutral ⁴He first ionization is the only cell ready for comparison with an experimental target, and that comparison is already exposed. Keep two nuclear charge radii conditional and one natural half-life unsupported. No new physical residual was computed to choose this roster.

H-A6’s 4- and 12-gas formulas both missed 1 GHz. Clean D transfer still needs an adjustment excluding the measured H–D shift and its descendants; adding that shift to H does not create a second observation. The [M03 stdout](../../../../nuclear/upstream/replay/cb149d3/cake/trefoil_03_part2_fewbody_quantum_a1_to_a5.out) prints ³H, ³He and ⁴He energies and radii beside comparators. All are development evidence.

### Coverage matrix

Use only `verified` entries from [`63bcc0c:nuclear/data/refs.toml`](../../../../nuclear/data/refs.toml). Verification establishes what the source reports, not independence.

| Cells | Observable and grader reference | Acceptance and reopening |
|---|---|---|
| ³He⁺ and ⁴He⁺, separately | Positive field-free rest-frame \(1S_{1/2}\to2S_{1/2}\) interval divided by \(h\), Hz; source hyperfine centroid for ³He⁺, not a single component or the laser frequency. `he3plus.1s2s`, `he4plus.1s2s`: Yerokhin et al. (2019), Table VIII, **theory only**. | Compare formulas to theory at the inherited 1 GHz tolerance. Account for the H-derived Rydberg scale excluded from the published errors. Empirical accuracy is not applicable until a pinned independent absolute measurement has matching reduction and uncertainty. A measured isotope difference would open one different cell. |
| Neutral ⁴He | Positive first ionization threshold from \(1\,{}^1S_0\) to ⁴He⁺(1S) plus a resting free electron, divided by \(h\). `he4.ie` = 5,945,204,212(6) MHz. [Kandula et al., v1, 15 Sep 2011](https://arxiv.org/abs/1109.3228v1) derive **one threshold** from two measured lines and calculated upper-state bindings. ASD repeats it. | Run both methods. The [published comparison in this repo](../../../../nuclear/upstream/changes-cb149d3-to-d2bda8d.md#52-routes-to-roster-items-13) precedes the 1,000 MHz requirement: report the discrepancy descriptively; formal accuracy **invalid for both**. Reopen with independent evidence under the frozen requirement and audited reduction. |
| ³He and ⁴He nuclei, separately | Positive ground-state rms **charge** radius, fm. `muhe3.rh` and `muhe4.ralpha`: original muonic-transition extractions (Schuhmann et al., 2025; Krauth et al., 2021), not directly measured lengths. | Conditional M03 versus an isotope-invariant null returning only `mud.rd` (2016 extraction). Audit both ancestries. Use 0.01 fm descriptively: prior stdout exposed the agreement scale. A certificate reopens numerical verification, not formal accuracy; a fresh independent comparison is needed for physical credit. |
| ⁶He | Ground-state natural **half-life**, not mean life or width. `nubase20.he6.halflife` = 806.92(24) ms, a finite NUBASE2020 evaluation. | Reserve 10 ms. Neither route has a registered calculation; no forward inputs, no miss. Reopen for a runnable rate with target-excluded normalization and matrix element, and bounded numerical error. |

### Atomic delivery

Freeze exactly `{he3ion,he4ion} × {bohr,reduced}` and `he4neutral × {screened,sheet}`. The following is the proposed Python 3 worker; invoke `python3 -I -B /worker/atom.py /input/packet.json`. The supervisor must check every packet’s keys and decimal strings against the registered input manifest. `scale` is `codata22.cRinf` for ions and `codata22.Eh_Hz` for neutral helium. `q` is `codata22.mh_me` for helion or `codata22.malpha_me` for alpha; omit it for `bohr`. No target enters the worker.

```python
import hashlib, json, math, pathlib, sys
raw = pathlib.Path(sys.argv[1]).read_bytes()
p = json.loads(raw)
c, m = p["case"], p["method"]
ion = c in ("he3ion", "he4ion") and m in ("bohr", "reduced")
if not (ion or (c == "he4neutral" and m in ("screened", "sheet"))):
    raise ValueError("unregistered method")
if set(p) != {"case", "method", "scale"} | (set() if m == "bohr" else {"q"}):
    raise ValueError("unexpected inputs")
s = float(p["scale"])
r = 1.0 if m == "bohr" else 1.0 / (1.0 + 1.0 / float(p["q"]))
if ion:
    y, unit = 3.0*s*r, "Hz"
else:
    k = 217/256 if m == "screened" else 1157/1280
    y, unit = k*r*s/1e6, "MHz"
if not math.isfinite(y):
    raise ValueError("nonfinite")
print(json.dumps([c, m, hashlib.sha256(raw).hexdigest(), unit, y.hex()]))
```

`bohr` is the isotope-invariant upstream null; `reduced` is conventional. The neutral screened-orbital coefficient is \((2-5/16)^2-2\); the `d2bda8d` sheet adds exactly \(9/160\). This separates the two outputs by more than twice the tolerance without consulting the target: two reported passes are a grader error. A saturated alternative would set \(k=10^6 I_{\rm ref,MHz}/(rs)\); it is fitted and **not scheduled**.

### Conditional nuclear delivery

Do not infer an enclosure from rounded stdout. Only an enclosure-backed **M03** deuteron binding pass at 1 keV with required two-host parity under the [pilot contract](../../../../nuclear/cases/D-Bd-cal-v1/contract.md) unlocks radius qualification. AV18 success, ambiguous sign, nonbinding, miss, unresolved margin or missing parity unlocks neither pair. Evaluated-mass fallback requires the [sealed-batch predicate](../../../../nuclear/cases/D-Bd-cal-v1/evidence.py#L108): authenticated scheduled forward attempts on both hosts and no local M03 enclosure on either. Fallback never unlocks radii.

Even after unlock, do not dispatch literal M03 for delivery: the S–S block alone exceeds \(10^8\) gas for each isotope. Require a cheaper implementation preserving blob `8b1e2447`’s ground-state operator, embedded bank, charge terms, generator and basis procedure; exclude printed comparators, disclose calibration and empirical moments, and forbid LOCV substitution. Verify assembly, overlap cutoffs, kinetic floors, isolated normalized ground state, both radius expectations and final square root. Certify basis choices or enclose ambiguous branches, including alpha’s 22 selections from 44 candidates per round. Require overlapping host intervals each of full width ≤0.001 fm. Otherwise retain endpoints and leave that isotope open. Defer total binding until a separate \(B=-E_0\) contract verifies the threshold and converts AME per-nucleon atomic conventions with electron corrections or bounds.

### Schema, resources and decision

Withhold three public rows from adapter development: `ame20.li6.atomic_mass` → neutral atomic mass 6015122.88742(155) micro-u; `levels.6li.e2` → adopted \(0^+,T=1\) excitation 3562.88 ± 0.1 keV (ENSDF cutoff 23-Aug-2001), **not** its 8.2 eV width; `nubase20.li6.halflife` → `stable`, not measured infinity. Check units, uncertainty, quote and kind. Join the typed record to the scalar receipt: stable, synthetic lower limit (retain direction, value and supplied confidence), and unknown must remain distinct with null scalar inputs and no residual. Lithium overlaps upstream; this tests interpretation only.

Freeze hashes of worker, supervisor, grader, sources, packets and schedule before comparison. The [coverage task](../../../../.tasks/task-nuclear-forward-coverage.md) waits for both blockers: worker pool done, nuclear pilot in progress. After release, use fresh `tools/ilk-remote` lanes on tosh and cake; isolate workers from grader, network and worktree. Test denied access, malformed packets and watchdog. Require exact scheduled receipts, atomic results within eight ulps of independent decimal-input rational evaluation and identical same-method hex across hosts. Preserve partial failures; no gold substitution.

One thread, 90 s/stage, 300 s/batch/host, 512 MiB peak including verification. Cap setup plus one forward evaluation at 100 arithmetic gas for atomic formulas and \(10^8\) for nuclear methods under the [meter schedule](../../../../nuclear/working-decisions.md); opaque cost cannot certify delivery. Record primitive counts, setup, cold and three warm unmetered launches, verification, elapsed time and peak memory. Serial atomic time scales as fixed overhead plus \(n(t_{\rm launch}+t_{\rm packet}+t_{\rm eval}+t_{\rm receipt})\) plus verification, with constant streamed worker space. Budget radius assembly by candidate and pair-block counts, dense solves by \(\sum K^3\), storage by concurrent \(8K^2\)-byte matrices plus temporaries. Cake’s 10 s was for the whole unverified M03 suite, not a certificate estimate.

Use the [same scorer](../../../../nuclear/policy/score.py) for both routes. For valid applicable comparisons, \(d=y-y_{\rm ref}\), \(U=2u(d)+\sum b\); propagate shared inputs jointly or conservatively and include numerical bounds once. Pass if \(|d|+U\le\epsilon\), miss if \(|d|-U>\epsilon\), otherwise unresolved; unknown margin certifies neither. Report support, fit, exposure, accuracy and delivery separately. Expand contract use only on enumerated reader and delivery successes. Prefer a physical method over its null only on a verified, cap-qualified, target-excluded empirical pass versus a qualified miss under a prospective requirement. None of today’s six can establish that. Count shared observations once; no host was qualified or scored here.

### Open disagreements

Choose ⁶He over ³H to move beyond the printed M03 trio, and ⁶Li over ⁷Li for the explicit width-substitution test. Keep the tighter descriptive radius scale and enclosure width, but retain the nuclear gas ceiling rather than assuming a certificate is affordable. Omit the fitted dispatch: it consumes a target and adds no test group. These choices fix the workload; none establishes physical accuracy.

VERDICT: SYNTHESIS