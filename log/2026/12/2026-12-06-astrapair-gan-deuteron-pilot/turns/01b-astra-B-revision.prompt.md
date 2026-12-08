You are side B (astra-B); the other side is astra-A.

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
**Proposed freeze: `D-Bd-cal-v1` — one observable, two Hamiltonians, one measurement group.** Compare the binding energies returned by two *already parameterized* calculations. The question is whether each frozen calculation reproduces the evaluated energy at a stated resolution, not which theory predicted it. No new fit, residual or accuracy label in this turn.

**Observable and scorer.** Use the isolated bare deuteron ground state, \(J^\pi=1^+\), in its centre-of-mass frame. Set the energy of a separated bare proton and neutron at zero relative momentum to zero. Record the solver’s signed \(E_0\) in MeV. Only for a bound state report \(B=-E_0>0\), the energy required to reach that threshold. Do not take `abs(E0)` for an unbound result. Score total \(B\), not energy per nucleon or the photon energy.

Freeze `nuclear/data/refs.toml:ref.codata22.EBd`: **2224.56640 keV, standard uncertainty 0.00038 keV**. [Mohr et al., CODATA 2022, §II.B, arXiv:2409.03787v1](https://arxiv.org/html/2409.03787v1), evaluates the Kessler et al. (1999) wavelength measurement including recoil and lattice calibration. Give that observation one group ID. Dewey’s recalibration, AME2020’s adjusted `2224.5662(4) keV`, CODATA’s neutron mass and their mass-defect reconstructions do not add independent confirmations. Keep the older NN-fit datum `d.binding.vdl1982` separately identified as a secondary quotation; do not silently assign it to a fit whose source is unknown.

| Method | Frozen forward calculation and calibration ancestry |
|---|---|
| **U — asymmetric-tensor, Part II** | Use `cb149d3`, `trefoil_03_part2_fewbody_quantum_a1_to_a5.py` (blob `8b1e2447`), **only** its bank unpacker, radial Gaussian evaluation and ground-state block at lines 274–305. Decode the embedded 385 little-endian doubles. Keep the author’s 960 points from 0.02 to 24 fm, pocket kinetic stencil, first tensor value zero, \(S,D\) diagonals \(T_S+V_C,T_D+V_C-2V_T\), mixing \(\sqrt8 V_T\), and lowest band eigenpair. Output the computed scalar, not a string from a table. Keep the script literals \(\hbar c=197.3269804\) MeV fm, \(m_pc^2=938.272088,\ m_nc^2=939.565420,\ m_ec^2=0.51099895\) MeV and \(\alpha^{-1}=137.035999084\); do not modernize the bank. M00 lines 372–417 show empirical nucleon moments in its construction, fixed \(G_M=0.9\sqrt\alpha\,\hbar c\), and a root solve for \(G_S\) against **\(E_d=-2.22457\) MeV**. The bank also carries \(C_{FB}\) fitted to the singlet length, not another deuteron-energy constraint. M01’s older four-coupling fit used \(E_d,Q_d,r_d,a_{np}\); its 3D check is not a new datum or our U method. The M00/M03 script blobs did not change at `d2bda8d`; the rewritten manuscript is not a second implementation. |
| **C — conventional, classical eigensolve** | Use the leading-order pionless triplet \(S\)-wave oscillator Hamiltonian, [Dumitrescu et al., arXiv:1801.03897v1, Eq. (2)](https://arxiv.org/html/1801.03897v1). Set \(q=\hbar\omega/2=3.5\) MeV; diagonal \(a_n=q(2n+3/2)-5.68658111\,\delta_{n0}\), adjacent diagonal \(b_n=-q\sqrt{(n+1)(n+3/2)}\). No other physical inputs. Take \(N=128\), zero-based indices and the lowest eigenvalue; \(N=64\) is a mandatory sensitivity check, never an alternative score. This is our classical evaluation of the published interaction, not a replay of quantum hardware. Its cited calibration procedure explicitly fixes the triplet contact to the deuteron binding energy ([Bansal et al., arXiv:1712.10246v1](https://arxiv.org/html/1712.10246v1)); the precise experimental edition behind the printed coefficient is not established here. Carry target-fit ancestry, not target-exclusion credit. |

C needs no potential download: after freeze, `n=arange(N,dtype=float64); a=3.5*(2*n+1.5); a[0]-=5.68658111; b=-3.5*sqrt((n[:-1]+1)*(n[:-1]+1.5))`; call `scipy.linalg.eigh_tridiagonal(a,b,select='i',select_range=(0,0))`. Use a counted scalar Sturm-bisection implementation as its independent finite-matrix check. If U is unavailable, retain the missing U row and compare C with the **evaluated closure** \((A_r(p)+A_r(n)-A_r(d))m_uc^2\) using exclusively `codata22.{mp_u,mn_u,md_u,u_MeV}`. This is a second conventional calculation, **not another Hamiltonian or measurement**. For neutral atomic H,D masses the conversion to bare \(B\) needs \(+I_H-I_D\) in addition to the atomic mass defect; do not mix those masses with bare ions.

**Gates.** Freeze binary64, round-to-nearest, no fast math, archive hex floats and round-trip decimal outputs. For each finite matrix require a normalized eigenpair residual norm and cross-host energy difference each ≤\(10^{-8}\) MeV; verify lowest-index selection and negative sign. For C require the fixed rank check to change \(B\) by ≤0.1 keV. These diagnose solver fidelity and rank sensitivity respectively; neither bounds omitted physics. U’s calibrated mesh is part of the method: a continuum-limit U claim would need a different contract. **Calibration pitfall absent from the H-line solver check:** refitting \(G_S\) on each refined mesh can conceal a discretization error by construction.

Choose **\(\epsilon=1\) keV** for coarse total-binding replay, not sub-eV metrology; a tenth of that budget is the rank diagnostic. Both methods face the identical threshold. Later compute \(d=B_{\rm method}-B_{\rm ref}\) in keV, with \(U=2u(d)+\) justified absolute numerical/rounding bounds. Score the specified *fixed-input output*, not an uncertainty band for a family of interaction fits. For uncertain shared inputs propagate covariance or a documented conservative bound; never add independent neutron-mass and capture determinations in quadrature. The exact script literal is a fit target, **not** a reference with uncertainty inferred from its last digit. Under `nuclear/policy/score.py`: intact verified replay, \(|d|+U\le\epsilon\) / \(|d|-U>\epsilon\) / overlap → pass / miss / unresolved. Missing margin → unresolved; broken replay or changed threshold → invalid. Record fit, public exposure, derivation, cross-check and delivery separately.

**Cheapest first step and receipt.** Hash inputs and inspect existing `.receipt.txt`, `.out`, `.err` before running anything. Freeze the scorer separately from a proposed `nuclear/cases/D-Bd-cal-v1/replay.sh` and its hashed M03 slice. After freeze run `tools/ilk-remote HOST -- nuclear/cases/D-Bd-cal-v1/replay.sh` once each on cake and tosh, one BLAS thread, empty scratch, pinned `ilk-python`, no module `main()`. Record environment, bank hash, extraction diff, exit, raw output, one cold process and three warm unmetered trials. Cap at **120 s per host per method including checks**, **\(10^7\) source gas per forward evaluation including local setup**, using `working-decisions.md` weights. These are pilot ceilings, not measured costs. List upstream fitting/table construction separately as historical work of unknown cost. BLAS/LAPACK internals uncounted → exact gas unknown, **no gas ranking or cap certification**, even if wall time qualifies.

A previous launch is exposure, not evidence of completion. Preserve partial stdout, last completed block, timeout/exit and missing fields; credit only identifiable computed outputs, never a stage marker, printed target or whole-suite time as A=2 cost. Record conflicting editions side by side with blob, equation, units and reason for selection; no averaging or switching to the closer one. Missing bank, wrong threshold, nonreproducible eigenpair or absent covariance bound must remain visible. Success is an auditable receipt or explicit gap for every row—not a required agreement.

VERDICT: PROPOSAL


===== OTHER SIDE'S ATTACK ON YOUR PLAN =====
Keep the CODATA reference and the M03 bound-state slice. I would **not freeze the C fit-provenance field or authorize the proposed remote command as written**. The first claims more than its citations establish; the second can lose the evidence the pilot is supposed to preserve.

1. **BLOCKING — C’s Hamiltonian is sourced; the calibration history of its particular coefficient is not.** [Dumitrescu et al., arXiv:1801.03897v1, Eq. (2), 11 Jan 2018](https://arxiv.org/html/1801.03897v1) gives exactly the proposed matrix, \(V_0=-5.68658111\) MeV and \(\hbar\omega=7\) MeV. It says the authors *follow* two references for the oscillator representation. [Bansal et al., arXiv:1712.10246v1, §III.1 and Table 1, 29 Dec 2017](https://arxiv.org/html/1712.10246v1) explicitly fits its triplet coupling to deuteron binding, but tabulates a different interaction space (\(N=8\) oscillator quanta) at spacings 5, 10, 22 and 40 MeV. It does not identify the 7 MeV rank-one coefficient as one of those fits. That distinction matters precisely because `score.py:54–62` turns `target-adjusted` into `fitted`. Keep this cheap baseline: record *published interaction, exposed classical evaluation, binding-fit ancestry inferred from cited procedure; coefficient-specific provenance unverified; no target-exclusion credit*. A source tying **this** \(V_0\) to the binding fit would resolve it. Neither agreement nor failure in a future solve can establish ancestry.

2. **BLOCKING — the remote invocation does not preserve receipts and is not a pinned environment on tosh.** `tools/ilk-remote:75–79` syncs with `rsync --delete` **before** running the command; lines 122–133 retrieve the ILK ledger and only explicitly requested extra paths. `nuclear/upstream/replay/` is empty in this checkout. That does not establish whether remote output is absent, incomplete or awaiting fetch. Reusing an author-run lane risks deleting remote-only files, including partial stdout. Moreover, lines 101–109 reuse a shared Linux venv or install unversioned packages; `ilk-python` names a launcher, not a dependency lock. Preserve any old remote receipts read-only before sync; use a **new lane** and a unique `host/attempt` result directory with `--no-merge --fetch <result-dir>`. Verify the fetched files and hashes locally even after a timeout. Freeze or check a per-host Python/NumPy/SciPy/backend manifest, and enforce the 120 s timeout around the declared workload, separate from provisioning and transfer. The small CPU workloads are plausible on both hosts; I did not measure either. A contract freeze can proceed before execution: `.tasks/task-nuclear-pilot-nucleus.md:3–5` still lists the pending atomic pilot as a blocker.

3. **BLOCKING for a verified numerical label — specify what happens when the checks disagree.** A small \(\|Hv-Ev\|_2/\|v\|_2\) proves proximity to *an* eigenvalue of the matrix actually checked. Two hosts can reproduce the same band-packing error. M03:297–304 specifies alternating S/D indices, lower storage, a tensor coupling on the first subdiagonal and radial hoppings on the second. Check its eigenvector against that stencil **without reusing the packed array**. For C, give the already-proposed Sturm check a stopping width, pivot-failure branch and allowed disagreement (e.g. isolate the lowest eigenvalue within \(10^{-8}\) MeV and require the LAPACK result within that bracket up to a stated rounding bound). Freeze the margin recipe or leave the numerical bound unknown; a cross-host difference is not itself an absolute error bound. Also distinguish a faithfully computed nonnegative lowest level (`no-bound-state`, no scalar \(B\)) from a broken replay; and a failed 64/128 sensitivity diagnostic from corruption of the fixed \(N=128\) calculation. Do not switch ranks, fit again, or promote the mass closure to a replacement theory because a result is unfavorable.

**MINOR — tighten the A=2 evidence boundary.** M03:280 computes `V0_pn_ev`, unused by the bound-state matrix. Omit it in the hashed slice or disclose its cost as dead work, not needed triplet setup. M00:506–512 explicitly locks the calibrated triplet combinations into the bank; this is stronger fit evidence than the rounded summary. M03:1263 prints `E_d` to four decimals in MeV: even identifiable computed stdout cannot certify the \(10^{-8}\) MeV numerical gate. `nuclear/upstream/replay.sh:28–40` writes the per-script receipt only **after** the child returns. If interrupted, archive what exists and leave unknown exit, energy or timing fields null. The trust risk is turning a coarse printed value into a precision receipt by attaching a later run’s digits to it.

**What survives.** `refs.toml:828–842` confirms **2224.56640(38) keV**, CODATA 2022, for total bare binding. `nuclear/data/README.md:309–330` establishes why the mass closure is not a second measurement. M00:396–417 directly establishes U’s fit on the discrete operator to the negative literal, not to the full-precision scorer value. The positive-binding sign convention, separate exposure field, prohibition on grid refits, one observation group, and refusal to rank opaque LAPACK gas are all sound. No new residual or host outcome is needed to settle these objections.

VERDICT: BLOCKING