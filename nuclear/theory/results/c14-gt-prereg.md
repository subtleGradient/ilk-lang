# ¹⁴C(0⁺) → ¹⁴N(1⁺): frozen binding and GT tests

This is a forecast of the output of M04 at `03af72a`, not a blind lifetime
measurement. The half-life, conventional calculations and existence of a
previous full M04 run are public. No A=14 transition has been evaluated here.

**Binding first.** Use model energies on both sides. Read the archived
[full cake run](m05-final-audit-work/m04/m04-full-cake.txt) before spending
compute on any transition. Require positive separation at the precision
of that printout: for ¹⁴C test ¹²C+2n and ¹³C+n; for ¹⁴N test ¹²C+d,
¹³C+p and ¹⁰B+α. Free nucleons have zero internal energy. Also require
M04's two explicitly tested A=14 separations (¹²C+2n and ¹²C+d) to be
within a factor of two of their positive comparison values printed by M04.
This last broad tolerance is our operational definition of sensible binding;
it is not a precision mass test. If either nucleus fails, report the channels
and stop without computing GT or scoring a lifetime. This checks available
thresholds, not every possible partition.

**States.** No basis growth. Use the [M04 source](../../../repos/asymmetric-tensor/Nuclear%20Geometry/trefoil_04_part2_quantum_gcm_z3_to_z7.py)
L2250–2339 exactly: five `raw_14c` configurations (three opposite-side
and two cis neutron pairs), five `raw_14n_c3` configurations, in order.
Use `m14c` and `m14_c3`, state 0 in each, never `raw_14n_orth`. Keep the
source Hamiltonians and source grids: C first 3×3 block `wv12` (three
azimuths, `bq5`, γ=0, both parities), remaining pairs `w_0p` (6×6
azimuths, `bq4`, both parities); N `w_1p` (two azimuths, `bq5`, γ=0,
both parities, K=1). Capture actual `solve_hw_spectrum` coefficients:
hermitization, diagonal norm cut at 0.005×max (source floor), scaled
natural norm eigenvalues >0.002 with the source fallback; verify c†Nc=1
to 10⁻⁷. No refit at a finer grid. Keep canonical orbital maps, complex
packet centers and localized CM overlap with no post hoc CM correction.

**Operator and numerical decision.** Use the [one-body GT convention](gt-matrix.md):
sum of Pauli spherical spin components times unit neutron→proton flip,
no axial coupling in the strength, no two-body current. Use exact Slater
cofactors, 6p8n→7p7n; check the sign against explicit row/column deletion
on a nonsingular minor and against an independently evaluated determinant
with one charge-changing orbital replacement. Project C onto J=K=0,
N onto J=K=1, positive parity; keep the frozen mixing coefficients and
normalize the two projected states independently on the integration grid.
For Ji=0 the reduced strength B = |M_GT|² = 3|⟨1,q|O_q|0,0⟩|²;
require |q=0| and |q=+1| to agree. Use full-period uniform azimuths
and Gauss–Legendre in cos β: (azimuth order, polar order) = (12,6),
(24,12), then (48,24) only if needed. Analytically eliminate redundant
rotations by tensor covariance. Require changes in |M_GT| between successive
orders and between the two component evaluations <10⁻⁴ absolute. Stop as
numerically inconclusive if this fails or a projected norm is nonpositive.

**Score, after the raw result is committed.**

- Qualitative hindrance: B ≤ 0.01 relative to unit unhindered strength.
  Quantitative pass: B within a factor of three of
  6144.5 s / (1.2723² × 10^logft) (allowed one-body effective extraction).
  Report both flags. Use the 100% ground-state branch, log ft = 9.040(3),
  and endpoint 156.475(4) keV from [ENSDF ¹⁴C β⁻ decay, 1991AJ01, July
  2000 update](https://www.nndc.bnl.gov/nudat3/getdecaydataset.jsp?nucleus=14N&dsid=14c%20bM%20decay&unc=y).
- Compare the inferred half-life with 5.70(3) ky ([NUBASE2020](https://doi.org/10.1088/1674-1137/abddae)),
  using [Stage 4B](../machines/m05final_checks.py) unchanged: β⁻, Zdaughter=7,
  measured endpoint, Fermi strength zero. Report Σ=0. **No typed ¹⁴C Σ
  exists** in M05 L1721–1728: mark its cell unavailable. For sensitivity
  also transfer the explicitly labelled nearest-A typed value (¹⁵O, Σ=0.30);
  it is our control, not M05's ¹⁴C prediction. No Σ inferred from a lifetime.
- Compare magnitudes in the same reduced convention with [Maris et al.,
  PRL 106, 202502 (2011), Table I, preprint v1](https://arxiv.org/html/1101.5124v1):
  total amplitudes +0.275 (NN only), −0.063 and −0.013 (NN+3N at
  c_D=−0.2 and −2.0), Nmax=8, ℏΩ=14 MeV. No statistical uncertainties
  supplied. The last coupling is preferred by this decay. Do not use the
  p-shell subtotals, choose a coupling, or adjust our basis to these values.
