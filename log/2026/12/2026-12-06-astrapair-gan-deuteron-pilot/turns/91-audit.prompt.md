You are side B (astra-B); the other side is astra-A.

ROLE: auditor. Below is the QUESTION and the SYNTHESIS written by the other side from both plans. Audit it
as an attacker would (falsification, stress test, practical/stakeholder audit), and also check that it did not drop
a correct objection or misrepresent your side's plan. End with exactly one line:
VERDICT: BLOCKING  or  VERDICT: NO-BLOCKING-OBJECTIONS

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



===== SYNTHESIS =====
# `D-Bd-cal-v1` — exposed deuteron calibration replay

**Decision.** Compare the frozen asymmetric-tensor Part II Hamiltonian with Argonne \(v_{18}\) on one observable: the **positive total binding energy** of the \(J^\pi=1^+\) deuteron. Zero is a separated bare proton and neutron at rest in their centre-of-mass frame. Save the signed lowest eigenvalue \(E_0\) in MeV; report \(B_d=-E_0\) only when binding is established. Both interactions were adjusted to this observable. The comparison can establish how closely each reproduces it under specified numerical and resource limits—not which theory predicted it.

**Reference.** Freeze `63bcc0c:nuclear/data/refs.toml`, `ref.codata22.EBd`: **2224.56640 keV, standard uncertainty 0.00038 keV** ([Mohr et al., CODATA 2022, §II.B, Eq. 7; published 2025](https://doi.org/10.1103/RevModPhys.97.025002)). This is the Kessler 1999 capture-wavelength evaluation with silicon lattice calibration and recoil correction, not the photon energy, a per-nucleon energy, or an author’s rounded target. Only the grader reads `EBd`. Count one measurement group: Dewey’s recalibration, AME2020 and the evaluated neutron mass reuse the capture observation (`nuclear/data/README.md:309–330`). Log alternate editions with quotation, units, uncertainty and dependencies. In particular, preserve AME2020’s `…556…` prose discrepancy beside Table I’s `2224.56624(44)` input and `2224.5662(4)` adjusted value. Do not average editions or select one by agreement.

### Frozen forward calculations

- **T — asymmetric tensor.** Extract only the unpacker, required radial functions and triplet ground-state block from `cb149d3:Nuclear Geometry/trefoil_03_part2_fewbody_quantum_a1_to_a5.py` (M03, blob `8b1e2447`, lines 274–305). The manuscript changed at `d2bda8d`; the scripts did not. Require M03’s **own** 385 decoded little-endian binary64 words, SHA-256 `3badc1f24c8b44eeef5b2770a6fdb28dffbc44be23ab2913b80d5f23531d6301`. Use source literals, including \(\hbar c=197.3269804\) MeV fm and \(m_pc^2,m_nc^2=938.272088,939.565420\) MeV. Preserve the 960 radii from 0.02 to 24 fm, Gaussian potentials, `vt_ev[0]=0`, midpoint pocket kinetic stencil and endpoint rules. Interleave S,D; diagonal potentials are \(V_C,V_C-2V_T\), mixing is \(\sqrt8V_T\), and D includes the source centrifugal term. Request only eigenvalue index zero.
- **T fit ancestry.** M00 (`bd10c93e`, lines 396–417) uses empirical nucleon moments, \(G_B=0\), \(G_M=0.9\sqrt{\alpha}\hbar c\), and roots `solve_deut(g)+2.22457` for \(G_S\) **on the discrete operator**. Its singlet fit does not set this level. M01’s four-constraint fit and same-potential solver check are not additional tests. Unlike the H-line replay, refining this mesh and refitting the coupling could hide discretization error. Freeze bank **and** mesh; do not regenerate either to improve agreement.
- **C — conventional Argonne \(v_{18}\).** [Wiringa, Stoks & Schiavilla, 1994 v1, §§III,V and Table X](https://arxiv.org/html/nucl-th/9408016v1) explicitly fit NN data and the historical \(2.224575(9)\) MeV binding energy. Use [ANL `av18pot.f`, 4 April 2007 source vintage](https://www.phy.anl.gov/theory/research/av18/av18pot.f); I checked the served 19,939 bytes against SHA-256 `5afca12695a8899b58f88144b209ce0cacc624b58dc674d7579ecce9f2cc9675`. Compile with `gfortran -std=legacy -fdefault-real-8 -fdefault-double-8 -fno-fast-math -ffp-contract=off`; check ABI and `consts(1,...)` against binary64 literal evaluation, including `hc=197.327053`. Use those constants and `av18pw(1,0,1,1,0,1,-1,r,vpw)` including EM. Solve \(H=K[-I\,d^2/dr^2+\mathrm{diag}(0,6)/r^2]+V_{\rm pw}\), \(K=(\hbar c)^2/(2\mu_{pn}c^2)\), by centred differences with zero reduced radial functions at 0 and \(R\). Freeze \((R,h)\) in fm: \((36,.02),(48,.02),(48,.01),(48,.005)\). Score only the last; flag box change (1→2) or mesh change (3→4) exceeding 0.2 keV. These diagnostics are not continuum error bounds.

### Verification and decision

Use round-to-nearest binary64, no fast math or contraction; archive matrix hashes, hexadecimal energies and round-trip decimals. Score the **fixed discrete formulas**, not a continuum extrapolation. Use band storage throughout. Independently assemble the channel stencil and bound assembly error \(b_a\) by its maximum absolute row-error sum against directed interval evaluation of the frozen formulas; require \(b_a\le0.02\) eV. Bracket the reported lowest energy \(E\) by \(L,H\) of width ≤0.01 eV. Verify nonsingular endpoint shifts by 256-bit MPFR interval band \(LDL^\top\) inertia, with counts below the endpoints `(0,1)`. An uncertain pivot or non-isolation is not a binding verdict. Set \(b_s=\max(E-L,H-E)\). Require the independent band solve and cross-host **energy** agreement within 0.05 eV; retain both matrix hashes even if unequal. These checks resolve below the reference uncertainty.

If \(H+b_a<0\), report binding; if \(L-b_a\ge0\), record `no-bound-state`, scalar score `not-applicable`; otherwise record `binding-sign-unresolved`. For verified binding use signed \(d=B_d-B_{\rm ref}\) and margin \(U=2u_{\rm ref}+b_s+b_a\), in common units, conditional on fixed model inputs. Freeze \(\epsilon=1\) keV for **keV-level reproduction**, not metrological accuracy. Follow `nuclear/policy/score.py:30–50`: for an applicable score, violated freeze or demonstrably broken replay is `invalid`; missing verification, parity or margin is `unresolved`. Otherwise `pass` if \(|d|+U\le\epsilon\), `miss` if \(|d|-U>\epsilon\), else `unresolved`. Keep accuracy, target adjustment, public exposure, solver checks and resource delivery separate.

**Fallback.** Only if neither scheduled host yields a locally verified T ground-state enclosure, retain all T attempts and compare C with **evaluated mass closure**. A miss, certified nonbinding, sign ambiguity in a certified enclosure, or absent second-host parity is not a substitution trigger. Use only `codata22.{mp_u,mn_u,md_u,u_MeV}`: \(S=A_r(p)+A_r(n)-A_r(d)\), \(B_M=qS\), \(q=m_uc^2\) converted to keV. These are nuclear masses; a neutral H–D mass difference would require \(+I_H-I_D\). Check binary64 against exact rational arithmetic on the published decimal inputs to 0.001 eV. With actual arithmetic discrepancy \(b_M\), use \(U=2[u_{\rm ref}+|q|(u_p+u_n+u_d)+|S|u_q]+b_M\), a conservative first-order margin assuming no independence. This is a second calculation, not a second Hamiltonian or measurement.

### Execution and evidence

Wait for the pending atomic-pilot blocker; import is done. Before comparison, hash the extraction diff, worker, independent verifier, scorer, compilers and numerical libraries per host. Preflight the actual band driver/verifier on a synthetic order-19,198 matrix with known lowest level on cake and tosh; record enclosure, peak memory and watchdog behavior. Do not relax a failed gate using deuteron output.

For each host/method/attempt, exclusively reserve a fresh remote lane and unused result path with existing local parent. Proposed command:

```sh
tools/ilk-remote --lane "$lane" --no-merge --fetch "$out" "$host" -- \
  nuclear/cases/D-Bd-cal-v1/replay.sh "$method" "$attempt" "$out"
```

Use one CPU thread; cap each computational stage at 120 s and the whole remote worker process group, including build/checks, at 600 s. Log provisioning and transfers separately. Record one cold and three warm unmetered forward timings. Cap one scored setup plus forward evaluation at \(10^8\) weighted source gas under `nuclear/working-decisions.md:44–51`; retain primitive counts and separate fitting, diagnostics, verification and repeats. Opaque LAPACK/BLAS work, unpriced operations or missing setup counts preclude exact total, cap certification and gas ranking. Wall time is not gas.

Flush start and stage records independently of the worker. Preserve partial streams, hashes, exit/signal and elapsed time; verify fetched attempt ID and manifest even on launcher success. Recover by pulling from the retained lane, never by resyncing into it (`--delete`). Missing fields are null; timeout is not a physics miss. Cake’s archived exit 0 and 19 s cover **M00 only**. Its `−2.2246 MeV` print has a 50 eV rounding half-bin; its decoded export differs from M03’s bank. Neither the energy effect nor an isolated M03 result follows. Do not backfill missing digits.

### Open disagreements

Choose AV18 over the cheaper oscillator baseline because its binding-energy fit is documented for the actual interaction. Choose the larger worker and gas caps to accommodate AV18 assembly and independent verification; neither host’s delivery is established. Freeze these choices now. No new solve, residual, tuning or accuracy label.

VERDICT: SYNTHESIS