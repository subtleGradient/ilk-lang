<!-- openai/gpt-6.2-astra#high · revise · ses_db2c4ce5bffeJJpjpB0Fd9kX2Q · 87 s -->

**Objection ledger**

- **Conventional fit ancestry — conceded.** The published interaction is identifiable; the calibration record for its particular coefficient is not. Record dependency `unknown`, not `target-adjusted` or `target-free`.
- **Remote evidence — conceded on the risk; corrected on the inventory.** `ilk-remote` syncs with `--delete`, and `ilk-python` is not a dependency lock. The current checkout at `9d6c1dc` does contain a cake M00 bank-builder receipt: exit 0, 19 s, 61 stdout lines. It is not an M03 ground-state receipt. Preserve old lanes; use fresh lanes and verify fetches.
- **Numerical verification — fixed.** Check U against the channel equations, not its packed matrix alone; independently bracket the lowest eigenvalue. Separate wrong answers, inconclusive checks, basis sensitivity and absence of binding.
- **A=2 boundary — conceded.** Omit the unused singlet evaluation. Cite the bank lock, keep original stdout at its printed precision, and never complete an older receipt with digits from a newer attempt.

### `D-Bd-cal-v1` — frozen comparison

**Claim.** Compare two exposed, fixed-input calculations of the **total bare deuteron binding energy**. The isolated \(J^\pi=1^+\) ground state has signed energy \(E_0\) relative to a separated bare proton and neutron at rest in their centre-of-mass frame. That threshold is zero; report \(B=-E_0>0\) only for a bound state. Neither a photon energy nor binding per nucleon is the observable.

**Scoring reference.** Use `nuclear/data/refs.toml:ref.codata22.EBd`: **2224.56640 keV, standard uncertainty 0.00038 keV**, [Mohr et al., CODATA 2022, §II.B, RMP 97, 025002 (2025)](https://doi.org/10.1103/RevModPhys.97.025002). It evaluates the Kessler et al. (1999) wavelength measurement with lattice calibration and recoil accounted for. Assign one observation group. Dewey’s recalibration, AME2020’s adjusted `2224.5662(4) keV`, and evaluated neutron-mass closures reuse that observation (`nuclear/data/README.md:309–330`). Preserve edition, quote, units and adjustment history side by side; use AME Table I rather than its conflicting prose when documenting AME. Do not average editions, select by agreement, or identify a rounded fit literal with a measured value.

**U — asymmetric-tensor calibration replay.** Pin `cb149d3`, `Nuclear Geometry/trefoil_03_part2_fewbody_quantum_a1_to_a5.py`, blob `8b1e2447`; `d2bda8d` changed text, not scripts. Hash the 385 little-endian binary64 bank entries and extraction diff. Use its unpacker, needed radial evaluations and lines 274–305 minus dead line 280. Keep the 960-point 0.02–24 fm grid, reduced-mass pocket kinetic stencil, endpoints and \(V_T[0]=0\). In alternating S,D order use diagonals \(T_S+V_C,T_D+V_C-2V_T\), on-site mixing \(\sqrt8V_T\), and like-channel radial hopping on the second subdiagonal. Use the source’s lower `eig_banded`, index `(0,0)`. Preserve source constants: \(\hbar c=197.3269804\) MeV fm, \(m_{p,n,e}c^2=(938.272088,939.565420,0.51099895)\) MeV, \(\alpha^{-1}=137.035999084\); the forward kinetic factor needs only the nucleon masses and \(\hbar c\).

M00 uses empirical moments, sets \(G_M=0.9\sqrt\alpha\,\hbar c\), solves for \(G_S\) against **−2.22457 MeV** on the discrete operator (396–417), then locks the calibrated triplet combinations into the bank (506–512). The separately fitted singlet coefficient is not needed here. M01’s older fit to \(E_d,Q_d,r_d,a_{np}\) is not this method. U is `target-adjusted`, public replay. **Pitfall beyond the H-line check:** refitting the coupling on every refined mesh could hide discretization error. Neither rebuild the bank nor refit it; claim only the specified mesh.

**C — conventional classical baseline.** Use [Dumitrescu et al., arXiv:1801.03897v1 (2018), Eq. 2](https://arxiv.org/html/1801.03897v1), leading-order pionless triplet S-wave oscillator interaction. The full forward kernel is:

```python
n = np.arange(N, dtype=np.float64)
a = 3.5*(2*n+1.5); a[0] -= 5.68658111
b = -3.5*np.sqrt((n[:-1]+1)*(n[:-1]+1.5))
E, v = scipy.linalg.eigh_tridiagonal(a, b, select="i", select_range=(0,0))
```

Energy in MeV; score only `N=128`. Run `N=64` as a sensitivity diagnostic: change exceeding 0.1 keV flags basis dependence, not corruption of the 128-state result. No extrapolation. [Bansal et al., arXiv:1712.10246v1 (2017), §III.1](https://arxiv.org/html/1712.10246v1) fit the triplet coupling to deuteron binding in their spaces; that is evidence for the procedure, not a calibration record for this 7 MeV oscillator coefficient. C is known-data evaluation, without target-exclusion credit.

**Verification and decision.** Freeze binary64 round-to-nearest, no fast math; save matrix hashes, hex energies and round-trip decimals. Require \(\|Hv-Ev\|_2/\|v\|_2\le10^{-8}\) MeV and cross-host difference ≤\(10^{-8}\) MeV. Apply U’s stencil directly to split S,D vectors, independently of band packing. For each frozen binary64 matrix certify the interval \(E\pm5\times10^{-9}\) MeV by inertia counts 0 and 1 at its endpoints: scalar Sturm pivots for C, bandwidth-two symmetric \(LDL^\top\) for U assembled from the channel stencil. Use outward-rounded interval arithmetic for pivot signs; a pivot containing zero yields **uncertified**, never a guessed sign. Wrong certified counts contradict the solve; missing certification or host parity leaves verification unresolved. A certified nonnegative minimum means `no-bound-state`, no scalar accuracy score.

Freeze **1 keV** use tolerance for coarse binding replay, not experimental-resolution accuracy. For fixed assembled matrices use \(d=B-B_{\rm ref}\) in keV and margin \(M=2u(d)+\) certified absolute numerical bounds, converting the enclosure to keV once. Here the matrices are deterministic inputs; the stochastic term is the reference uncertainty alone. Do not treat host agreement as an error bound. Under `nuclear/policy/score.py`, intact verified results use \(|d|+M\le1\) / \(|d|-M>1\) / overlap for pass / miss / unresolved; unknown margin is unresolved, broken replay or violated freeze invalid. Keep provenance, derivation, numerical checks and delivery separate.

If U cannot be reproduced, retain the gap and compare C with \((A_r(p)+A_r(n)-A_r(d))m_uc^2\) using only `codata22.{mp_u,mn_u,md_u,u_MeV}`. This is evaluated closure, not replacement theory. Use covariance or a conservative joint bound for the difference. Neutral H,D masses would require the additional \(+I_H-I_D\); do not mix conventions.

**Execution after freeze and task blockers.** Archive any old remote evidence read-only first. Register code, scorer, hashes and per-host Python/NumPy/SciPy/BLAS manifests before solving. For each host (`cake`, `tosh`) and method use a unique unused lane and result path, existing local fetch parent, and the proposed command:

`tools/ilk-remote --lane "$lane" --no-merge --fetch "$out" "$host" -- nuclear/cases/D-Bd-cal-v1/replay.sh "$method" "$out"`

Require manifest match, one CPU math thread, empty scratch, one cold process and three warm unmetered evaluations. Supervisor deadline **120 s per host/method including checks**, excluding provisioning/transfer. Cap **\(10^7\) source gas per forward evaluation** including local setup, itemized under `nuclear/working-decisions.md`; separate historical fitting and verification. Opaque BLAS/LAPACK work means unknown exact gas, no cap certification or gas ranking.

Verify fetched hashes even on timeout. Preserve stdout/stderr, last evidenced block, source hash, exit and timing where known; otherwise use null. The old wrapper writes its receipt only after child return. Neither four-decimal M03 output, a stage marker, nor whole-builder time certifies the isolated solve. No residual, tuning or accuracy label now.

VERDICT: REVISED
