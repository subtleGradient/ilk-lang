You are side B (astra-B); the other side is astra-A.

ROLE: reviser. Below is the QUESTION, YOUR current plan, and the OTHER SIDE'S attack on it. Produce your
complete revised plan (it must stand alone; it replaces your previous one). Before it, a short ledger: each
objection -> conceded / rebutted (why) / fixed (how). You may adopt the other side's ideas. End with the line:
VERDICT: REVISED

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



===== YOUR PLAN =====
**Freeze `H-A6-replay-v1`: one observation, three numerical outputs, one historical abstention.** The pilot tests whether a portable calculation implements its stated Hamiltonian and, separately, whether its output locates a measured line to **1 GHz absolute error**. The latter is a coarse line-location use case, not precision metrology. Neither test establishes independent prediction. Do not add a higher-order method in v1: it is unnecessary to distinguish solver error from Hamiltonian error. No new spectroscopy residual was evaluated for this proposal.

**Observable and reference.** Neutral ordinary ¹H, zero external fields, atom rest frame, electronic \(1S_{1/2}\to2S_{1/2}\). Take each level's hyperfine center of gravity (weights \(2F+1\)), not a particular \(F\to F'\) component. Use the positive interval \(\nu=(E_2-E_1)/h\) in cycles/s, not angular frequency or the single probe-photon frequency. Score only `nuclear/data/refs.toml:924–938`, `[ref.h.1s2s]`: **2 466 061 413 187 035 Hz**, standard uncertainty **10 Hz**. [Parthey et al., arXiv:1107.3101v1, 15 July 2011](https://arxiv.org/abs/1107.3101v1), PRL **107**, 203001, explicitly report the centroid and Cs-fountain/comb reference. CODATA 2022 Table XI A6 prints the same datum in kHz (multiply by exactly 1000); do not apply another hyperfine correction, average with A7, or count A7 as a holdout.

**Inputs and methods.** Use central decimal strings from the verified `ref.codata22` rows below, rounded once to binary64 for the solver; no target access in any solver. Source: Mohr et al., [CODATA 2022, arXiv:2409.03787v1](https://arxiv.org/abs/2409.03787), RMP **97**, 025002 (2025); the row-specific NIST URLs, uncertainties and dependency lists are part of the input manifest.

| Method | Allowed physical rows only | Calculation |
|---|---|---|
| C: conventional point Coulomb | `cRinf` (Hz), `mp_me` (dimensionless) | \(K=cR_\infty,\ M=m_p/m_e,\ q=M/(M+1)=\mu/m_e;\ E_n/h=-Kq/n^2;\ \nu_C=3Kq/4\). Bare proton mass, not neutral-atom mass. |
| F: radial Coulomb | Same two rows | Compute the lowest two **S** eigenvalues independently as below; \(\nu_F=2Kq(e_2-e_1)\). |
| U: later upstream formula | `alpha`, `me_kg`, `c`, `h` | \(Z=1,\ \Delta E=(3/8)\alpha^2 m_e c^2\) in joules; divide by \(h\) in J Hz⁻¹. Evaluate the symbolic formula, not the printed approximate joules. |

`cRinf` inherits the adjustment to electronic H/D (including A5–A7), muonic Lamb shifts and bound-state theory. `mp_me` depends on trap ratios, bound-electron \(g\) theory, molecular-ion spectroscopy/theory and binding energies. `c,h` are exact SI; `alpha` uses electron anomaly/QED and atom recoil with mass and Rydberg inputs; `me_kg` comes from \(2hR_\infty/(c\alpha^2)\). Thus even U carries the adjusted Rydberg scale. Its inputs are not independent draws. No fitting of coefficients, radii, additive shifts or frequency scales.

I checked the [cheat sheet at d2bda8d83b861568d0b79c8ab5d3c7d25769c766](https://github.com/lilalittle/asymmetric-tensor/blob/d2bda8d83b861568d0b79c8ab5d3c7d25769c766/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L4027-L4039): lines 4027–4031 impose drift locking and \(m_ev_nr_n=n\hbar\), giving \(v_n=Z\alpha c/n,\ r_n=n^2a_0/Z,\ E_n=-Z^2\alpha^2P_cV_\tau/(2n^2)\), with \(P_cV_\tau=m_ec^2\). Lines 4036–4039 give volume changes \(+3/4,-3/8\) in units of \(\alpha^2V_\tau\), hence the U interval (summary 744–746). Neither the separate high-\(Z\) binding expression nor \(q\) enters U. Record `cb149d3ba7d35b41749ba769be4ae56bf76b13db` separately: `no normalized line route; output=null`, not zero Hz or a miss. `nuclear/upstream/inventory-cb149d3.md:46` identifies only proportionalities/conditional pressure scaling there.

**Fidelity gates.** In reduced-mass Bohr lengths and reduced Hartrees, solve \(-u''/2-u/x=e u\), \(u(0)=u(L)=0\). Use interior points \(x_i=is\), diagonal \(s^{-2}-1/x_i\), adjacent entries \(-1/(2s^2)\). No origin sample. At \(L=48\) use \(s=1/32,1/64,1/128\); repeat the finest at \(L=64\). For each grid isolate ranks 1 and 2 by tridiagonal LDL Sturm counts and 38 bisections per rank on \([-1,-1/16]\); require endpoint counts 0 and 2. Replace pivots with magnitude below \(10^{-100}\) by \(-10^{-100}\) before counting/dividing; log guard hits, reject nonfinite values or wrong final rank brackets.

For **each rank** require successive same-box changes of like sign, coarse/fine change ratio in [3,5], and finest-grid box change ≤\(10^{-9}\) reduced Hartree. Report raw levels and take only \(e_n=(4e_{n,\mathrm{fine}}-e_{n,\mathrm{middle}})/3\) at \(L=48\). Require \(|e_n+1/(2n^2)|\le10^{-8}\) each and gap error ≤\(2\times10^{-8}\) reduced Hartree. The analytic levels are checker-only, never a substitute for a missing eigenvalue. For C and U require ≤4 Hz from exact rational evaluation of their **own** printed-input equation. Preserve failed gates; no mesh shopping.

**Scoring.** Record signed \(d=\nu_{\rm method}-\nu_{\rm A6}\). For these *fixed model outputs*, use a conservative correlation-agnostic margin \(U=2(\sum_i|\partial_i\nu|u_i+10\,{\rm Hz})+B_{\rm num}\) (first-order propagation; use the analytic model sensitivity for F). Set \(B_{\rm num}\) to the absolute difference of the serialized output from its exact rational same-model frequency at the registered decimal inputs, including the grid error for F. This checker bound needs no assumed convergence rate. Never apply it as a correction. Pass if \(|d|+U\le10^9\) Hz; miss if \(|d|-U>10^9\) Hz; otherwise unresolved. Unknown margin cannot certify agreement. List omitted relativity, higher recoil, radiative/Lamb and proton structure terms, plus leading finite-mass recoil for U. They are physical biases being tested, not random integration uncertainties. No claim about an uncomputed corrected frequency.

**Execution and freeze.** Cheapest first step: hash the allowlist, reference, cited source, equations, gates and runner; test scorer boundaries on synthetic inputs. Lock implementation/build flags before joining outputs to A6. After the ILK gas blocker, run single-thread strict binary64 C99, no fast math/contraction, via `tools/ilk-remote HOST -- …` on cake and tosh. On **each** host cap each method at 10 s cold and 10 s per warm invocation (five warm trials), \(5\times10^7\) source gas per full invocation including setup and all prescribed grids. These are proposed ceilings, not timings. Keep setup/kernel counts separate under `nuclear/working-decisions.md:44–51`; unmetered monotonic timing separate from instrumented counts. Exclude build, sync and external checker; log them separately. No hidden cached solutions. Opaque solver calls mean unknown gas, never zero. Record host, flags, hashes, levels, output, bounds, counts and times per attempt. Missing route/host: abstain there. Wrong observable or failed fidelity: noncomparable for model accuracy. Cap failure is a resource failure, not a spectral miss; absent comparable gas precludes a cost ranking. Publish failures alongside agreements as one exposed replay group.

VERDICT: PROPOSAL


===== OTHER SIDE'S ATTACK ON YOUR PLAN =====
**BLOCKING — F can pass its fidelity gates with a wrong frequency.** Every F gate is on a level or a gap *in reduced Hartrees*. Consider a solver that returns the correct two levels but drops \(q\) in the final Hz conversion. It passes the rank, mesh, box, extrapolation and gap checks. The checker detects the discrepancy when computing \(B_{\rm num}\), but the plan **adds** it to the decision margin instead of failing fidelity. A conversion bug can therefore reach spectroscopy scoring as an implemented reduced-mass model. This matters here: dropping \(q\) changes precisely the distinction the pilot is meant to test.

Keep the grid gates. Before opening A6, require the **serialized F output in Hz** to agree within 4 Hz with an independent rational evaluation of \(2Kq(\hat e_2-\hat e_1)\) from the returned extrapolated levels and pinned decimal inputs. Use lossless serialization of the binary64 levels. This tests the conversion, not the discretization; the existing gap tolerance separately permits about 131.52 MHz of discretization error after conversion. A synthetic dropped-\(q\), half-frequency or reversed-gap result must fail even if its level checks pass. Preserve the erroneous output, but mark it noncomparable, not a physical miss or an unresolved physical result. `nuclear/policy/score.py:30–51,126–136` will not enforce that distinction for the caller: it scores the supplied facts, separately from the cross-check field.

**MINOR — U's uncertainty is valid as a conservative bound, but unnecessarily dependent on notation.** `nuclear/data/refs.toml:220–233` explicitly gives \(m_e=2hR_\infty/(c\alpha^2)\). Thus U has *exactly* the adjusted scale \(3cR_\infty/4\) before decimal publication rounding; see also CODATA 2022 Eq. (26), `nuclear/refs/codata22-hydrogen-theory.md:63–71`. From the printed uncertainties alone, B's relative input bound \(2u_\alpha/\alpha+u_m/m\) is \(6.09\times10^{-10}\), versus \(1.09\times10^{-12}\) for the same scale in `cRinf` (`refs.toml:76–89,124–138`). That factor of roughly 556 is not less precise upstream physics. I would retain literal SI evaluation and its 4 Hz arithmetic oracle, propagate the *scale* uncertainty via `cRinf` in the checker only, and include the absolute offset between the two pinned central-value representations once in the numerical/input-rounding bound. Alternatively keep B's margin explicitly labeled as a loose upper bound, not an estimated joint standard uncertainty. Neither route removes the A6 dependency.

**MINOR — one premise of the upstream derivation is missing.** I checked the [pinned TeX, lines 4027–4039](https://github.com/lilalittle/asymmetric-tensor/blob/d2bda8d83b861568d0b79c8ab5d3c7d25769c766/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L4027-L4039). Line 4028 imposes **centripetal balance** \(m_ev_n^2r_n=Z\alpha\hbar c\) as well as circulation \(m_ev_nr_n=n\hbar\); dividing gives \(v_n=Z\alpha c/n\). Locking the ground-state speed and imposing circulation alone do not fix the excited-state speeds. B's interval, sign, mass convention and choice not to use the adjacent high-\(Z\) formula are correct. Add the premise so the receipt credits the actual conditional derivation.

**Practical audit — plausible cap, not measured evidence.** The four grids total 18,940 interior points. With two shared endpoint counts and 76 bisection counts per grid that is 1,477,320 pivot visits before any extra verification scans. Nothing there requires a dense eigensolver, GPU or unavailable host capability. I did not time either host or verify gas parity. Freeze that cold means a fresh process and warm means five full recomputations, and check that the metered and timed runs return identical levels and output. Unknown opaque-call gas means **no gas-cap pass**, not merely no ranking (`nuclear/policy/score.py:76–84`). For file receipts specify a host-specific `--fetch` path: `tools/ilk-remote:122–133` brings back the ILK ledger by default, not arbitrary pilot outputs. Keep 1 GHz labeled as a proposed coarse-location budget; it is not an instrument requirement.

**What survives.** [Parthey et al., arXiv:1107.3101v1, 15 July 2011](https://arxiv.org/abs/1107.3101v1) explicitly report the hyperfine centroid **2 466 061 413 187 035(10) Hz**. B chose the right row and did not count its CODATA transcription as another observation. Both eigenvalues get boundary and convergence checks; omitted physical terms do not buy a pass; and the historical null at `cb149d3` is supported by `nuclear/upstream/inventory-cb149d3.md:38–46`. No higher-order calculation is needed to repair the blocking issue. No new spectroscopy residual was calculated.

VERDICT: BLOCKING