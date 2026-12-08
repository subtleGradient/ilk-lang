You are side B (astra-B); the other side is astra-A.

ROLE: attacker. Below is the QUESTION and the OTHER SIDE'S current plan. Attack it, quads-prep style:
1. Falsification: facts, files or published measurements that contradict it (check them; cite them).
2. Stress test: what-ifs and edge cases that break it (be creative, then judge which are real).
3. Practical and stakeholder audit: will it actually run on the available hardware and budget, and will the intent
   holder accept it? Name unstated fears or trust objections if they would sink it.
Rank objections as BLOCKING (the plan is wrong or unsafe to act on until fixed) or MINOR. Say what the plan gets
right too, briefly. End with exactly one line: VERDICT: BLOCKING  or  VERDICT: NO-BLOCKING-OBJECTIONS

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



===== OTHER SIDE'S PLAN =====
**Objection ledger**

- **Evidence loss — conceded and fixed.** `tools/ilk-remote:73–79` syncs with `--delete`; a unique output filename does not protect a reused lane. Reserve a fresh lane per host, method and attempt. Recover evidence by copying *from* that lane, never by syncing into it.
- **Numerical gates — conceded and fixed.** Verify the replay before scoring accuracy. Test binding on the eigenvalue enclosure expanded for assembly error, not on the sign of the returned midpoint.
- **Fortran precision and host budget — conceded and fixed.** Test literal precision as well as the ABI, pin the verifier build, and impose a deadline on the whole method attempt. Neither host runtime is established.

### `D-Bd-cal-v1` — exposed calibration replay

**Claim.** Compare how closely two fixed, previously fitted Hamiltonians reproduce one datum: the **total positive binding energy** of the \(J^\pi=1^+\) deuteron. Zero energy is a bare proton and neutron separated at rest. Retain the signed lowest eigenvalue \(E_0\) in MeV; report \(B=-E_0\) only for a bound state. Neither agreement nor a small forward cost establishes predictive power.

**Reference.** Freeze `nuclear/data/refs.toml` at `63bcc0c`, key `codata22.EBd`: **2224.56640 keV, standard uncertainty 0.00038 keV** ([CODATA 2022, Mohr et al., §II.B, Eq. 7, published 2025](https://doi.org/10.1103/RevModPhys.97.025002)). This is the evaluation of the Kessler 1999 wavelength with silicon lattice calibration and recoil, not the photon energy, energy per nucleon, or an author's printed target. Only the grader reads `EBd`. Log alternate editions with their units, uncertainty, reduction and dependencies. Dewey 2006, AME2020 and the CODATA neutron adjustment reuse the observation (`nuclear/data/README.md:309–330`); neither average them nor switch editions after inspection. Record AME’s prose/table discrepancy rather than silently correcting its prose.

**Frozen methods and allowed inputs**

- **T — asymmetric-tensor Part II.** Use M03 blob `8b1e2447` at `cb149d3`; the scripts are unchanged at `d2bda8d`, not the manuscript. Use its embedded 385 little-endian binary64 words, \(\hbar c=197.3269804\) MeV fm and \(m_pc^2,m_nc^2=938.272088,939.565420\) MeV. Reproduce M03:274–305: 960 radii from .02 to 24 fm, Gaussian central and tensor potentials, `vt_ev[0]=0`, midpoint pocket kinetic stencil, D centrifugal term, \(\sqrt8 V_T\) mixing and \(V_C-2V_T\) D diagonal potential. Request only the lowest eigenvalue. M00 blob `bd10c93e` builds kernels with empirical moments and \(G_M=0.9\sqrt{\alpha}\hbar c\), then roots `solve_deut(g)+2.22457` for \(G_S\) **on this grid**. Its singlet fit does not set this level. M01’s four-constraint calibration and its solver cross-check are not additional tests. Unlike the H-line contract, a coupling here was fitted using the discretized eigenproblem itself: refining the grid and refitting would hide that dependence.
- **C — conventional Argonne \(v_{18}\).** Stage [ANL `av18pot.f`, 4 April 2007 correction vintage](https://www.phy.anl.gov/theory/research/av18/av18pot.f); require SHA-256 `5afca12695a8899b58f88144b209ce0cacc624b58dc674d7579ecce9f2cc9675`. I checked the source text, not its raw-byte digest. Compile with `gfortran -std=legacy -fdefault-real-8 -fdefault-double-8 -fno-fast-math -ffp-contract=off`. Check `consts(1,...)` against binary64 evaluation of its literals, including `hc=197.327053`. Use its constants and `av18pw(1,0,1,1,0,1,-1,r,vpw)` including EM. Solve \(H=K[-I\,d^2/dr^2+\mathrm{diag}(0,6)/r^2]+V_{\rm pw}\), \(K=(\hbar c)^2/(2\mu c^2)\), with \(pn\) reduced mass, centered differences and zero reduced radial functions at both boundaries. Freeze \((R,h)\) in fm: \((36,.02),(48,.02),(48,.01),(48,.005)\); score only the last. Flag box change (1→2) or mesh change (3→4) above 0.2 keV, one fifth of the use tolerance; neither is a continuum error bound. [Wiringa, Stoks & Schiavilla, 1994 v1, §V and Table X](https://arxiv.org/html/nucl-th/9408016v1) fit NN data **and** the historical 2.224575(9) MeV binding energy. No retuning.
- **M — conventional mass closure.** Use only `codata22.{mp_u,mn_u,md_u,u_MeV}`: \(B_M=qS,\ S=(m_p+m_n)-m_d,\ q=u_{\rm MeV}\), masses expressed numerically in u. These are nuclear masses; a neutral-atom difference would need \(+(I_H-I_D)\) in energy units. M is a second computational route, not a second measurement or a Hamiltonian. If T is unavailable, report the gap and retain C and M.

**Verification and scoring.** Freeze worker, inputs, build recipes and grader hashes before comparison. Use round-to-nearest binary64, no contraction; save hex and round-trip decimals. For T/C score the *fixed discrete Hamiltonian*. Interleave S/D in band storage, never dense. Bisect for the lowest eigenvalue between outward Gershgorin bounds. Certify final endpoints \(L,H\) by band \(LDL^\top\) inertia (nonsingular shifts, zero negative eigenvalues at \(L\), at least one at \(H\)). Proposed verifier: `verify_band.c`, MPFR directed interval operations at 256 bits; pin its source, MPFR/GMP versions, compiler and executable hashes in the manifest. Indeterminate pivot means unresolved. Require width ≤0.01 eV; \(b_s\) is the rounded midpoint’s maximum distance to either endpoint. Bound assembly error \(b_a\) by maximum absolute row-error sum against interval evaluation of the frozen formulas; require ≤0.02 eV. For \([L-b_a,H+b_a]\), upper endpoint negative establishes binding; lower endpoint nonnegative gives `no-bound-state` (no scalar binding score); otherwise unresolved. Require independent band assembly and LAPACK lowest value (`JOBZ='N'`), and cake/tosh parity, within 0.05 eV. These gates resolve below the reference uncertainty.

Use `nuclear/policy/score.py:30–50` precedence: violated freeze or demonstrated broken replay → `invalid`; missing verification, parity or margin → `unresolved`. Only then grade signed \(d=B-B_{\rm ref}\). For T/C use \(U=2u_{\rm ref}+b_s+b_a\), conditional on fixed inputs. For M require binary64 agreement with exact decimal-input arithmetic to 0.001 eV; use the actual discrepancy \(b_M\) and conservative first-order \(U=2[u_{\rm ref}+|q|(u_p+u_n+u_d)+|S|u_q]+b_M\), in common units. This assumes no independence. Freeze \(\epsilon=1\) keV for keV-level reproduction: within if \(|d|+U\le\epsilon\), outside if \(|d|-U>\epsilon\), otherwise unresolved. Keep accuracy, fit ancestry, exposure, numerical checks and delivery separate.

**Execution and custody.** Import is done; the atomic pilot prerequisite remains pending. After clearance, stage verified sources offline. For each `h=cake,tosh`, `m=T,C,M`, use a new UUID `a`, `p=nuclear/cases/D-Bd-cal-v1`, `r=$p/results/$h/$a`, `lane=D-Bd-cal-v1-$h-$m-$a`. Reserve the unused remote `~/ilk-lanes/$lane` by exclusive `mkdir` (cake SSH target `lila@cake`); abort on collision. Create the local fetch parent, require `$r` absent, then invoke the proposed worker:

`tools/ilk-remote --lane "$lane" --no-merge --fetch "$r" "$h" -- "$p/replay.sh" "$h" "$m" "$a"`

One CPU thread; remote supervisor limits the entire worker process group to 600 s including build/checks, each computational stage to 120 s. Record cold and three warm unmetered forward timings. Cap **one final setup plus forward answer** at \(10^8\) weighted source gas per `nuclear/working-decisions.md`; retain primitive counts. Report diagnostics, verifier, repeats, historical fitting and total attempt work separately. Unpriced `acos`, opaque libraries or missing setup counts preclude exact total gas and gas ranking; never convert wall time to gas.

Write start record before launch; preserve partial streams, stage, hashes, environment, exit/signal and elapsed time. Verify fetched attempt ID, manifest, hashes and completion locally regardless of command status; recover by read-only pull from the retained lane. Missing inputs/results are null; timeout is not a physics miss. Cake’s archived 19 s, exit 0 receipt covers **M00 only**; its decoded bank differs from M03’s. Neither exact regeneration nor an M03 failure follows. Four-decimal MeV stdout has a 50 eV half-bin; it is not a precision receipt. No new comparison or accuracy label now.

VERDICT: REVISED