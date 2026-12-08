You are side A (astra-A); the other side is astra-B.

ROLE: reviser. Below is the QUESTION, YOUR current plan, and the OTHER SIDE'S attack on it. Produce your
complete revised plan (it must stand alone; it replaces your previous one). Before it, a short ledger: each
objection -> conceded / rebutted (why) / fixed (how). You may adopt the other side's ideas. End with the line:
VERDICT: REVISED

Repository root: /home/tom/Work/tries/2026-12-05-assembly-code-wt/nuclear. Run directory (read-only for you): log/2026/12/2026-12-06-astrapair-gan-deuteron-pilot.

Your final message must contain your complete reply; it is saved verbatim.


===== QUESTION =====
# What frozen comparison does the deuteron ground-state binding energy support?

Decide the **calibration** contract before computing a comparison; no new
residuals in this debate. Prior: a model tuned to the binding energy is a fit
regardless of how small its residual is. An evaluated mass difference can be a
second computational route but not a second independent measurement. Distinguish
the bare-nucleus threshold and binding energy (positive) from a negative
ground-state eigenvalue. Do not conflate atomic and nuclear masses or a rounded
printed target with the measured quantity.

Read `.tasks/task-nuclear-pilot-nucleus.md`, `nuclear/data/README.md` and
`refs.toml`, the pinned `nuclear/upstream/` inventory and history. Both theories
face the same observable. The author scripts were already launched for exposed
replay (cb149d3; unchanged scripts at d2bda8d). Their stdout/fit targets and
published literature are not blind data. Use only the relevant A=2
ground-state calculation, not other nuclides, reactions or applications. Name
the primary reference with edition and uncertainty, permitted constants, theory
and fit ancestry, executable conventional baseline, numerical and use tolerances
with rationale, status conventions, precision, gas and wall caps/when opaque
work is noncomparable. Give a limited portable replay path on cake/tosh and
one calibration-specific pitfall that did not arise for the H-line contract.
Advise on how to log a partial upstream run, missing data and conflicting
editions. No tuning or pass label now. Answer as a compact implementable contract.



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



===== CONTEXT FILE .tasks/task-nuclear-pilot-nucleus.md =====
---
id: task-nuclear-pilot-nucleus
level: low
status: pending
blocked_by: ["task-nuclear-pilot-atom", "task-nuclear-asymmetric-tensor-import"]
---

# Pilot one nuclear observable

Proposed next case: a stable light nucleus's ground-state observable, such
as deuteron binding energy. Pin evaluated measurement data and uncertainty.
Compare a conventional calculation with an asymmetric-tensor calculation if
the pinned upstream supplies a route to the same observable; document the
equations and fit inputs behind each. If no comparable upstream prediction
can be reproduced, record the gap and compare two runnable conventional
approaches. An evaluated value used to set model parameters only calibrates
the model for this datum.

Done when each runnable approach has an accuracy/gas/time receipt under the
same case contract, and the comparison identifies what the nuclear case
required that the atomic pilot did not.



===== YOUR PLAN =====
**Objection ledger**

- **Uncertainty and discretization — conceded.** Score the fixed discrete Hamiltonians, not a continuum extrapolation. Freeze the numerical enclosure, mass-route margin and rejection tests below.
- **Bank regeneration — conceded.** Fit ancestry, byte-for-byte regeneration and forward replay are three different claims. The cake receipt supports completion of M00 only.
- **Host feasibility — fixed.** Stage and hash the inputs before timing; preflight the toolchain; use band storage and request no eigenvectors.
- **Cost denominator and retrieval — fixed.** Separate one-answer cost from total attempt work, mark unpriced operations, and verify the fetched receipt independently of the remote exit code.

### `D-Bd-cal-v1` — exposed calibration replay

**Question and reference.** How closely do two previously fitted calculations reproduce the **total positive binding energy** of the \(J^\pi=1^+\) deuteron, and what does each fixed calculation cost to replay? Set zero at a bare proton and neutron separated at rest. Retain \(E_0\) in MeV; score \(B=-E_0\) only for a bound state. A certified nonnegative lowest energy is `no-bound-state`, not \(|E_0|\).

Freeze `nuclear/data/refs.toml` at `63bcc0c`, `codata22.EBd`: **2224.56640 keV, standard uncertainty 0.00038 keV** ([Mohr et al., CODATA 2022, §II.B, Eq. 7, published 2025](https://doi.org/10.1103/RevModPhys.97.025002)). This evaluates the Kessler 1999 wavelength using the silicon lattice scale and recoil; it is neither the photon energy nor a rounded model target. Only the grader reads `EBd`. Dewey 2006, AME2020 and the CODATA neutron mass share the underlying observation (`nuclear/data/README.md:309–330`). Keep edition, units, adjustment and quoted uncertainty for each; never average editions, switch targets after inspection or count extra votes.

**Frozen methods and inputs**

- **T — asymmetric-tensor Part II.** Use M03 blob `8b1e2447` at upstream `cb149d3`; the executable is unchanged at `d2bda8d`, despite revised prose. Decode the embedded 385 little-endian binary64 words. Preserve M03:274–305: 960 radii from .02 to 24 fm, Gaussian \(V_C,V_T\), `vt_ev[0]=0`, the midpoint pocket kinetic stencil and D centrifugal term, interleaved S/D mixing \(\sqrt8 V_T\) and D potential \(V_C-2V_T\). Omit unused singlet and eigenvector work. Use M03’s \(\hbar c=197.3269804\) MeV fm and proton/neutron rest energies 938.272088/939.565420 MeV. M00 (`bd10c93e`:339–436,506–512) fits kernels and roots `solve_deut(g)+2.22457` for \(G_S\) **on this grid**. The bank inherits geometry, empirical moments and \(G_M=0.9\sqrt{\alpha}\hbar c\); the separate singlet \(C_{FB}\) fit does not set this triplet level. Neither M01’s four-target fit nor a literature cross-check replaces T. Unlike the H-line normalization problem, the fitted coupling here depends on the numerical Hamiltonian: changing the grid and refitting would conceal that dependence.
- **C — conventional Argonne \(v_{18}\).** Stage [ANL `av18pot.f`](https://www.phy.anl.gov/theory/research/av18/av18pot.f), April 2007 correction vintage, required SHA-256 `5afca12695a8899b58f88144b209ce0cacc624b58dc674d7579ecce9f2cc9675`. Call `av18pw(1,0,1,1,0,1,-1,r,vpw)` including EM. Use `consts(1,...)`, \(K=(\hbar c)^2/(2\mu c^2)\), and \(H=K[-I\,d^2/dr^2+\mathrm{diag}(0,6)/r^2]+V_{\rm pw}\). Use centered differences, reduced radial functions zero at both ends. Freeze \((R,h)\) in fm at \((36,.02),(48,.02),(48,.01),(48,.005)\); score **only the last**. Flag first-to-second box change or third-to-fourth mesh change above 0.2 keV (one fifth of the use tolerance). These diagnostics neither bound continuum error nor change the discrete score. [Wiringa, Stoks & Schiavilla, 1994 v1, Table X; PRC 51, 38 (1995)](https://arxiv.org/abs/nucl-th/9408016) fit NN data **and** the historical binding energy 2.224575(9) MeV. No modernized constants or retuning.
- **M — conventional evaluated-data control.** Use only CODATA 2022 `mp_u,mn_u,md_u,u_MeV`: \(B_M=qS,\ S=(m_p+m_n)-m_d,\ q=u_{\rm MeV}\). These are nuclear masses; using neutral atoms instead would require \(+(I_H-I_D)\) on the atomic mass-difference energy. The neutron adjustment uses the capture datum. M is a second computational route, not a second measurement or Hamiltonian. Retain C and M if T cannot run; log the T gap.

**Numerical and accuracy contract.** Freeze driver, literal inputs, compiler flags and grader before comparison. Use round-to-nearest binary64, no fast math or contraction; store hex floats and round-trip decimals. Interleave S/D, forbid dense expansion. Bisect from below a Gershgorin lower bound to zero. Verify the final lower shift has zero negative eigenvalues and is nonsingular, and the upper shift has at least one negative eigenvalue, by bounded higher-precision band \(LDL^\top\) inertia tests. Indeterminate pivot or threshold sign means `numerical-unresolved`. Require enclosure width ≤0.01 eV. Return its rounded midpoint; \(b_s\) is its maximum distance to either endpoint. Separately bound assembly error \(b_a\) by the largest absolute row-error sum against outward-rounded high-precision evaluation of the frozen stencil and potential. Require \(b_a\le0.02\) eV; no bound, no certification. Require independently assembled banded LAPACK lowest value (`JOBZ='N'`) and cross-host midpoints to agree within 0.05 eV. These checks resolve below the observational uncertainty; agreement alone is not an enclosure.

After freeze, compute signed \(d=B-B_{\rm ref}\) using exact conversion of stored values. For T/C the margin is \(U=2u_{\rm ref}+b_s+b_a\), conditional on fixed model inputs. Do not add fit-target uncertainty, mesh changes or a conjectured theory error. For M require binary64 agreement with exact decimal-string arithmetic to 0.001 eV; use the actual absolute discrepancy \(b_M\). Freeze the conservative first-order margin \(U=2[u_{\rm ref}+|q|(u_p+u_n+u_d)+|S|u_q]+b_M\), in consistent units, rather than assuming independence. The scored reference is the published central estimate with its published uncertainty. Fix \(\epsilon=1\) keV for keV-level reproduction, not metrology: `within` if \(|d|+U\le\epsilon\), `outside` if \(|d|-U>\epsilon\), otherwise `unresolved`. Record exposure, target fit, derivation, numerical fidelity, accuracy and caps separately.

**Replay and receipts.** The attack’s decoded-bank hashes are `3badc1f2…31d6301` (M03) versus `5213b165…d652cddd` (cake M00); confirm full digests before execution. I checked the archived M00 receipt: exit 0, 19 s for the **whole builder**; no M03 receipt in that cake directory. This does not establish exact regeneration, M03 failure or A=2 forward cost. Use only the embedded bank for T.

Proposed invocation, separately for `h=cake,tosh`, with unique attempt ID `a` and case directory `p=nuclear/cases/D-Bd-cal-v1`:

`tools/ilk-remote --no-merge --fetch "$p/results/$h/$a" "$h" -- "$p/replay.sh" "$h" "$a"`

Preflight staged bytes, compiler/binary64 ABI, LAPACK and bounded-arithmetic verifier; host availability is unverified. One CPU thread; one cold and three warm unmetered timings. Cap each invocation of a computational stage at 120 s. Cap **one final-grid setup plus forward solve** at \(10^8\) weighted source gas using `nuclear/working-decisions.md`; retain primitive counts. Report other grids, certification, metering, repeats and total attempt work separately. Historical calibration cost is not zero or part of forward timing. Unpriced `acos`, opaque library work or unmetered setup means unknown total gas: no exact cap or efficiency comparison. Never convert seconds to gas.

Preserve partial stdout/stderr, hashes, environment, stage, exit/signal and wall interval; verify the returned manifest even on shell success. Missing values are null. Four-decimal MeV stdout has a 50 eV half-bin, not solver precision. Neither a stage marker nor published output completes a replay. No new residual or accuracy label is assigned.

VERDICT: REVISED


===== OTHER SIDE'S ATTACK ON YOUR PLAN =====
**BLOCKING — The proposed command can delete the evidence it is supposed to preserve.** A unique result path is not a unique remote lane. Without `--lane`, `tools/ilk-remote:27–28,58–79` selects the branch-named lane and runs `rsync --delete` **before** starting `replay.sh`. Suppose the earlier author run left partial stdout on cake, or this pilot finishes on tosh but its fetch fails. The next invocation from the same branch can remove those remote-only files before any manifest check sees them. This is a credible risk, not a claim that files were lost: the local cake archive contains only M00, and `nuclear/upstream/replay.sh:28–40` opens stdout before the child runs but writes its receipt only after the child returns.

Use a fresh, confirmed-unused `--lane "D-Bd-cal-v1-$h-$a"` for every attempt; never sync into an old evidence lane to inspect or recover it. Create the local fetch parent first. On a failed fetch, retrieve from the retained lane **without another sync**. Verify the attempt ID, hashes and completion state locally: `tools/ilk-remote:130–138` returns the remote command status, not the fetch status. This blocks acting on the invocation as written, **not** freezing the physics contract.

**MINOR — Make the numerical checks control the accuracy status explicitly.** The enclosure and assembly margin fix the earlier uncertainty objection. But consider a certified interval for one assembled matrix and an independently assembled LAPACK result outside the 0.05 eV gate. The scalar margin may still satisfy the 1 keV inequality. That is a replay discrepancy to investigate, not permission to report `within`. Use the existing order in `nuclear/policy/score.py:30–50`: established broken replay or violated freeze → `invalid`; unknown verification or missing required host parity → `unresolved`; apply the scalar inequalities only to intact, verified rows. Keep box/mesh sensitivity separate. For threshold cases, apply the sign test to the **assembly-expanded** eigenvalue enclosure \([L-b_a,H+b_a]\): upper endpoint negative gives binding; lower endpoint nonnegative gives `no-bound-state`; overlap with zero is unresolved.

**MINOR — Restore the compiler detail and bound the whole host workload.** The [ANL source, correction dated 4 April 2007](https://www.phy.anl.gov/theory/research/av18/av18pot.f), note 4, explicitly requires binary64 **literals**, not just binary64 arguments. For example, its unsuffixed `hc=197.327053` rounded first to binary32 becomes `197.32705688476562` when widened. An eight-byte ABI test alone misses that error. Restore the original proposal’s `gfortran -std=legacy -fdefault-real-8 -fdefault-double-8 -ffp-contract=off` or equivalent and test `consts(1,...)` against the intended literals before solving. I could read the ANL source but could not independently verify its raw-byte digest; direct retrieval returned HTTP 403. A missing verified copy is a pending C row, not grounds to substitute coefficients.

The final C matrix has 19,198 scalar unknowns; eigenvalues-only band storage is sensible. Neither the bounded-arithmetic verifier nor its runtime on either host is established. Name the verifier/build in the frozen manifest and set a supervisor deadline per **host/method attempt**, not just 120 s per arbitrarily split stage. A timeout is a delivery result, not evidence against the interaction. Planning can proceed now; `.tasks/task-nuclear-pilot-nucleus.md:3–5` still lists the pending atomic pilot as an execution prerequisite.

**What survives attack.** Both methods address the same positive bare binding energy and both have documented binding-fit ancestry. [Wiringa, Stoks & Schiavilla, 1994 v1, §V and Table X](https://arxiv.org/html/nucl-th/9408016v1) say “fit exactly by construction”; M00:396–417 explicitly solves against the negative fit literal on the specified grid. [CODATA 2022, §II.B, Eq. 7](https://arxiv.org/html/2409.03787v1) gives **2224.56640(38) keV**; `nuclear/data/README.md:309–330` establishes why evaluated neutron-mass closure is not another measurement. I independently decoded the M03 bank and the archived cake M00 output and confirmed the two different SHA-256 digests reported in the prior attack. That supports using the embedded bank for forward replay without claiming exact regeneration. No new energy or residual was computed.

VERDICT: BLOCKING