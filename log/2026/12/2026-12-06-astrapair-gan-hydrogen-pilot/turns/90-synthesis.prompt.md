You are side A (astra-A); the other side is astra-B.

ROLE: synthesizer. Below is the QUESTION and both sides' final plans plus the last attacks. Write the
single plan both sides could act on: keep what survived attack, drop what did not, and where they still disagree,
choose with a reason and list the disagreement under a final heading "Open disagreements". The result must stand
alone as the deliverable. End with the line: VERDICT: SYNTHESIS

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



===== PLAN A (astra-A) =====
**Objection ledger**

1. **Conceded; fixed in the receipt.** `nuclear/policy/score.py:126–136` scores accuracy independently of the cross-check. Report the output’s agreement with the observation separately from whether that output can be attributed to the model. Preserve dependency and exposure as separate fields despite the scorer’s precedence at lines 54–62.
2. **Conceded; fixed in the solver gate.** Specify rank inequalities, finite pivots, midpoint return and rejection of undefined convergence ratios. Require both per-level and interval checks; neither substitutes for the other.
3. **Conceded.** The caps are budgets, not measurements. Define the timed workload, forbid warm result reuse, and withhold metered delivery certification pending `.tasks/task-nuclear-ilk-gas.md`. Neither host was benchmarked here.
4. **Conceded.** Label every use verdict **“public replay; pilot-selected 1 GHz budget.”** The threshold has no independent instrument validation; the lane had already discussed the discrepancy (`nuclear/upstream/changes-cb149d3-to-d2bda8d.md:273–278`). Freezing it now prevents movement, not prior exposure.

**Freeze contract: H-centroid-v1**

**One observation.** Score isolated electronic ¹H in its rest frame, zero external field, \(Z=1\). Use the \(1S_{1/2}\to2S_{1/2}\) excitation, with each level averaged over hyperfine components using normalized \(2F+1\) weights. Report the positive ordinary frequency \(\nu=(E_2-E_1)/h\), not angular frequency, a component frequency or the single-photon laser frequency. Signed residual \(d=\nu_{\rm out}-\nu_{\rm obs}\), in Hz.

The scorer alone reads `[ref.h.1s2s]`, `nuclear/data/refs.toml:924–938`: **2 466 061 413 187 035 Hz**, standard uncertainty **10 Hz**. [Parthey et al., arXiv:1107.3101v1, 15 July 2011](https://arxiv.org/abs/1107.3101v1), PRL **107**, 203001, identifies the centroid and the Cs fountain/comb reference. CODATA 2022 Table XI A6 (`nuclear/refs/codata22-hydrogen-theory.md:838–859`) is the same observation in kHz: multiply value and uncertainty by 1000. No A7 averaging, isotope transfer or second observation.

**Permitted physical inputs.** Use the printed decimals from these two CODATA 2022 rows (Mohr et al., RMP **97**, 025002, 2025):

- `[ref.codata22.cRinf]`, `refs.toml:124–138`: \(C=cR_\infty=3.2898419602500(36)\times10^{15}\) Hz. Exact SI \(c\); adjusted \(R_\infty\) depends on electronic H/D spectroscopy **including A6**, muonic H/D Lamb shifts and theory, bound-state QED and other adjusted constants.
- `[ref.codata22.mp_me]`, lines 396–410, **finite-mass methods only**: \(q=m_p/m_e=1836.152673426(32)\), \(p=q/(1+q)\). Proton, not neutral-atom mass. Dependencies include Penning-trap mass ratios, spin-precession/cyclotron ratios and bound-electron \(g\)-factor theory, binding energies and HD⁺ spectroscopy/theory.

Use \(\alpha^2m_ec^2/h=2C\) as a unit identity, not an independent datum. No separately rounded Hartree, fitted offset or lookup of level energies in any producer.

| Record | Equation and output |
|---|---|
| Reduced-mass analytic | Nonrelativistic point Coulomb: \(E_n/h=-Cp/n^2\); report \(3Cp/4\). |
| Reduced-mass radial | Solve \(Hu=-u''/2-u/x=\lambda u\) for \(u=rR,\ell=0\) in reduced Bohr radii and reduced Hartrees. Report \(2Cp(\lambda_2-\lambda_1)\); no analytic eigenvalues in the solver. |
| Upstream infinite mass | [`Continuum Mechanics/Cheat Sheet - Condensed.tex` at d2bda8d83b861568d0b79c8ab5d3c7d25769c766](https://github.com/lilalittle/asymmetric-tensor/blob/d2bda8d83b861568d0b79c8ab5d3c7d25769c766/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L4027-L4039), lines 744–746, 4027–4031, 4036–4039: \(v_n=Z\alpha c/n,\ m_ev_nr_n=n\hbar,\ r_n=n^2a_0/Z,\ E_n=-Z^2\alpha^2P_cV_\tau/(2n^2)\), with \(P_cV_\tau=m_ec^2\). For H, \(\Delta E=(3/8)\alpha^2m_ec^2\); report **\(3C/4\)**. No \(p\), rounded joule illustration or substitution of the adjacent ground-state binding formula. This evaluates a conditional formula using an external scale. |
| Historical abstention | `cb149d3ba7d35b41749ba769be4ae56bf76b13db`: no normalized absolute-frequency route identified. `nuclear/upstream/inventory-cb149d3.md:46` identifies proportionalities and a conditional pressure-scaling theorem. Preserve null output, not zero, a miss or the later formula. |

**Numerical fidelity gate.** Binary64, Dirichlet \(u(0)=u(L)=0\); use every combination \(L=48,96\) and \(s=1/32,1/64,1/128\). Interior sites \(i=1,\dots,L/s-1\), diagonal \(D_i=s^{-2}-1/(is)\), off-diagonal \(b=-1/(2s^2)\). Count negative Sturm pivots at trial energy \(t\): first \(D_1-t\), then \(D_i-t-b^2/P_{i-1}\); reject nonfinite arithmetic, replace each pivot of magnitude below \(10^{-100}\) by \(-10^{-100}\) before counting and reuse. For **each** rank \(k=1,2\), bisect from \([a,b']=[-1,0]\), maintaining \(N(a)<k\le N(b')\); return midpoint after 40 halvings. Require distinct ordered negative levels, not exactly two negative states.

For each box and rank, the two successive raw mesh changes must be nonzero, same sign, coarse/fine ratio in \([3,5]\). For each rank the finest raw change on doubling \(L\) must be below \(10^{-9}\) reduced Hartree. Save all levels. At \(L=96\) return \((4\lambda_{1/128}-\lambda_{1/64})/3\) for each rank. Require each within \(5\times10^{-9}\) reduced Hartree of \(-1/(2k^2)\) **and** the interval within **10 MHz** of exact reduced-mass frequency. Require each scalar output within **2 Hz** of its own exact-rational oracle. Undefined checks fail closed; no grid substitutions.

**Use gate.** Set \(\epsilon=10^9\) Hz. For exact model frequency \(f\) in the table use
\[
U=2\left[10\ {\rm Hz}+\sum_{x\ {\rm allowed}}|\partial_x f|u(x)\right]+|\nu_{\rm out}-f|.
\]
Use exact printed inputs for the oracle and exact binary output for its discrepancy; round bounds outward. The sum conservatively bounds first-order standard uncertainty of the difference without assuming independent CODATA inputs or an independent A6. The last term bounds numerical deviation once; do not correct the output. Relativity, omitted recoil, radiative and proton-structure effects are model omissions, **not** numerical uncertainty. No higher-order variant in this freeze. Pass if \(|d|+U\le\epsilon\); miss if \(|d|-U>\epsilon\); otherwise unresolved, including unknown margin. No 10 Hz matching requirement.

**Execution and reporting.** Hash manifest, implementation, scorer and build settings before comparison. Run `python3 -B -m unittest discover -s nuclear/policy -v` and synthetic sign, kHz conversion and dummy-target agreement tests, including a failed second-level check that forbids model attribution. Wrong observable, units or unauthorized inputs: noncomparable. Failed fidelity: retain raw output comparison if defined, attribution false. No normalized route: abstain.

On **each of cake and tosh**, one CPU thread, no fast math or contraction: **30 s wall and \(10^9\) source gas per method per full evaluation**. Cold is fresh-process execution on-host excluding build/sync; five warm trials each repeat setup and all required grids without cached results. Time uninstrumented; meter matching execution separately under `working-decisions.md:44–49`, retaining primitive counts and including itemized problem-specific setup in the cap. External oracle/scorer separate. Log opaque calls, versions, dimensions, counts and time; unknown gas cannot pass a gas cap or support cost ranking. Overrun is a delivery failure, not a spectral miss. Missing host or pending meter evidence is unverified.

Retain every attempt, host/build, inputs, checks, raw comparison, attribution eligibility, caps, `dependency=target-adjusted` and `exposure=lookup/replay` for the three outputs. Report one shared observation, no blind credit. No new spectroscopy residual was computed.

VERDICT: REVISED


===== PLAN B (astra-B) =====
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


===== LAST ATTACK ON A =====
**No blocking objection to freezing the replay.** [Parthey et al., arXiv:1107.3101v1 (15 July 2011)](https://arxiv.org/abs/1107.3101v1) explicitly report **2 466 061 413 187 035(10) Hz for the hyperfine centroid**. That agrees with `[ref.h.1s2s]` and with A6 after kHz-to-Hz conversion; A7 is a different determination (`nuclear/refs/codata22-hydrogen-theory.md:851–859`). The local cheat sheet at lines 4028–4031 and 4036–4039 confirms the consequential model distinction: the excitation uses \(P_cV_\tau=m_ec^2\), not a reduced mass and not the adjacent relativistic binding expression. The revision inventory attributes those equations to d2bda8d (`nuclear/upstream/changes-cb149d3-to-d2bda8d.md:265–277`); the cb149d3 inventory identifies proportionalities but no normalized frequency (`inventory-cb149d3.md:44–46`). I found no reason to change the observable, the permitted inputs, or either model.

Ranked freeze notes:

1. **MINOR — Name the two methods subject to the 2 Hz gate.** The original proposal said “both scalar methods”; the revision says “each scalar output.” The radial method also emits one scalar frequency. A checker applying 2 Hz to all three frequencies would silently replace its 10 MHz interval tolerance. Freeze the mapping explicitly: **RM analytic and upstream infinite mass: 2 Hz against their respective rational oracles; RM radial: both rank checks, both convergence checks, and 10 MHz against RM analytic.** A synthetic radial output 1 MHz from its oracle, with all level and convergence checks passing, should pass numerical fidelity. This tests the mapping without using A6.

2. **MINOR — Preserve the signed result and the meaning of its margin in the receipt.** `nuclear/policy/score.py:30–51` returns only an *absolute* error. The caller must retain the signed Hz difference; it cannot reconstruct the sign from that field. Likewise retain \(B_{\rm num}=|\nu_{\rm out}-f|\) separately. It bounds the discrepancy from the exact model at the printed inputs, not uncertainty about which binary64 number the program emitted. On failed fidelity, show the raw comparison without attributing it to the model. The planned dummy-target/failed-second-level test is the right place to check the rendered receipt, not just the scorer.

3. **MINOR — Delivery is plausible, not established.** Counting sites and passes gives **2,580,000 interior pivot visits** for the two ranks and 40 halvings, before endpoint checks and setup. That supports trying the specified workload on tosh and cake (`tools/README.md:9–15`); it is neither gas nor a timing measurement. Keep the per-evaluation interpretation: one cold and five warm full evaluations per host, each subject to the cap, not the best warm time. For this non-ILK receipt, request an explicit fetch path; the remote helper normally brings back the ILK ledger (`tools/README.md:18–36`). Neither host was benchmarked here, and `.tasks/task-nuclear-pilot-atom.md:4–5` still names the meter blocker.

The main trust objection was that the lane might select a cutoff around an already known discrepancy and call the result predictive. The revision answers that objection by labeling the **1 GHz** budget pilot-selected and the comparison public, while retaining the A6-to-\(R_\infty\) dependency. A hash can establish which rule was run, not that the rule was chosen blind. No new spectroscopy residual was calculated.

VERDICT: NO-BLOCKING-OBJECTIONS


===== LAST ATTACK ON B =====
**No blocking objection to freezing `H-A6-replay-v1`.** The revised contract closes the earlier failure: correct radial levels with a dropped reduced-mass factor in the Hz conversion now fail fidelity *before* spectroscopy scoring. That bug can no longer be reported as missing physics.

**What survived falsification.** [Parthey et al., arXiv:1107.3101v1, 15 July 2011](https://arxiv.org/abs/1107.3101v1) explicitly report **2 466 061 413 187 035(10) Hz for the hyperfine centroid**. That is `[ref.h.1s2s]`, not the single-photon probe frequency. CODATA Table XI A6 transcribes the same observation; A7 is correlated with A6 (`nuclear/refs/codata22-hydrogen-theory.md:888–892`). I also checked the [TeX at the pinned `d2bda8d` revision, lines 4027–4039](https://github.com/lilalittle/asymmetric-tensor/blob/d2bda8d83b861568d0b79c8ab5d3c7d25769c766/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L4027-L4039): the excitation is \(+3\alpha^2 P_cV_\tau/8\), with \(P_cV_\tau=m_ec^2\), not a reduced-mass energy. Using `cRinf` in U’s *checker*, not its solver, is justified by the dependency printed in `nuclear/data/refs.toml:220–233`. It does not remove target exposure. The separate null for `cb149d3` agrees with `nuclear/upstream/inventory-cb149d3.md:38–46`.

Both radial eigenvalues face rank, mesh, box and analytic checks. The 4 Hz test is on **conversion of the returned levels**, not a claim that the discretization is good to 4 Hz. The margin is conservative without assuming independent adjusted inputs, and omitted physical terms cannot enlarge it to buy a pass.

**MINOR — test the exact-number interface at a decision boundary.** `nuclear/policy/score.py:10–21` accepts finite decimals, not rational strings such as `"1/3"`. The \(M/(M+1)\) terms in B’s checker can give a nonterminating decimal margin. Silently rounding it down could turn an unresolved synthetic case into a pass. Keep the receipt in Hz with exact numerator/denominator fields; for the scorer, scale prediction, reference, margin and tolerance by one common denominator and pass integer counts, recording the Hz per count. Test equality on both decision boundaries without A6. This is an adapter issue, not a reason to change the uncertainty rule.

**MINOR — verify retrieval, not just command success.** `tools/ilk-remote` runs `rsync` for each `--fetch` but exits with the remote command’s saved status. A zero exit therefore does not prove a receipt came home. Require a newly fetched receipt with matching attempt, host and frozen hashes before assigning resource credit. A missing receipt is missing evidence, not a time-cap pass or a spectral miss.

**Practical and stakeholder audit.** Counting two initial scans, 76 bisection scans and four fresh endpoint checks on each grid gives **1,553,080 pivot visits**: \(82(1535+3071+6143+8191)\). That makes a scalar tridiagonal run plausible on both hosts; it is neither a gas measurement nor a benchmark. I did not run either host or calculate a new spectroscopy residual. Keep the gas-task prerequisite and the no-pass rule for opaque work. The remaining trust risk is presenting **1 GHz** as a laboratory requirement or a general verdict on a theory. B labels it correctly: a proposed coarse-location budget for one already-seen observation.

VERDICT: NO-BLOCKING-OBJECTIONS