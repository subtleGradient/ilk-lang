You are side A (astra-A); the other side is astra-B.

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