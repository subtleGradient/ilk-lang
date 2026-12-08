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
**Freeze `D-Bd-cal-v1` as an exposed calibration replay.** The question is how closely two *fixed, previously fitted* calculations return the binding energy, and at what replay cost. It is not which theory predicted the deuteron. There is one scored observable and one reference-observation group.

**Observable and reference.** Set zero at the rest energy of a separated bare proton and neutron at zero relative momentum. For the deuteron ground state \(J^\pi=1^+\), return the lowest eigenvalue \(E_0<0\) in MeV and score \(B=-E_0>0\); retain both signs in the receipt. A nonnegative lowest eigenvalue is `no-bound-state`, not a binding energy obtained by taking an absolute value. Score the **total**, not the energy per nucleon or the photon energy. Freeze `codata22.EBd` in `nuclear/data/refs.toml` at `63bcc0c`: **2224.56640 keV, standard uncertainty 0.00038 keV**. [Mohr et al., CODATA 2022, §II.B, Eq. 7, arXiv:2409.03787v1](https://arxiv.org/html/2409.03787v1) evaluates the Kessler 1999 wavelength with the silicon lattice scale and deuteron recoil. Only the scorer reads this entry.

| Method | Frozen calculation and permitted inputs | Target ancestry |
|---|---|---|
| **U: asymmetric-tensor Part II** | Use the embedded 385 little-endian binary64 bank in `trefoil_03_part2_fewbody_quantum_a1_to_a5.py` (M03). Extract only unpacking, the radial Gaussian evaluation and the bound-state slice at lines 274–305; omit unused singlet evaluation. Preserve `linspace(.02,24,960)` fm, midpoint pocket kinetic terms, D centrifugal term, `vt_ev[0]=0`, S/D tensor off-diagonal \(\sqrt8 V_T\), D diagonal \(V_C-2V_T\), and lowest band eigenvalue. Use M03's own \(\hbar c=197.3269804,\ m_pc^2=938.272088,\ m_nc^2=939.565420\), not replacement constants. | M00:339–416 fits Gaussian kernels, then roots `solve_deut(g)+2.22457` for \(G_S\) **on that discrete Hamiltonian**. The bank also inherits fixed \(G_M=0.9\sqrt{\alpha}\hbar c\), empirical magnetic moments, geometry and a separate singlet \(C_{FB}\) fit; the latter is not a second constraint in the triplet solve. M00:506–512 explicitly locks the fitted combinations into the bank. Using coefficients without opening the fit-target file at runtime is still a fit. |
| **C: conventional Argonne \(v_{18}\)** | Use Wiringa's [ANL `av18pot.f`](https://www.phy.anl.gov/theory/research/av18/av18pot.f), April 2007 correction vintage, fetched SHA-256 `5afca12695a8899b58f88144b209ce0cacc624b58dc674d7579ecce9f2cc9675`. Call `av18pw(1,0,1,1,0,1,-1,r,vpw)` for the full coupled \(np\) potential including EM. Solve \(H=K[-I\,d^2/dr^2+\mathrm{diag}(0,6)/r^2]+V_{\rm pw}(r)\), \(K=(\hbar c)^2/(2\mu c^2)\), with masses and constants from `consts(1,...)`. Use reduced radial functions zero at 0 and \(R\), centered three-point differences on interior sites. Predeclare \((R,h)=(36,.02),(48,.02),(48,.01),(48,.005)\) fm; report the **last** grid, not the closest result. | [Wiringa, Stoks & Schiavilla, PRC 51, 38 (1995), arXiv:nucl-th/9408016v1](https://arxiv.org/abs/nucl-th/9408016): NN data **and deuteron binding** entered the fit; its historical target is 2.224575(9) MeV. Do not modernize the potential or refit it to CODATA. A literature table is not execution evidence. |
| **M: conventional mass identity/control** | Evaluate `((mp_u + mn_u) - md_u) * u_MeV` from the four `codata22` entries only; check binary64 against decimal arithmetic on the printed strings. These are **nuclear** masses. For neutral H/D the mass difference would require adding \(I_H-I_D\) to \([M_H+m_n-M_D]c^2\). | CODATA determines \(m_n\) using the same capture datum. This is an evaluated-data reconstruction, not an independent Hamiltonian or measurement. Keep C and M if U is unavailable; retain the missing U row. |

**Numerical and use gates.** Use round-to-nearest binary64, no fast-math, no implicit contraction in our code; retain hex outputs and round-trip decimal strings. Compile the Fortran with binary64 real literals (e.g. `gfortran -std=legacy -fdefault-real-8 -fdefault-double-8 -ffp-contract=off`). For U and C bracket the lowest discrete eigenvalue by bisection from below the Gershgorin lower bound to zero, testing positive definiteness of the shifted block tridiagonal by block Cholesky. Require a valid bracket of width ≤0.01 eV and agreement within 0.05 eV with a separately assembled banded LAPACK lowest-eigenvalue check and across hosts. Ambiguous pivots require verification, not a silently altered matrix. These checks resolve well below one reference standard uncertainty. For C require box change and final mesh change each ≤0.2 keV as stability diagnostics; they are not rigorous continuum error bounds. For U the claim is expressly about the fitted grid, not the continuum: **refitting at each new mesh would conceal discretization error**. H-line shared normalization did not require freezing a potential calibrated on the solver grid.

Freeze absolute use tolerance **1 keV** for reproducing a MeV-scale level to keV accuracy, not for metrology. Report signed \(d=B-B_{\rm ref}\) in keV after freeze only. For the specified fixed-output comparison use \(U=2u(d)+\) justified absolute bounds, including numerical and rounding effects once. Use joint covariance for shared inputs, or a documented conservative bound; no independent quadrature by default. Keep printed model literals fixed for replay; do not interpret that conditioning as zero physical parameter uncertainty. Future accuracy statuses: within tolerance if \(|d|+U\le1\) keV, outside if \(|d|-U>1\) keV, otherwise unresolved. Missing margin or failed numerical verification cannot certify agreement. Keep fit, exposure, derivation, solver fidelity, accuracy, and resource statuses separate.

**Replay and cost.** Cheapest first step: verify source hashes, bank length/order and existing receipts without executing a model. M00/M03 blobs `bd10c93e`/`8b1e2447` are identical at `cb149d3` and `d2bda8d`; the alternate M01 four-target fit and changed prose are not interchangeable evidence. Freeze the A=2-only driver, grader, input bytes and build manifest before comparison. Proposed command once implemented: `tools/ilk-remote --no-merge --fetch nuclear/cases/D-Bd-cal-v1/results/$h/ $h -- nuclear/cases/D-Bd-cal-v1/replay.sh $h` separately for `h=cake,tosh`. Use one CPU thread, one fresh-process cold run and three unmetered warm trials; 120 s per invocation and \(10^8\) weighted source gas per setup-plus-forward solve as laptop pilot ceilings, not measured costs. Apply `nuclear/working-decisions.md` primitive prices; itemize table generation, solve, verifier and historical calibration separately. A supplied bank is not free to derive. Opaque BLAS/LAPACK or unmetered setup means unknown total gas, no exact gas-cap or end-to-end efficiency claim; wall time is not gas. No whole-suite launch.

Archive partial stdout/stderr, hashes, host/environment, exit/signal, wall interval and last completed stage. A printed four-decimal MeV line alone has a half-bin of 50 eV; it cannot verify the numerical gate. Missing output is null, not zero; an interrupted suite is not a completed replay. Preserve Dewey/AME2020 and older fit targets as edition-tagged provenance, not alternative scoring targets or extra votes. Hash mismatch, unavailable compiler/data, or irreproducible matrix stops the affected row. No residual, host timing, or outcome is asserted here.

VERDICT: PROPOSAL


===== OTHER SIDE'S ATTACK ON YOUR PLAN =====
**BLOCKING — Freeze what the uncertainty margin covers and how it is computed.** The 1 keV use tolerance is clear; the rule for constructing \(U\) is not. Two implementers could obtain the same four AV18 eigenvalues and assign different accuracy statuses: one could score the specified last-grid output, the other could include the last mesh change as an error bound on the continuum AV18 energy. The proposal correctly says that change is *not* such a bound. Make the scored quantity explicitly the **fixed discrete output** for both Hamiltonians. Give the box and mesh diagnostics their own status; a failure disqualifies a claim about continuum fidelity, not the observation that the frozen program returned a particular number.

Freeze the margin recipe before scoring. For U and C, conditional on the literal model inputs, the observational standard uncertainty is the reference's 0.38 eV; do not add the historical fit-target uncertainty as an independent measurement. Return the bracket midpoint and specify how its endpoints are verified. A binary64 Cholesky branch near a zero pivot and agreement with LAPACK to 0.05 eV are useful checks, but neither alone proves a 0.01 eV enclosure. A practical repair is to verify definiteness at the two final endpoints with higher-precision bounded arithmetic, account for matrix assembly rounding separately, and return `numerical-unresolved` if either sign is indeterminate. For M, preselect the covariance source or the conservative sum of absolute sensitivity-weighted standard uncertainties including the reference. Set a binary64-versus-decimal tolerance for M; “check” has no rejection criterion. This closes a real opportunity to choose the margin after seeing which side of a boundary a result occupies.

**BLOCKING for derivation or cost credit — The available cake receipt did not regenerate the embedded M03 bank byte-for-byte.** I decoded the two `STEP12_BANK_B85` literals with Python (`ast.literal_eval`, base85, zlib, SHA-256); this compares input bytes, not energies:

| Source | Decompressed bytes | SHA-256 |
|---|---:|---|
| M03, blob `8b1e2447`, lines 71–112 | 3080 | `3badc1f24c8b44eeef5b2770a6fdb28dffbc44be23ab2913b80d5f23531d6301` |
| `nuclear/upstream/replay/cb149d3/cake/trefoil_00_build_step12_bank.out`, lines 20 onward | 3080 | `5213b165a73bc66fc60d937786a6749dd08ea81ddc2a1709b4c9bf23d652cddd` |

Of 385 eight-byte words, 286 differ, including 20 each in `VC_pn_ev` and `VT_pn_ev` and all five `s_pn` words (layout: M03:123–135). This establishes neither a significant energy difference nor a different fitting objective. **Keep A's choice of the embedded bank**; distinguish `fit ancestry documented`, `exact bank regeneration not established`, and `forward replay from embedded bank`. The cake M00 receipt at `9d6c1dc` records exit 0 and 19 wall seconds for the **whole builder**, not the cost of deriving those exact M03 bytes or of the A=2-only forward solve. It is a completed module in a partially evidenced suite. `git ls-files` shows no corresponding archived M03 receipt there. Do not turn that absence into a claim that M03 failed, or stop a valid embedded-bank replay because a *different artifact* has a different hash.

**MINOR — Make the limited host path actually limited.** At \(R=48,\ h=.005\), C has 19,198 scalar unknowns. One dense binary64 square array is 2.75 GiB. “Banded” alone does not rule that out: upstream M03:304 requests an eigenvector; [LAPACK `DSBEVX`, v3.12.1](https://github.com/Reference-LAPACK/lapack/blob/v3.12.1/SRC/dsbevx.f) uses a square transformation workspace for vectors but does not reference it for `JOBZ='N'`. Specify eigenvalues only for the large verifier, interleave S/D, and forbid dense expansion. `tools/ilk-remote:91–112` provisions `ilk-python`, not a guaranteed `gfortran`. Preflight the compiler, binary64 ABI, and ANL file hash before either timed run. I could read the [ANL source](https://www.phy.anl.gov/theory/research/av18/av18pot.f) via webfetch, but direct Python retrieval returned HTTP 403; I did not independently verify its raw-byte digest or either host runtime. Stage the verified bytes once rather than depending on network access inside each replay.

**MINOR — Specify the resource denominator.** Distinguish the scored final-grid setup-plus-solve from the other three C grids, verifier, meter and timing repeats. Report both one-answer cost and total attempt work. ANL `empot` executes `acos(-1.)` at source level; the proposed schedule does not price `acos`. Freeze constant setup explicitly or mark that portion unpriced, not zero. A timeout or missing receipt must survive retrieval: `tools/ilk-remote:130–138` returns the remote command status even if fetching evidence failed. Use attempt-specific paths and verify the returned manifest, not just shell success.

**What survives attack.** The threshold, sign, total-energy convention, atomic ionization correction and one-observation grouping are right (`nuclear/data/README.md:309–330`). The AV18 channel and nonrelativistic kinetics are supported by [Wiringa, Stoks & Schiavilla, 1994 v1, §§III,V and Table X](https://arxiv.org/html/nucl-th/9408016v1), which explicitly says the binding energy was “fit exactly by construction.” M00:396–416 independently settles the fit classification for U; unchanged scripts and changed prose are documented in `changes-cb149d3-to-d2bda8d.md:22–28,46–64`. Neither a more precise replay nor a different experimental edition changes that classification. No new energy or residual was computed.

VERDICT: BLOCKING