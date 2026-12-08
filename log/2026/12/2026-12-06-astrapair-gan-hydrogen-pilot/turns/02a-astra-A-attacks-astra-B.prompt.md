You are side A (astra-A); the other side is astra-B.

ROLE: attacker. Below is the QUESTION and the OTHER SIDE'S current plan. Attack it, quads-prep style:
1. Falsification: facts, files or published measurements that contradict it (check them; cite them).
2. Stress test: what-ifs and edge cases that break it (be creative, then judge which are real).
3. Practical and stakeholder audit: will it actually run on the available hardware and budget, and will the intent
   holder accept it? Name unstated fears or trust objections if they would sink it.
Rank objections as BLOCKING (the plan is wrong or unsafe to act on until fixed) or MINOR. Say what the plan gets
right too, briefly. End with exactly one line: VERDICT: BLOCKING  or  VERDICT: NO-BLOCKING-OBJECTIONS

Repository root: /home/tom/Work/tries/2026-12-05-assembly-code-wt/nuclear. Run directory (read-only for you): log/2026/12/2026-12-06-astrapair-gan-hydrogen-pilot.

Your final message must contain your complete reply; it is saved verbatim.


===== QUESTION =====
# Freeze a fair first hydrogen line replay before the lane runs the comparison

Decide **only** the ¹H atomic pilot, not H→D transfer. The target is already
public and seen in `nuclear/data/refs.toml` and `nuclear/refs/codata22-hydrogen-theory.md`.
This is replay/development. Do not compute or tune on new residuals in the debate.
Prior: use the 1S–2S electronic hyperfine centroid in Hz in the rest frame,
reporting implementation fidelity to a Coulomb model separately from its
error against spectroscopy. A reduced-mass conventional calculation, a
radial finite-difference calculation under the same model, and the *actual*
infinite-mass formula in the d2bda8d cheat sheet are distinct methods. Missing
corrections are not numerical integration error. Do not silently add a
reduced mass to the upstream model. CODATA-adjusted R∞ makes this an exposed
input path, not independent prediction; a portable conventional higher-order
calculation is useful if justified, never a requirement to match 10 Hz.

Give exact reference row and source, conventions, allowed constant rows and
their dependencies, sign and unit conversion, equations and file lines at
upstream revision d2bda8d83b861568d0b79c8ab5d3c7d25769c766. Specify numerical
and use tolerances with different purposes, grid boundary and convergence
checks for both eigenvalues (not just 1s), uncertainty/omission rule, time
and gas caps on cake and tosh with treatment of opaque calls. Name conditions
for abstention, noncomparability and miss. Keep a no-route record for cb149d3,
do not treat that snapshot and the later formula as the same baseline.
Deliver a compact contract an implementer can freeze without making scientific
choices after comparison. Cite verified values only; explicit gaps are fine.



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



===== CONTEXT FILE .tasks/task-nuclear-pilot-atom.md =====
---
id: task-nuclear-pilot-atom
level: low
status: pending
blocked_by: ["task-nuclear-ilk-gas"]
---

# Pilot one atomic observable

Proposed first case: a hydrogen spectral transition. Fix the transition,
physical assumptions and accuracy target before choosing fixtures. Use a
closed-form result and an independent numerical method under the same model
to calibrate the checker; use independently published spectroscopy to
measure where that model stops being adequate.

Done when there is a checked portable baseline, a receipt per method, and a
comparison on an available machine with accuracy, gas, time and reproducible
inputs. Record how to handle effects outside the selected model.



===== OTHER SIDE'S PLAN =====
**Objection ledger**

- **F can pass with a wrong Hz conversion — conceded and fixed.** The checker now tests the serialized frequency against the returned levels *before* spectroscopy scoring. A dropped reduced-mass factor is an implementation failure, not a larger uncertainty.
- **Upstream uncertainty depends on notation — fixed.** Evaluate the literal SI formula in the solver; use the equivalent adjusted Rydberg scale only in the checker. Account for the difference between printed representations once.
- **Missing derivation premise — conceded.** The receipt includes centripetal balance as well as quantized circulation and ground-state drift locking.
- **Resource evidence — conceded and fixed.** Define full cold/warm recomputations, require metered/timed output identity, fetch host-specific receipts, and deny a gas-cap pass for opaque work. Neither host has been benchmarked here.

### Freeze `H-A6-replay-v1`

**One observation.** Neutral ¹H at rest, zero external field: the positive electronic \(1S_{1/2}\to2S_{1/2}\) interval \((E_2-E_1)/h\) in Hz. Each level is its hyperfine centroid, weighted by \(2F+1\); do not select a hyperfine component, apply another centroid correction, or report the single probe-photon frequency. Score only `[ref.h.1s2s]`, `nuclear/data/refs.toml:924–938`: **2 466 061 413 187 035 Hz**, standard uncertainty **10 Hz**. [Parthey et al., arXiv:1107.3101v1, 15 July 2011](https://arxiv.org/abs/1107.3101v1), PRL **107**, 203001, report this centroid using a frequency comb linked to a Cs fountain. CODATA 2022 Table XI A6 is the same datum in kHz (multiply by exactly 1000); A7 is not a holdout. Freeze **\(10^9\) Hz absolute** as a proposed coarse line-location budget, not an instrument requirement. No new spectroscopy residual was calculated.

**Three methods; solver allowlists are exclusive.** Take the verified `ref.codata22` decimal rows in `nuclear/data/refs.toml`, converted once to binary64. Pin their values, units, uncertainties, source URLs and dependency lists. No reference frequency, fitted offset, radius or line-derived correction in a solver.

| Method | Physical input rows | Output |
|---|---|---|
| C: reduced-mass point Coulomb | `cRinf`, `mp_me` | \(K=cR_\infty\) in Hz, \(M=m_p/m_e\) for the bare proton, \(q=M/(M+1)\). \(E_n/h=-Kq/n^2\); return \(3Kq/4\). |
| F: radial finite difference | `cRinf`, `mp_me` | Solve for two S levels in reduced Hartrees; return \(2Kq(\hat e_2-\hat e_1)\) Hz. |
| U: upstream infinite mass | `alpha`, `me_kg`, `c`, `h` | Return \(3\alpha^2m_ec^2/(8h)\): joules divided by J Hz⁻¹. No \(q\). |

These are **target-adjusted, exposed replays**. `cRinf` inherits electronic H/D spectroscopy including A5–A7, muonic Lamb shifts and bound-state theory. `mp_me` uses trap ratios, bound-electron \(g\) theory, molecular-ion spectroscopy/theory and binding energies. `c,h` are exact SI; `alpha` uses the electron anomaly/QED and atom recoil with mass and Rydberg inputs; `me_kg` derives from \(2hR_\infty/(c\alpha^2)\). See rows 12–42, 76–90, 124–138, 220–234, 396–410; [Mohr et al., CODATA 2022, arXiv:2409.03787v1](https://arxiv.org/abs/2409.03787v1), Eq. (26), Table XI.

**Upstream attribution.** At [`d2bda8d83b861568d0b79c8ab5d3c7d25769c766`, `Continuum Mechanics/Cheat Sheet - Condensed.tex:4027–4039`](https://github.com/lilalittle/asymmetric-tensor/blob/d2bda8d83b861568d0b79c8ab5d3c7d25769c766/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L4027-L4039), line 4028 imposes \(v_1=Z\alpha c,\ m_ev_nr_n=n\hbar,\ m_ev_n^2r_n=Z\alpha\hbar c,\ P_cV_\tau=m_ec^2\). Line 4030 gives \(v_n=Z\alpha c/n,\ r_n=n^2a_0/Z,\ E_n=-Z^2\alpha^2P_cV_\tau/(2n^2)\). For \(Z=1\), lines 4036–4039 sum \(+3/4-3/8\) in units of \(\alpha^2V_\tau\); multiplying by pressure gives the positive excitation energy. Use that expression, not its rounded joules or line 4031’s high-\(Z\) ground-state binding. Separately record `cb149d3ba7d35b41749ba769be4ae56bf76b13db: no normalized line route; output=null` (`nuclear/upstream/inventory-cb149d3.md:38–46`). No backport, zero-Hz value or historical miss.

**Implementation fidelity, before joining A6.** For F solve \(-u''/2-u/x=eu\) in reduced-mass Bohr lengths with \(u(0)=u(L)=0\). Interior \(x_i=is,\ 1\le i<L/s\); diagonal \(s^{-2}-1/x_i\), off-diagonal \(-1/(2s^2)\). Use \(L=48,\ s=1/32,1/64,1/128\); repeat \(s=1/128\) at \(L=64\). On each grid require tridiagonal LDL Sturm counts 0 and 2 at \([-1,-1/16]\). For each rank \(n=1,2\), bisect 38 times, advancing the lower endpoint iff count \(<n\); return the bracket midpoint. Replace pivots of magnitude below \(10^{-100}\) by \(-10^{-100}\) before counting/division; log hits. Reject nonfinite values or final endpoint counts other than \(n-1,n\).

For **each** rank require like-signed successive mesh changes with coarse-change/fine-change ratio in [3,5], and finest-grid box change \(\le10^{-9}\) reduced Hartree. At \(L=48\) use only \(\hat e_n=(4e_{\rm fine}-e_{\rm middle})/3\). Require \(|\hat e_n+1/(2n^2)|\le10^{-8}\) and absolute gap error \(\le2\times10^{-8}\) reduced Hartree. Serialize raw levels, extrapolates and frequency losslessly. Independently evaluate \(2Kq(\hat e_2-\hat e_1)\) with exact rational printed inputs and exact serialized levels; require **≤4 Hz** discrepancy with F’s returned frequency. C and U must each agree within **4 Hz** with rational evaluation of their own equation. Test dropped-\(q\), reversed-gap and half-frequency failures synthetically. No analytic level substitution or mesh retries.

**Spectroscopy decision.** Let \(p\) be the actual returned Hz and \(d=p-\nu_{\rm A6}\). Checker scale \(S=3Kq/4\) for C/F, \(3K/4\) for U. Set \(B=|p-S|\) by rational arithmetic: one net implementation bound including grid error or printed-scale discrepancy, never a correction. Use
\[
U_d=B+2\left(10\,{\rm Hz}+\sum_{i}|\partial_i S|u_i\right)
\]
over \(K,M\) for C/F and \(K\) alone for U. This conservatively bounds first-order joint standard uncertainty inside the parentheses without assuming independence from A6. Pass if \(|d|+U_d\le10^9\) Hz; miss if \(|d|-U_d>10^9\) Hz; otherwise unresolved, including unknown margin. Relativity, higher recoil, radiative/Lamb and proton-structure effects, plus leading finite-mass recoil for U, are omitted physics under test, not numerical uncertainties. No corrected-frequency claim or higher-order method in v1.

**Execution.** Hash contract, allowlists, checker, runner, source and flags before comparison. After `task-nuclear-ilk-gas`, run single-thread strict binary64 C99 without fast math or contraction. On **each of cake and tosh**, per method: fresh-process cold run ≤10 s; five warm full recomputations ≤10 s each, no cached solutions; ≤\(5\times10^7\) source gas per computation including setup and all grids. Time uninstrumented with a monotonic clock; require identical level/output bits from instrumented execution. Record primitive counts split by setup/kernel per `nuclear/working-decisions.md:44–51`; exclude and separately log build, sync and external checking. Opaque computational calls imply unknown gas, **no gas-cap pass**. Never convert seconds to gas.

Use `tools/ilk-remote --fetch "$receipt_dir/$host" "$host" -- …` with an existing local parent and a unique attempt directory. Preserve inputs, hashes, host/build identity, brackets, levels, outputs, checks, margins, counts, times and failures. Missing route/host: abstain there. Wrong observable, unauthorized inputs or failed fidelity: noncomparable for physical accuracy; gate before calling `score.py`. Cap exceedance is a delivery failure, not a spectral miss. Publish all cells under **one shared observation**, with no independent-prediction credit.

VERDICT: REVISED