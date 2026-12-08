You are side A (astra-A); the other side is astra-B.

ROLE: synthesizer. Below is the QUESTION and both sides' final plans plus the last attacks. Write the
single plan both sides could act on: keep what survived attack, drop what did not, and where they still disagree,
choose with a reason and list the disagreement under a final heading "Open disagreements". The result must stand
alone as the deliverable. End with the line: VERDICT: SYNTHESIS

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



===== PLAN A (astra-A) =====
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


===== PLAN B (astra-B) =====
**Objection ledger**

1. **Fallback — conceded and fixed.** Trigger on the absence of a usable U calculation across the scheduled attempts, not on disagreement with the reference. Keep every U row. Use one conservative uncertainty rule for mass closure, fixed below.
2. **Threshold and isolation — conceded and fixed.** Certify the sign separately from the eigenvalue enclosure. Multiple levels in the enclosure defeat isolation but need not contradict the reported energy.
3. **Cake evidence — conceded and checked.** The archived M00 stdout, line 5, prints `E_d = -2.2246 MeV`; the receipt records exit 0 and 19 s for the **whole builder**. Neither is an isolated M03 receipt. I did not independently verify the reported mismatch between exported and embedded bank hashes.

### `D-Bd-cal-v1` — exposed calibration comparison

**Observable and reference.** Set zero at a separated bare proton and neutron at rest in their centre-of-mass frame. For the deuteron \(J^\pi=1^+\) ground state, \(E_0<0\) and the total binding energy is \(B_d=-E_0=(m_p+m_n-m_d)c^2>0\). Score neither photon energy nor binding per nucleon.

Both methods face **2224.56640 keV, standard uncertainty 0.00038 keV**, `nuclear/data/refs.toml:ref.codata22.EBd`; [Mohr et al., CODATA 2022, §II.B, Eqs. 6–7, RMP 97, 025002 (2025)](https://arxiv.org/html/2409.03787v1). This evaluation uses the Kessler et al. (1999) Bragg measurement, silicon lattice calibration and recoil correction. Dewey’s recalibration, the AME2020 adjusted `2224.5662(4) keV`, and evaluated neutron-mass closure share the observation: **one measurement group** (`nuclear/data/README.md:309–330`). Log conflicting editions with their quotation, table, units, uncertainty and dependencies; use Table I for AME’s tabulated value. Neither average editions nor select by agreement. Keep the scoring reference outside the forward kernels.

**U — asymmetric-tensor, target-adjusted.** Pin `cb149d3:Nuclear Geometry/trefoil_03_part2_fewbody_quantum_a1_to_a5.py`, blob `8b1e2447`; `d2bda8d` changed the manuscript, not the scripts. Use M03’s **own embedded bank**; SHA-256 the 385 decoded little-endian doubles, script and extraction diff before solving. Extract its unpacker, required radial functions and lines 274–305 excluding unused singlet line 280. Preserve the 960-point 0.02–24 fm grid, pocket kinetic stencil and endpoint rules, \(V_T[0]=0\), and alternating S,D order. The diagonals are \(T_S+V_C,T_D+V_C-2V_T\); the on-site coupling is \(\sqrt8 V_T\); like-channel hopping occupies the second subdiagonal. Keep the lower-band `eig_banded` call selecting index `(0,0)`. Use source literals, not updated constants: \(\hbar c=197.3269804\) MeV fm and nucleon rest energies 938.272088 and 939.565420 MeV for the reduced mass; the source also fixes \(m_ec^2=0.51099895\) MeV and \(\alpha^{-1}=137.035999084\).

M00 uses empirical nucleon moments, \(G_B=0\), \(G_M=0.9\sqrt{\alpha}\hbar c\), fits \(G_S\) to **−2.22457 MeV** on the discrete operator (396–417), and locks the calibrated triplet combinations (506–508). This literal is not the evaluated measurement. The singlet fit is unnecessary here; M01’s four-constraint calibration is a different model. Fit ancestry does not establish byte-identical bank regeneration. **Unlike the H-line replay, refining this mesh and refitting the coupling could conceal discretization error.** Freeze both bank and mesh; claim no continuum result.

**C — conventional, exposed classical calculation.** Use the leading-order pionless triplet S-wave oscillator Hamiltonian of [Dumitrescu et al., arXiv:1801.03897v1, Eq. 2 (11 Jan 2018)](https://arxiv.org/html/1801.03897v1), in MeV:

```python
n = np.arange(N, dtype=np.float64)
a = 3.5*(2*n + 1.5); a[0] -= 5.68658111
b = -3.5*np.sqrt((n[:-1]+1)*(n[:-1]+1.5))
E, v = scipy.linalg.eigh_tridiagonal(a, b, select="i", select_range=(0,0))
```

Score only `N=128`; `N=64` is a sensitivity check. A change exceeding 0.1 keV flags basis dependence, not corruption. No extrapolation. Bansal et al., arXiv:1712.10246v1 (2017), §III.1, fit a triplet interaction to binding, but do not establish the calibration history of this particular 7 MeV oscillator coefficient. Record dependency `unknown`, not target-free. Both methods and the upstream stdout are public; neither result earns blind credit.

**Numerical gates.** Use binary64 round-to-nearest without fast math. Archive matrix hashes, hex energies and round-trip decimals. Require \(\|Hv-Ev\|_2/\|v\|_2\le10^{-8}\) MeV, checking U directly on split S,D vectors without using its band packing. For the fixed binary64 operator, independently count eigenvalues below \(L=E-5\times10^{-9}\) and \(H=E+5\times10^{-9}\) MeV by scalar Sturm pivots (C) or bandwidth-two \(LDL^\top\) from the channel stencil (U), with outward-rounded pivot arithmetic. Require counts `(0,1)`: uncertain pivot or non-isolation is uncertified; counts excluding the lowest level from the bracket contradict the solve. Require cross-host agreement within \(10^{-8}\) MeV for portable verification; absent parity evidence stays unresolved.

For a certified bracket, \(H<0\) permits reporting \(B=-E\); \(L\ge0\) means `no-bound-state` for this operator, no scalar score; otherwise `binding-sign-unresolved`. These gates separate solver error from the **1 keV use tolerance** for coarse binding replay, not metrological accuracy.

**Decision and fallback.** For verified deterministic U/C matrices use \(d=B-B_{\rm ref}\) in keV and \(M=2u_{\rm ref}\) plus the certified enclosure half-width converted to keV. Under `nuclear/policy/score.py`, an applicable verified result under an intact freeze has accuracy `pass` if \(|d|+M\le1\), `miss` if \(|d|-M>1\), else `unresolved`. Missing margin or verification is unresolved; broken replay or violated freeze is invalid. Record accuracy separately from fit ancestry, exposure, numerical checks and resources.

After both scheduled U attempts, add **C versus evaluated mass closure** as fallback only if neither host supplies a locally verified U ground-state enclosure. Retain all U evidence. A verified miss, certified nonbinding, or bracket straddling zero is a U result, not a substitution trigger; one missing host is a parity gap. For closure use only `codata22.{mp_u,mn_u,md_u,u_MeV}`: \(S=A_r(p)+A_r(n)-A_r(d)\), \(q=m_uc^2\) in keV, \(B=Sq\). Neutral H,D masses are not substitutes (they require \(+I_H-I_D\)). Score the binary64 closure against the same reference and tolerance with the fixed first-order margin
\[
M=2[u_{\rm ref}+|q|(u_p+u_n+u_d)+|S|u_q]+|B_{\rm binary64}-S_{\rm exact}q_{\rm exact}|.
\]
Use exact rational arithmetic on the published decimal strings for the arithmetic check. This bounds linearized uncertainty without assuming independence from the reference; missing inputs mean unresolved. Closure is a second calculation, not another theory or measurement.

**Execution and receipts.** After task blockers clear, register sources, verifier, scorer and per-host Python/NumPy/SciPy/BLAS manifests before comparison. Preserve old lanes read-only. On `cake` and `tosh`, use one math thread, fresh scratch, a unique unused lane and result path with existing local parent:

`tools/ilk-remote --lane "$lane" --no-merge --fetch "$out" "$host" -- nuclear/cases/D-Bd-cal-v1/replay.sh "$method" "$out"`

Proposed runner: one cold and three warm unmetered evaluations; 120 s supervisor deadline per host/method including checks, excluding provisioning and transfer. Cap each forward evaluation including setup at \(10^7\) source gas under `nuclear/working-decisions.md`; separate fitting and verification. Opaque LAPACK/BLAS work precludes exact total, cap certification or gas ranking. Neither host budget is yet demonstrated.

Check fetched hashes even after timeout; recover from retained lanes without resync. Preserve partial stdout/stderr, last evidenced block, exit and timing where known, otherwise null. The old wrapper writes receipts only after child return. Keep cake’s printed M00 energy at four decimals; leave its isolated M03 energy and time null. Never backfill an old attempt with later digits. No new solve, residual, tuning or accuracy label in this freeze.

VERDICT: REVISED


===== LAST ATTACK ON A =====
**No blocking objection to freezing the calibration contract.** It asks a question the evidence can answer: how closely two specified, target-adjusted calculations reproduce the same positive bare-deuteron binding energy. It does not ask which theory predicted it. Freezing the contract is not clearance to run it; `.tasks/task-nuclear-pilot-atom.md:1–5` still records a pending prerequisite.

**What survived falsification.** [CODATA 2022, §II.B, Eq. 7](https://arxiv.org/html/2409.03787v1) gives \(2224.56640(38)\) keV. `nuclear/data/refs.toml:380–394` traces the evaluated neutron mass back to the capture wavelength, so mass closure cannot cast a second vote. [Wiringa, Stoks & Schiavilla, 1994 v1, §V and Table X](https://arxiv.org/html/nucl-th/9408016v1) explicitly say their binding energy was “fit exactly by construction,” against the historical \(2.224575(9)\) MeV value. On the tensor side, M00:396–417 shows the root against `−2.22457` on the discretized operator; M03:274–305 solves with the packed coefficients. Freezing the mesh **and** coefficients is warranted.

I also checked the bank discrepancy without running either model. SHA-256 of the 385 decoded words starts `3badc1f24c8b44ee` for M03 blob `8b1e2447`, versus `5213b165a73bc66f` for the bank printed by the archived cake M00 run. That rules out byte-identical regeneration on that attempt; it establishes neither a material energy difference nor an M03 failure. The 19 seconds belong to the whole M00 builder.

**MINOR — Make the boundary of the wall cap explicit.** `tools/ilk-remote:75–115` syncs the worktree and can run Nix builds on cake or create a Python environment on tosh **before** starting the supervised worker; fetching follows its exit. Six 600-second workers therefore cap worker time at 60 minutes in aggregate, not the operator’s elapsed time. Log provisioning, transfer and worker times separately. If a hard end-to-end deadline is intended, put a deadline on the launcher as well and retain the remote worker watchdog. The fresh-lane reservation and read-only recovery fix the earlier evidence-loss objection.

**MINOR — Test the verifier’s resource assumptions without the deuteron datum.** The final C grid has 19,198 scalar unknowns: three binary64 band rows take 460,752 bytes, whereas one dense square array takes 2.75 GiB. Before the scored attempts, exercise the actual pinned driver and verifier on a synthetic band matrix of that order with a known lowest level; check peak memory, enclosure and timeout behavior on both hosts. A well-conditioned test cannot guarantee success on AV18. The [ANL source, correction vintage 4 April 2007](https://www.phy.anl.gov/theory/research/av18/av18pot.f) confirms the partial-wave interface and binary64-literal requirement. I could read the source text but could not verify its raw-byte digest independently (HTTP 403 on direct retrieval). Keep the digest gate; do not substitute a similar source if staging fails.

**MINOR — Preserve the distinction between missing evidence and an unwelcome result.** Define “T unavailable” as *no usable local T calculation from the scheduled attempts*, not a verified miss, certified nonbinding on the frozen grid, or lack of second-host parity alone. Keep a valid single-host enclosure even when portable verification is unresolved. Similarly, an AV18 mesh-change flag limits interpretation as a continuum result; it does not invalidate a correctly certified discrete eigenvalue. These distinctions matter more to trust than another decimal place: the reader should be able to tell exactly which calculation ran, whether it reproduced its fit, and what remains unknown.

No new energy, residual or accuracy label was computed.

VERDICT: NO-BLOCKING-OBJECTIONS


===== LAST ATTACK ON B =====
**No blocking objection to freezing this as an exposed calibration comparison.** The revised fallback resolves the main concern: a verified U result stays in the record even if it disagrees with CODATA or finds no bound state. Failure to verify U on either host can trigger the mass-closure calculation, but cannot turn that calculation into an independent measurement.

1. **MINOR — put the actual bank digest in the freeze.** I independently base85-decoded and zlib-decompressed the M03 literal and the export in `nuclear/upstream/replay/cb149d3/cake/trefoil_00_build_step12_bank.out:19–61`. Both are 3,080 bytes; their SHA-256 digests differ:
   
   | Decoded bank | SHA-256 |
   |---|---|
   | M03 embedded — use this | `3badc1f24c8b44eeef5b2770a6fdb28dffbc44be23ab2913b80d5f23531d6301` |
   | Cake M00 export — archival only | `5213b165a73bc66fc60d937786a6749dd08ea81ddc2a1709b4c9bf23d652cddd` |
   
   This is not just a difference in compression or unused metadata. Using the slices in M03:118–135, the bytes differ for all five `s_pn` words and 20 of 28 words in each of `VC_pn_ev` and `VT_pn_ev`. The energy effect is **unknown**; I did not solve either matrix. This qualifies the static inventory’s “byte-identical copy” wording (`inventory-cb149d3.md:215`) without undermining the proposed replay from M03. Cake’s four-decimal M00 print has a 50 eV rounding half-bin; its 19-second receipt covers the builder, not an isolated solve.

2. **MINOR — say exactly what the numerical certificate covers.** An inertia count certifies the lowest eigenvalue of the matrix supplied to the verifier. It does not certify that two hosts assembled identical matrices, or that the radius cutoff is physically converged. M03:277–302 uses Gaussian evaluations and matrix-vector products *before* band packing. Report parity as agreement of the **energy** to the frozen tolerance; retain both matrix hashes, even if they differ. For rounded bracket endpoints use `max(E-L, H-E)` as the numerical bound. An indeterminate pivot is missing certification, not evidence against binding. None of this requires a continuum calculation.

3. **MINOR — make timeout and partial-receipt handling executable.** Have the remote supervisor write the attempt ID and start record before launching `ilk-python`, enforce the deadline on the child process group, and flush stage records independently of the worker. `tools/ilk-remote:130–138` returns the remote command status even if a requested fetch fails. Verify the attempt ID and hashes locally before accepting a receipt; recover by pulling from the retained lane, not by resyncing it (`:75–79` uses `--delete`). I did not establish the 120-second budget on either host. That is an acceptable unknown because the plan neither guarantees delivery nor treats timeout as a physics miss.

**What survives the source check.** [CODATA 2022, §II.B, Eq. 7](https://arxiv.org/html/2409.03787v1) and `refs.toml:828–842` support **2224.56640(38) keV** for positive total binding, not the photon energy or the negative fit literal. M00:396–417 shows the target entering the root solve; M03:274–305 shows the forward eigenproblem. [Dumitrescu et al., v1, Eq. 2 (11 Jan 2018)](https://arxiv.org/html/1801.03897v1) supports C’s matrix and coefficient, but that equation does not document how this particular coefficient was selected. `dependency=unknown` is defensible; target-free credit is not. The 1 keV tolerance is a coarse replay requirement, not the measurement uncertainty. Neither that tolerance nor an opaque-library timing can support a claim that one theory predicts better or costs fewer source operations. No new residual or accuracy label was computed.

VERDICT: NO-BLOCKING-OBJECTIONS