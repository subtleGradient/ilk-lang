<!-- openai/gpt-6.2-astra#high · revise · ses_db2c129a4ffeDyiA4Rd32lfDxH · 80 s -->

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
