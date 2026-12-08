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