You are side A (astra-A); the other side is astra-B.

ROLE: synthesizer. Below is the QUESTION and both sides' final plans plus the last attacks. Write the
single plan both sides could act on: keep what survived attack, drop what did not, and where they still disagree,
choose with a reason and list the disagreement under a final heading "Open disagreements". The result must stand
alone as the deliverable. End with the line: VERDICT: SYNTHESIS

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



===== PLAN A (astra-A) =====
**Objection ledger**

- **Fitted-control key — conceded and fixed.** Schedule exactly six atomic case/method keys per host. The neutral-He fit is **not scheduled**: no target packet, coefficient, receipt or agreement claim.
- **Launcher cost — conceded.** Charge one interpreter launch and packet round trip per evaluation, including warm repeats. The cake M03 timing is not a verifier estimate.
- **Verification scope — conceded.** Use rational arithmetic and hexadecimal parity for atomic outputs; use branch verification and a bounded radius interval for M03. Neither test reverses prior exposure.

**Decision: expand the contract to six observables, not the prediction claim.** H-A6’s 4- and 12-gas forms both missed 1 GHz. The clean D branch requires an adjustment demonstrably excluding the isotope-shift observation; adding the shift to H does not create another measurement. M03 printed ³H, ³He and ⁴He energies and radii beside comparators. Keep these development results. No new residual was calculated for this plan.

| Forward cell(s) | Frozen methods, comparison and reopening condition |
|---|---|
| ³He⁺ and ⁴He⁺, separately | Positive rest-frame \((E_{2S}-E_{1S})/h\), Hz; ³He⁺ spin centroid, not one hyperfine component or one photon’s frequency. Compare upstream isotope-invariant Bohr and conventional reduced-mass forms to `he3plus.1s2s` and `he4plus.1s2s` (Yerokhin et al., 2019, Table VIII). Public theory checks at the inherited 1 GHz budget; empirical accuracy **not applicable**. The theory’s H-derived Rydberg scale is excluded from its quoted uncertainties. Reopen each with a pinned independent measured frequency, matching reduction and uncertainty. No third isotope-shift score. |
| Neutral ⁴He | Positive first ionization energy divided by \(h\), MHz, from \(1\,{}^1S_0\) to ⁴He⁺(1S) plus a resting free electron. Conventional screened-orbital null versus the `d2bda8d` correlation ansatz. `he4.ie` = 5945204212(6) MHz: [Kandula et al., v1, 15 Sep 2011](https://arxiv.org/abs/1109.3228v1) derive **one** threshold from two measured lines and calculated upper-state bindings. ASD repeats it. The [prior comparison](../../../../nuclear/upstream/changes-cb149d3-to-d2bda8d.md#52-routes-to-roster-items-13) predates the 1000 MHz tolerance: descriptive only, formal accuracy **invalid for both**. The unscheduled alternative \(k_{\rm fit}=10^6 I_{\rm ref,MHz}/(rE)\) would be target-adjusted, not a third forward method. Reopen empirical testing on independent evidence under the already frozen requirement. |
| ³He and ⁴He, separately | Positive ground-state rms **charge** radius, fm. Original `muhe3.rh` (Schuhmann et al., 2025) and `muhe4.ralpha` (Krauth et al., 2021) are muonic-shift extractions with nuclear theory, not direct lengths. Conditional paired comparison: M03 correlated Gaussians versus the invariant null returning only `mud.rd` (2016 extraction). Audit both ancestries. The [printed comparisons](../../../../nuclear/upstream/history-light-results.md#p-d-and-helium-where-the-numbers-enter) exposed the agreement scale even though the grader rows differ. Both methods: 0.01 fm descriptive only, formal accuracy **invalid** if compared. No LOCV substitution. A certificate reopens numerical verification; a fresh independent test is needed for physical-method credit. |
| ⁶He | Ground-state natural **half-life**, not width or mean life. `nubase20.he6.halflife` = 806.92(24) ms is a finite NUBASE2020 evaluation. Neither route has a registered calculation: unsupported, accuracy not applicable, no solver inputs. Reopen at 10 ms with a pinned lifetime calculation, target-excluded normalization and numerical bound. |

**Atomic delivery manifest.** Use only verified rows of the [pinned references](../../../../nuclear/data/refs.toml). `E` is the normalized decimal Hz string from `codata22.Eh_Hz`; `M` is the dimensionless `codata22.mh_me` for `he3ion`, `codata22.malpha_me` otherwise. No `M` for `bohr`. Supervisor verifies IDs, values and packet hashes against the manifest. Stage the following as `forward/atom.py`; its six allowed pairs are exactly the required scientific outputs:

```python
import hashlib, json, math, pathlib, sys
raw = pathlib.Path(sys.argv[1]).read_bytes()
p = json.loads(raw)
c, m = p["case"], p["method"]
ion = c in ("he3ion", "he4ion") and m in ("bohr", "reduced")
neutral = c == "he4neutral" and m in ("screened", "sheet")
if not (ion or neutral): raise ValueError("unexpected key")
if set(p) != ({"case","method","E"} | (set() if m=="bohr" else {"M"})):
    raise ValueError("unexpected fields")
E = float(p["E"])
if m != "bohr":
    M = float(p["M"])
    r = M/(1.0+M)
if ion:
    y, unit = 1.5*E*(1.0 if m=="bohr" else r), "Hz"
else:
    k = 217/256 if m=="screened" else 1157/1280
    y, unit = k*r*E/1e6, "MHz"
if not math.isfinite(y): raise ValueError("nonfinite")
print(json.dumps([c,m,hashlib.sha256(raw).hexdigest(),unit,y.hex()]))
```

Here \(217/256=(2-5/16)^2-2\); the sheet adds \(9/160\). Register worker, coefficient setup, grader, runtime, exposure, packet and schedule hashes before dispatch. Honor the [forward-task blockers](../../../../.tasks/task-nuclear-forward-coverage.md): worker pool done, nuclear pilot still in progress. After release use fresh attempt paths on tosh and cake:
`tools/ilk-remote --lane "$attempt" --no-merge --fetch "$out" "$host" -- forward/run "$attempt" "$out"`.
Stage that supervisor before registration. Isolate each `python3 -I -B /worker/atom.py /input/packet.json` from network, grader and synced worktree. Qualify with denied grader access, malformed packets, synthetic input perturbations and watchdog kill. Check every fetched key once per registered trial, digest, unit and finite hex; require agreement within eight ulps of independent exact-rational evaluation and identical atomic hex across hosts. Preserve missing/failed receipts; no gold fallback.

**Conditional nuclear dispatch.** Only an enclosed, binding M03 deuteron calibration pass with required two-host parity under the [pilot contract](../../../../nuclear/cases/D-Bd-cal-v1/README.md) schedules the two radius pairs. Missing enclosure or parity, ambiguous sign, nonbinding, miss or mass-closure fallback schedules neither pair. Extract only ground-state source, embedded bank and literals from M03 blob `8b1e2447`; exclude comparisons. Freeze seed and generator. Verify basis choices (including ⁴He’s 22 rounds of 44 candidates) or enclose all ambiguous branches; independently bound assembly, overlap cutoff, kinetic floor, isolated normalized ground state, both expectations and final charge-radius square root. Require overlapping host enclosures, each **full width ≤0.001 fm**; report endpoints even if too wide. This verifies the discrete calculation, not the physical model. Leave each failed isotope open. Defer binding until energy verification and bare-nuclear versus AME atomic conventions are frozen.

**Schema holdout.** Reserve three public rows from reader development: `ame20.li7.atomic_mass` = 7016003.43426(450) micro-u (neutral atomic mass); `levels.7li.e2` = 4630(9) keV (ENSDF adopted \(7/2^-\) excitation, cutoff 23-Aug-2001; reject width substitution); `nubase20.li7.halflife` = `stbl`, not measured infinity. Require exact units, uncertainties, quotes and kinds. Synthetic bound and unknown fixtures retain inequality and null respectively, neither scalar-scoreable. Lithium overlaps upstream by nuclide; this checks interpretation, not prediction.

**Cost and scoring.** One CPU thread, 90 s/stage, 300 s/batch/host, 512 MiB peak including verifier; timeout leaves verification open. Record setup, cold and three cache-warm launches, verification, end-to-end time and peak memory separately. For \(n\) serial launches estimate fixed supervisor cost plus \(n(t_{\rm launch}+t_{\rm packet}+t_{\rm eval}+t_{\rm receipt})\), plus verification; stream receipts for constant worker workspace. Atomic kernel plus coefficient setup cap: 100 gas/output under the [meter schedule](../../../../nuclear/working-decisions.md). Radius work adds candidate assembly and repeated cubic solves with quadratic matrix storage; measure verifier overhead separately. The [10 s M4 receipt](../../../../nuclear/upstream/replay/cb149d3/cake/trefoil_03_part2_fewbody_quantum_a1_to_a5.receipt.txt) covers the whole unverified script, not certification or peak memory. No radius gas gate; opaque work remains unknown.

Apply the [same scorer](../../../../nuclear/policy/score.py) to both routes. After applicability and invalidity gates, \(d=y-y_{\rm ref}\), \(U=2u(d)+\) justified absolute bounds, including numerical error once. Propagate shared inputs jointly or conservatively. Pass if \(|d|+U\le\epsilon\), miss if \(|d|-U>\epsilon\), otherwise unresolved; unknown \(U\) cannot pass. Expand contract use only on enumerated reader and delivery successes. Expand physical-method use only on a delivered, verified, target-excluded empirical pass versus a qualified null miss under a prospective requirement; none of today’s six can cast that vote. If both pass, prefer one on cost only for demonstrated same-host, same-workload dominance. Otherwise narrow to demonstrated uses. Neither host repeats nor shared observations add independent evidence. No host was qualified or scored this turn.

VERDICT: REVISED


===== PLAN B (astra-B) =====
### Objection ledger

- **Two neutral-He passes — conceded.** Exact arithmetic gives \(1157/1280-217/256=9/160\). With the permitted constants, the outputs differ by more than twice the 1 GHz tolerance, independently of the target. Two passes invalidate the grading run. The 10 Hz replay check compares each method only with itself.
- **Missing enclosure versus missing receipt — conceded.** Use the sealed-batch `fallback(batch)` predicate, not a count of enclosure files. A disconnected host with no authenticated forward receipt cannot authorize substitution.
- **Stable versus null — conceded.** Keep the typed observable alongside the scalar score. Test their joined receipt: `not-applicable` is a scoring status, not a synonym for stable, censored or unknown.

### Revised plan

**Freeze six cells. Run neutral ⁴He first ionization as the sole new empirical comparison.** Two He⁺ intervals test transfer against theory; two nuclear charge radii have experimental references but no cap-qualified solver; one unstable-nuclide half-life has an evaluated reference but no registered forward method. None of those five gaps is an empirical miss.

Freeze the implementation hashes, expressions, input allowlists, conventions, tolerances and `63bcc0c:nuclear/data/refs.toml` before comparison. Reject absent or non-`verified` IDs. Give each forward process only its allowed inputs; keep target lookup in the grader, except for an explicitly separate fitted control. Verification establishes what a source says, not independence. No new physical residual was calculated to select this roster.

| Cells | Contract, reference and opening condition |
|---|---|
| ³He⁺ and ⁴He⁺, separately | Positive field-free \(1S_{1/2}\to2S_{1/2}\) energy interval divided by \(h\), in Hz, not the drive frequency; source centroid for ³He. Carry the **1 GHz** tolerance. `he3plus.1s2s` and `he4plus.1s2s` are **theory only** (Yerokhin et al., 2019, Table VIII); their printed errors exclude the H-derived Rydberg scale. Reopen either empirical cell for a pinned independent absolute measurement with matched centroid, uncertainty and ancestry. An isotope difference opens one difference cell, not two absolutes. |
| Neutral ⁴He | Positive threshold from \(1\,{}^1S_0\) to ground-state ⁴He⁺ plus a free electron at rest, divided by \(h\); **1 GHz**. `he4.ie`: [Kandula et al., v1, 15 Sep 2011](https://arxiv.org/abs/1109.3228v1), **5,945,204,212(6) MHz**. Two measured transitions plus calculated upper-state binding energies yield **one experimental threshold**. Audit reduction, comb-order assignment and shared constants. ASD unit variants add no observation; `he4.ie_theory` is a literature comparator, not an executable method. |
| ³He and ⁴He nuclei, separately | Positive ground-state rms **charge** radius in fm, not matter radius. `muhe3.rh` and `muhe4.ralpha` are the original radii extracted from measured muonic transitions using structure theory. Audit extraction ancestry; do not recount their difference or later extractions. **0.05 fm** is an exposed development tolerance. Reopening gates below. |
| ³H ground state | Natural **half-life**, not mean life. `nubase20.h3.halflife` is the NUBASE2020 evaluation, **12.32(2) y**. Reserve **0.1 y**; no forward inputs or accuracy score now. Reopen for a runnable model whose rate normalization and matrix element exclude this lifetime. A target-normalized rate is fitted. |

**Atomic methods.** For either ion the literal upstream infinite-mass null is \(3cR_\infty\), using only `codata22.cRinf`; it cannot distinguish isotopes. The conventional reduced-mass baseline divides by \(1+1/q\), adding only `codata22.mh_me` or `codata22.malpha_me`, respectively. H-A6’s 4/12-gas misses are development evidence. Clean D transfer still requires an adjustment excluding A5 and its descendants; adding the measured shift to H does not supply another observation.

For neutral He allow only `codata22.Eh_Hz` and `codata22.malpha_me`. Execute separately, in the order conventional screened product, then upstream correlation ansatz:

```sh
for coefficient in 217/256 1157/1280; do
  python3 -c 'import sys
a,b=map(float,sys.argv[1].split("/"))
H=6.5796839204999e15; q=7294.29954171
print((a/b)*(H/(1.+1./q)))' "$coefficient"
done
```

The first coefficient is \((2-5/16)^2-2\); the second adds the term in `d2bda8d:Continuum Mechanics/Cheat Sheet - Condensed.tex:4044–4064`. Each call costs three divisions, one addition and one multiplication (14 arithmetic gas before setup). Neither fits at runtime; historical selection is exposed. Fit a separate additive offset to `he4.ie` as a saturated control with zero remaining test groups. If both **fixed** methods pass, quarantine both receipts and check units, dispatch and method IDs.

**Nuclear branch.** Follow the [deuteron contract](../../../../nuclear/cases/D-Bd-cal-v1/contract.md). Unlock M03 radius diagnostics only for verified **M03** binding, parity and an enclosure-backed accuracy pass at 1 keV. AV18 success, nonbinding, ambiguous sign, miss, unresolved margin or missing verification does not unlock them. Evaluated-mass closure is calibration only: [the fallback predicate](../../../../nuclear/cases/D-Bd-cal-v1/evidence.py#L108) requires the sealed schedule, an authenticated forward attempt on **each** host and no locally verified M03 enclosure on **either**. Fallback never unlocks radii.

Do not dispatch literal M03 for delivery. In blob `8b1e2447` the S–S block alone requires at least \(S^2\,28PB\,2(4+4)\) gas for divisions and square roots: **137,200,000** for helion and **232,888,320** for alpha. Both exceed \(10^8\). Cake’s rounded triton, helion and alpha energies/radii establish execution, not enclosures or isolated costs.

After unlock, require a cheaper registered implementation preserving the operator, embedded bank, charge terms and basis procedure; no LOCV substitution. Disclose bank fits and empirical moments. Verify independent assembly, rank cutoffs, kinetic floors, lowest-state isolation and both radius expectations; for alpha verify all 22 selections from 44 candidates per round, not just the seed. Require an enclosing radius interval ≤0.002 fm wide. Leave binding open for a separate total-\(B=-E_0\) contract with verified threshold, AME per-nucleon conversion and atomic-electron correction or bound.

**Schema holdout.** Withhold three public ⁶Li rows from adapter development. Require `ame20.li6.atomic_mass` → **6015122.88742 ± 0.00155 micro-u**; `nubase20.li6.halflife` → **stable**, not measured infinity; `levels.6li.e2` → adopted \(0^+,T=1\) excitation **3562.88 ± 0.1 keV** above ground (ENSDF cutoff 23-Aug-2001). Substitution of its 8.2 eV width must fail even after unit conversion. For stable, synthetic lower-limit and unknown fixtures, pass null numeric fields and `applicable=False` to the [scalar scorer](../../../../nuclear/policy/score.py#L30). Assert distinct kinds in the joined receipts, retained limit value/direction/confidence where supplied, and no symmetric residual. Upstream already discusses ⁶Li; these are schema checks, not blind physics tests.

**Delivery and decision.** Freeze now; execute coverage after both task blockers close. The worker task is done, the nuclear pilot in progress; live reachability and an enclosure were not verified here. Use fresh helium payloads on tosh and cake, not the hydrogen `starter`. Require each atomic method within 10 Hz of its own independent rational evaluation and its counterpart across hosts. One CPU thread, 90 s/command, 300 s and 512 MiB per host batch; no gold substitution. Preserve partial attempts. Record setup and primitive counts, cold and three warm unmetered timings, peak RSS and host identity. Cap setup plus one evaluation at \(10^8\) gas per method; opaque work cannot certify delivery. Estimate streamed scalar time as startup plus measured per-row time, constant workspace. For nuclear estimates count pair-block assembly and basis trials separately from \(O(K^3)\) dense solves and \(8K^2\) bytes per binary64 matrix plus temporaries; benchmark matching synthetic sizes first.

For both routes use \(d=x-y,\ U=2u(d)+\sum b\), propagating covariance or bounding it conservatively without double counting. Pass if \(|d|+U\le\epsilon\); miss if \(|d|-U>\epsilon\); otherwise unresolved. Unknown margin cannot certify either. Keep accuracy separate from support, replay validity, fitting, exposure and delivery. Expand empirical claims only to **enumerated, reproduced, cap-qualified known-data passes** with audited ancestry and no target fit. If only schema and theory checks transfer, expand the contract, not the physics claim.

VERDICT: REVISED


===== LAST ATTACK ON A =====
Freeze the six observables. The remaining blocker is in the **list of results required for delivery**, not in the choice of physics. The revised worker can produce the two fixed neutral-He results, but it cannot produce the fitted control the roster names.

**BLOCKING for dispatch — freeze the fitted-control key or explicitly exclude it.** The [revision, lines 14–36](02b-astra-A-revision.md), lists three neutral-He methods. Its packet contract permits `E` and `M` and says “No other physical inputs”; its neutral branch accepts only `screened` and `sheet`. A `fit` packet with `M` reaches `ValueError("unregistered key")`. Thus a supervisor expecting all three results must reject the batch, while one expecting two can declare it complete without testing the control. A file-based worker fixes the previous stdin problem, but not this disagreement over what counts as success.

The cheapest fix is to freeze **six fixed-formula worker keys**: `he3ion` and `he4ion` each crossed with `bohr` and `reduced`, plus `he4neutral` crossed with `screened` and `sheet`. Put the fit in a separately named calibration stage. Its only additional permitted input is `he4.ie`; define \(k_{\rm fit}=I_{\rm ref,MHz}\,10^6/(rE)\), seal that coefficient, then evaluate it through the same neutral output equation. Record the reference dependency, coefficient precision, setup gas and separate receipt; do not expose the target to either fixed method. Alternatively register the fit as **not scheduled**, with no delivery or agreement claim. Either choice meets the planning need; leaving it to the supervisor after registration does not. Under the [scorer](../../../../nuclear/policy/score.py), the current fitted comparison is both `fitted` in provenance and `invalid` in formal accuracy because the tolerance was chosen post hoc.

**MINOR — estimate cost for the launcher actually specified.** `python3 -I -B /worker/atom.py /input/packet.json` starts an interpreter, reads and hashes one packet, emits one record and exits. For \(n\) such launches the time estimate is \(n(t_{\rm launch}+t_{\rm packet}+t_{\rm eval}+t_{\rm receipt})\), plus fixed supervisor and qualification costs. It is not one startup plus \(n\) warm arithmetic evaluations. Record end-to-end time as well as kernel time; use the latter for a persistent batch worker only if that worker is implemented and measured. The [cake receipt](../../../../nuclear/upstream/replay/cb149d3/cake/trefoil_03_part2_fewbody_quantum_a1_to_a5.receipt.txt) is similarly specific: ten seconds for the **whole unverified M03 script** on an M4, no verifier time or peak RSS. There is no evidence there that a radius certificate fits 90 seconds or 512 MiB. The proposed timeout-and-leave-open branch is appropriate.

**MINOR — scope the verification tests by output type.** Exact rational evaluation within eight ulps and matching hexadecimal scalars are reasonable atomic checks. They are not the oracle for an M03 radius: its worker selects a basis, diagonalizes matrices and takes a square root. For the radius receipts keep the discrete-choice and interval checks explicitly separate from the atomic key validator. Register a maximum useful enclosure width if calling the radius *numerically verified to a precision*; otherwise report the actual interval without that claim. An arbitrarily wide enclosure can be mathematically valid and useless at the descriptive 0.01 fm scale. Neither width nor parity repairs exposure.

**What survived falsification.** [Kandula et al., v1, 15 September 2011](https://arxiv.org/abs/1109.3228v1) report two transition frequencies and **one derived ionization energy**; the plan correctly does not count ASD as another experiment. The [pinned He⁺ rows](../../../../nuclear/data/refs.toml) are theory, not missing measurements to be scored as misses. The [M03 stdout, lines 8–12](../../../../nuclear/upstream/replay/cb149d3/cake/trefoil_03_part2_fewbody_quantum_a1_to_a5.out), really does put both helium radii beside comparators. I withdraw the earlier objections on post-hoc tolerance, stdin delivery and cost preference. Keeping the ⁶He half-life unsupported, the ⁷Li rows as reader tests only, and the nuclear branch conditional on an actual M03 deuteron enclosure protects the distinction the intent holder asked for. Completing the atomic worker would establish contract coverage, not six predictive successes.

I checked the files and published neutral-He abstract; I did not qualify either host or compute a new residual.

VERDICT: BLOCKING


===== LAST ATTACK ON B =====
**Freeze the six-cell roster.** Neutral ⁴He first ionization is the only new cell with both an executable forward calculation and an experimental target. The two He⁺ intervals test the contract against theory; the two charge radii have experimental references but no cap-qualified calculation; the ³H half-life has an evaluated reference but no registered forward method. None of those last five is an empirical miss.

I checked all 14 named target, comparator, fixture and atomic-input IDs in `63bcc0c:nuclear/data/refs.toml`; all are present and marked `verified`. [Kandula et al., v1, 15 September 2011](https://arxiv.org/abs/1109.3228v1) explicitly distinguish the two measured transition frequencies from the **one derived ionization threshold**. On the nuclear side, cake’s [10-second M03 receipt](../../../../nuclear/upstream/replay/cb149d3/cake/trefoil_03_part2_fewbody_quantum_a1_to_a5.receipt.txt) is for the whole suite. Fast wall time does not disprove the gas objection: the two calls on the full S–S block at [M03 lines 584–589](../../../../repos/asymmetric-tensor/Nuclear%20Geometry/trefoil_03_part2_fewbody_quantum_a1_to_a5.py#L584) alone yield the stated lower bounds of 137,200,000 and 232,888,320 under the source-operation schedule. That rules out delivery under this cap, not physical accuracy.

**MINOR — turn “if both fixed formulas pass” into a grader alarm.** Exact-fraction arithmetic gives `1157/1280 − 217/256 = 9/160`. The two neutral-He outputs therefore differ by \((9/160)H/(1+1/q)\), far more than twice the 1 GHz tolerance using only the permitted inputs. By the triangle inequality, no single threshold can pass both methods with nonnegative margins. This check needs no experimental value or new residual. If the grader reports two passes, investigate coefficient dispatch, units and method IDs before publishing either. Likewise, the 10 Hz parity test compares **the same method** across hosts and against its own rational evaluation, never the two methods against each other.

**MINOR — distinguish “no enclosure” from “no receipt.”** Suppose cake returns a completed M03 attempt without an enclosure and tosh disconnects before fetching its manifest. That does **not** authorize mass closure. The adopted [fallback implementation](../../../../nuclear/cases/D-Bd-cal-v1/evidence.py#L108) requires an authenticated scheduled forward attempt on *each* host and no local enclosure on either. Invoke that predicate rather than counting enclosure files. B already adopts the contract, so no change of roster or unlock rule is necessary.

**MINOR — retain the observable kind outside the scalar grader.** The [scorer](../../../../nuclear/policy/score.py#L30) parses numbers even when `applicable=False`; passing `"stbl"` as a reference raises an error, while passing null alone loses the distinction from unknown. Keep the typed record, give the scalar scorer null numeric fields for non-scalar cases, and assert on the **joined final receipt** that stable, lower bound and unknown remain distinct. This makes B’s proposed schema test executable without changing the accuracy rule.

The principal trust risk is reporting “six cells tested” as six independent physics comparisons. B’s enumerated outcomes avoid that. I did not verify current host reachability or a completed nuclear enclosure, and computed no new physical residual. The plan is ready to freeze, not to report as delivered.

VERDICT: NO-BLOCKING-OBJECTIONS