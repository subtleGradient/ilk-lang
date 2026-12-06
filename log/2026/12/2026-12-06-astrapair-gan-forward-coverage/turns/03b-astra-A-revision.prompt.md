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

- **Exposure gate — conceded.** The neutral-He comparison predates the 1000 MHz choice; M03 printed both helium radii beside comparators before the 0.01 fm choice. Apply `posthoc-tolerance` to *all methods sharing each of those budgets*. A later enclosure can verify the output, not make the threshold prospective.
- **Remote delivery — conceded.** `tools/ilk-remote` runs the command with stdin from `/dev/null` and syncs the worktree. Use a hashed worker file, an isolated file packet and a validated, fetched result per expected key. Exit zero is insufficient.
- **Cost preference — conceded.** Compare the same batch on the same host. Prefer a route only on demonstrated cost dominance; report tradeoffs and unknowns.

**Freeze six forward cells, not six prediction tests.** H-A6’s 4- and 12-gas formulas both missed 1 GHz. D needs an adjustment demonstrably excluding the isotope-shift observation; adding the shift to H is not independent evidence. M03’s printed ³H, ³He and ⁴He energies/radii are development outputs. I computed no new residual and ran neither host.

| Cells | Contract, comparison and exposure frozen before dispatch |
|---|---|
| ³He⁺ and ⁴He⁺, separately | Positive rest-frame \(1S–2S\) interval divided by \(h\), Hz; spin centroid for ³He⁺, not a hyperfine component or one photon’s frequency. Compare isotope-invariant Bohr and conventional reduced-mass formulas to `he3plus.1s2s`, `he4plus.1s2s` (Yerokhin et al., 2019, Table VIII). Both methods `method/tolerance`: public theory checks at the H line’s 1 GHz budget, **empirical accuracy not applicable**. The theory values share an H-based Rydberg scale excluded from their quoted errors. Reopen each with a pinned independent frequency, matching reduction and uncertainty. No third shift score. |
| Neutral ⁴He | Positive \(I_1/h\), ground \(1\,{}^1S_0\) to ⁴He⁺(1S) plus a resting free electron, MHz. `he4.ie` = 5945204212(6) MHz: [Kandula et al., 2011 v1, §V.A](https://arxiv.org/abs/1109.3228v1) reduce two measured lines using calculated upper-state bindings; one determination, also repeated by ASD. Screened-orbital null, correlation ansatz and fitted control: **formal accuracy invalid**, 1000 MHz descriptive only ([prior comparison](../../../../nuclear/upstream/changes-cb149d3-to-d2bda8d.md#52-routes-to-roster-items-13)). The fit alone may set its coefficient from `he4.ie`; mark target-adjusted and charge setup. |
| ³He and ⁴He, separately | Positive ground-state rms **charge** radius, fm. `muhe3.rh` (Schuhmann et al., 2025) and `muhe4.ralpha` (Krauth et al., 2021) are original muonic-shift extractions with nuclear theory, not direct length measurements. Compare M03 correlated Gaussians to the invariant null returning `mud.rd` (2016 extraction); audit both ancestries. M03’s printed comparators differ from these grader rows, but the agreement scale was exposed. Both methods: **formal accuracy invalid** if compared, 0.01 fm descriptive only. No substitution of LOCV or updated extractions. |
| ⁶He | Ground-state natural **half-life**, not width or mean life. `nubase20.he6.halflife` = 806.92(24) ms, a finite evaluated value. Neither route supplies a calculation: unsupported, accuracy not applicable, public reference, no solver inputs. Reopen at 10 ms with a pinned target-excluded lifetime model, audited normalization and numerical bound. |

**Executable atomic baseline.** Stage this as `forward/atom.py`. The coordinator validates one JSON packet per case/method against an exact allowlist: `E` is the decimal Hz value of `codata22.Eh_Hz`; `M`, present only when used, is `codata22.mh_me` for ³He or `codata22.malpha_me` for ⁴He. Record those IDs, edition and packet digest in the manifest. No other physical inputs. The two neutral coefficients are the screened null and `d2bda8d` Cheat Sheet lines 4044–4064, respectively.

```python
import hashlib, json, math, pathlib, sys
raw = pathlib.Path(sys.argv[1]).read_bytes()
p = json.loads(raw)
c, m, E = p["case"], p["method"], float(p["E"])
if m != "bohr":
    M = float(p["M"])
    r = M/(1.0+M)
if c in ("he3ion", "he4ion") and m in ("bohr", "reduced"):
    y, unit = 1.5*E*(1.0 if m=="bohr" else r), "Hz"
elif c=="he4neutral" and m in ("screened", "sheet"):
    k = (2-5/16)**2-2 if m=="screened" else 1157/1280
    y, unit = k*r*E/1e6, "MHz"
else:
    raise ValueError("unregistered key")
if not math.isfinite(y): raise ValueError("nonfinite")
print(json.dumps([c,m,hashlib.sha256(raw).hexdigest(),unit,y.hex()]))
```

**Nuclear branch.** The [pilot worker](../../../../nuclear/cases/D-Bd-cal-v1/README.md) documents implementation, not a physical enclosure. Honor the task blockers. Only an enclosed, binding M03 deuteron calibration pass with required two-host parity unlocks the radius verification attempt. Missing enclosure, ambiguous sign, nonbinding, miss or missing parity leaves M03 radii development-only; a mass-closure fallback cannot unlock them.

Extract only the ground-state path, embedded bank and literals of M03 blob `8b1e2447`, excluding comparisons. Freeze generator, seed and basis hashes; verify selection masks and indices (⁴He: 22 rounds of 44 candidates) or bound all ambiguous branches. Independently enclose assembly, overlap cutoff \(10^{-8}\), kinetic floor \(10^{-12}\), isolated normalized transformed ground state, both expectations and the final \(\sqrt{(1-\lambda)r_p^2+R^2_{EP}+(N/Z)R^2_{E,n}}\). Matrix-only verification does not certify basis generation. Failure leaves that isotope open. Defer helium binding until the energy verifier and bare-nuclear versus AME atomic convention are frozen.

**Reader holdout.** Reserve three verified public ⁷Li rows from reader development. Assert `ame20.li7.atomic_mass` = 7016003.43426 ± 0.00450 micro-u (neutral atom); `levels.7li.e2` = 4630 ± 9 keV excitation, \(7/2^-\) (ENSDF cutoff 23-Aug-2001; deliberately substitute width and require rejection); `nubase20.li7.halflife` = `stbl`, no numeric lifetime. Preserve source quotes, units and uncertainty. Synthetic censored and unknown fixtures must retain the inequality and null respectively; neither is stable or scalar-scoreable. Lithium overlaps upstream by nuclide. This tests interpretation, not physics.

**Delivery.** Register hashes of source, verified [reference edition](../../../../nuclear/data/README.md), packets, grader, exposure and schedule. For each prepared host (tosh, cake), use a fresh attempt path and `tools/ilk-remote --lane "$attempt" --no-merge --fetch "$out" "$host" -- forward/run "$attempt" "$out"` with a staged supervisor. Inside a deny-by-default filesystem/network sandbox expose only runtime, worker and its packet; invoke `python3 -I -B /worker/atom.py /input/packet.json`. Qualify each host with denied grader access, empty packet rejection, changed synthetic inputs for every used variable and induced watchdog termination. Where isolation or limits cannot be enforced, do not qualify. Validate fetched manifest, hashes, unique complete keys, units and finite hex values; independently check each against exact decimal rational arithmetic within eight binary64 ulps and include numerical error in the margin. Require identical scalar hex across hosts. Missing receipts are incomplete delivery.

One CPU thread, 90 s/stage, 300 s/host batch, 512 MiB peak including verification. Record setup, cold and three warm forward times, verifier and peak memory separately. Atomic gas cap 100/output including coefficient setup under the [meter schedule](../../../../nuclear/working-decisions.md); both radius routes report gas without a gas gate. Scalar streaming takes startup plus \(n\) evaluations and constant workspace. For radii budget assembly, candidate trials, repeated dense solves scaling cubically with retained basis dimension, quadratic matrix storage, and verifier overhead separately. Use measured stages for extrapolation; opaque library gas is unknown.

**Decision.** Apply [the scorer](../../../../nuclear/policy/score.py) to both routes: applicability and invalidity precede accuracy. For intact verified comparisons use \(d=y-y_{\rm ref}\), \(U=2u(d)+\) justified absolute bounds, propagating shared inputs jointly or conservatively without double counting. Unknown margin is unresolved. Pass if \(|d|+U\le\epsilon\); miss if \(|d|-U>\epsilon\); otherwise unresolved. Keep descriptive bands, provenance, verification and delivery separate.

Expand **contract use** after reader and delivery checks pass. Expand a **physical method** only on a verified, delivered, target-excluded empirical pass versus a similarly qualified null miss under a prospectively fixed use requirement. None of today’s six can supply that vote. Neutral ionization and radii need a fresh independent test under the frozen requirement, not rescoring of today’s observations. Two qualifying passes support cost preference only if no applicable cost worsens and one demonstrably improves. Otherwise keep the comparison open; enumerate supported uses without counting repeated observations or hosts twice.

VERDICT: REVISED


===== OTHER SIDE'S ATTACK ON YOUR PLAN =====
Freeze the six observables. The remaining blocker is in the **list of results required for delivery**, not in the choice of physics. The revised worker can produce the two fixed neutral-He results, but it cannot produce the fitted control the roster names.

**BLOCKING for dispatch — freeze the fitted-control key or explicitly exclude it.** The [revision, lines 14–36](02b-astra-A-revision.md), lists three neutral-He methods. Its packet contract permits `E` and `M` and says “No other physical inputs”; its neutral branch accepts only `screened` and `sheet`. A `fit` packet with `M` reaches `ValueError("unregistered key")`. Thus a supervisor expecting all three results must reject the batch, while one expecting two can declare it complete without testing the control. A file-based worker fixes the previous stdin problem, but not this disagreement over what counts as success.

The cheapest fix is to freeze **six fixed-formula worker keys**: `he3ion` and `he4ion` each crossed with `bohr` and `reduced`, plus `he4neutral` crossed with `screened` and `sheet`. Put the fit in a separately named calibration stage. Its only additional permitted input is `he4.ie`; define \(k_{\rm fit}=I_{\rm ref,MHz}\,10^6/(rE)\), seal that coefficient, then evaluate it through the same neutral output equation. Record the reference dependency, coefficient precision, setup gas and separate receipt; do not expose the target to either fixed method. Alternatively register the fit as **not scheduled**, with no delivery or agreement claim. Either choice meets the planning need; leaving it to the supervisor after registration does not. Under the [scorer](../../../../nuclear/policy/score.py), the current fitted comparison is both `fitted` in provenance and `invalid` in formal accuracy because the tolerance was chosen post hoc.

**MINOR — estimate cost for the launcher actually specified.** `python3 -I -B /worker/atom.py /input/packet.json` starts an interpreter, reads and hashes one packet, emits one record and exits. For \(n\) such launches the time estimate is \(n(t_{\rm launch}+t_{\rm packet}+t_{\rm eval}+t_{\rm receipt})\), plus fixed supervisor and qualification costs. It is not one startup plus \(n\) warm arithmetic evaluations. Record end-to-end time as well as kernel time; use the latter for a persistent batch worker only if that worker is implemented and measured. The [cake receipt](../../../../nuclear/upstream/replay/cb149d3/cake/trefoil_03_part2_fewbody_quantum_a1_to_a5.receipt.txt) is similarly specific: ten seconds for the **whole unverified M03 script** on an M4, no verifier time or peak RSS. There is no evidence there that a radius certificate fits 90 seconds or 512 MiB. The proposed timeout-and-leave-open branch is appropriate.

**MINOR — scope the verification tests by output type.** Exact rational evaluation within eight ulps and matching hexadecimal scalars are reasonable atomic checks. They are not the oracle for an M03 radius: its worker selects a basis, diagonalizes matrices and takes a square root. For the radius receipts keep the discrete-choice and interval checks explicitly separate from the atomic key validator. Register a maximum useful enclosure width if calling the radius *numerically verified to a precision*; otherwise report the actual interval without that claim. An arbitrarily wide enclosure can be mathematically valid and useless at the descriptive 0.01 fm scale. Neither width nor parity repairs exposure.

**What survived falsification.** [Kandula et al., v1, 15 September 2011](https://arxiv.org/abs/1109.3228v1) report two transition frequencies and **one derived ionization energy**; the plan correctly does not count ASD as another experiment. The [pinned He⁺ rows](../../../../nuclear/data/refs.toml) are theory, not missing measurements to be scored as misses. The [M03 stdout, lines 8–12](../../../../nuclear/upstream/replay/cb149d3/cake/trefoil_03_part2_fewbody_quantum_a1_to_a5.out), really does put both helium radii beside comparators. I withdraw the earlier objections on post-hoc tolerance, stdin delivery and cost preference. Keeping the ⁶He half-life unsupported, the ⁷Li rows as reader tests only, and the nuclear branch conditional on an actual M03 deuteron enclosure protects the distinction the intent holder asked for. Completing the atomic worker would establish contract coverage, not six predictive successes.

I checked the files and published neutral-He abstract; I did not qualify either host or compute a new residual.

VERDICT: BLOCKING