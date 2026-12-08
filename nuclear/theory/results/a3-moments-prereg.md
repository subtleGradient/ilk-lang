# Preregistration: ³H and ³He magnetic dipole moments

This is a second observable on the [M03](trinucleon-ff.md) and [M04 LOCV](trinucleon-ff-locv.md)
states, previously used for charge form factors and [GT](gt-matrix.md). The moments are publicly
known. This is a fixed-state, fixed-operator test with no magnetic fit. In M04, “LOCV state”
means the exported GCM packets and coefficients obtained with the LOCV Hamiltonian; no explicit
pair correlator is inserted into the observable.

## State and operator

- M03 at `d2bda8d`: import the pinned capture in [`trinucleon_ff.py`](../machines/trinucleon_ff.py)
  and the two-sided like-particle antisymmetrizer in [`gt_matrix.py`](../machines/gt_matrix.py).
- M04 at `03af72a`: import the pin and module identity from
  [`trinucleon_ff_locv.py`](../machines/trinucleon_ff_locv.py), take the committed
  [state export](trinucleon-ff-locv-model.json) with the hash pinned by
  [`gt_matrix_locv.py`](../machines/gt_matrix_locv.py), and reuse its rotation, normalization
  convention and two-sided angular/parity quadrature. Keep the original coefficients.
- Use the leading nonrelativistic impulse approximation (IA), in nuclear magnetons, at
  \(J_z=J=+1/2\):
  \(\mu_z/\mu_N=\sum_i [g_{\ell,i}\{(\mathbf r_i-\mathbf R_{\rm cm})\times
  (\mathbf p_i-m_i\mathbf P_{\rm cm}/M)\}_z/\hbar + g_{s,i}\sigma_{iz}/2]\).
  \(M=\sum_i m_i\), \(\mathbf R_{\rm cm}=\sum_i m_i\mathbf r_i/M\), and
  \(\mathbf P_{\rm cm}=\sum_i\mathbf p_i\). Use \(g_\ell=(1,0)\) and
  \(g_s=(5.5856946893,-3.82608552)\) for (p,n), from the conventional unit-charge orbital
  operator and [2022 CODATA](https://physics.nist.gov/cuu/Constants/) free spin factors (proton
  uncertainty \(1.6\times10^{-9}\), neutron \(9.0\times10^{-7}\); negligible for this gate).
  No two-body currents, effective g-factors, or relativistic corrections.
- M03: use correlated-Gaussian overlaps with Wick contractions for spin and for the orbital
  generator acting on both the ket D polynomial and its Gaussian. Rank-one orbital selection
  excludes S–D and S–S terms; the spin operator is a spatial scalar. M04: expand the two
  like-species determinant assignments at each two-sided quadrature point, and integrate the
  spin overlaps and intrinsic orbital operator with the product-Gaussian means. Do not
  approximate the orbital term by the total \(L_z\) times a species fraction.

## Diagnostics and numerical gates

- Record \(\langle S_{p,z}\rangle,\langle S_{n,z}\rangle,\langle L_{p,z}\rangle,
  \langle L_{n,z}\rangle\) as well as their moment contributions. Check the summed \(J_z\) against
  \(1/2\) to \(10^{-7}\); for M04, this check uses *lab* orbital angular momentum because that is
  the angular momentum projected by the export. Verify the intrinsic orbital expectation is
  invariant to a common 3D shift of both sets of already rotated packet centers to \(10^{-10}\).
- For M03 verify the assembled state norm against the export to \(10^{-7}\). Verify the pure
  spherical like-pair singlet fixture gives the odd free-nucleon moment to \(10^{-8}\) for both
  state paths. For M04 record the overlap mismatch versus twice the export's unnormalized
  matrix; require at most \(10^{-6}\) per element. Use beta orders 6 and 12 with twice as many
  relative azimuths; moments and probability diagnostics must agree to \(10^{-5}\). Require
  Hermiticity/real expectations to \(10^{-8}\) on angular kernels and nonnegative sector
  probabilities up to \(10^{-8}\).
- Report \(P_D=P(L=2,S_{\rm spin}=3/2)\) and
  \(P_{S'}=P(L=0,S_{\rm spin}=1/2,\text{mixed spatial symmetry }[21])\).
  For M03 take the D norm of the captured D block and resolve the S block with ordinary
  spatial-only \(S_3\) permutation projectors at fixed spin/charge labels
  (\(P_{[3]}=\sum_\pi P_\pi/6,\ P_{[111]}=\sum_\pi \mathrm{sgn}(\pi)P_\pi/6\),
  \(P_{[21]}=1-P_{[3]}-P_{[111]}\)). Check spin content against the spin-3/2 projector,
  given by the mean of the three spin transpositions. For M04 the two like-particle packets
  have opposite spins, identical widths and opposite axial centers, and the odd particle is
  centered at the origin. Parity plus projects the like pair onto its spin singlet.
  The remaining orbital factor is axial and even under axis reversal, so total \(J=1/2\)
  with \(S_{\rm spin}=1/2\) gives only *lab* \(L=0\). Verify the singlet/odd-spin pattern with
  the fully projected spin expectations and a separate scalar-orbital norm; evaluate the
  spatial symmetry projectors on the latter. \(P_D=0\) by spin for this construction;
  label the \(S'\) probability *lab-orbital* in M04, since its CM does not generally factor.
  These basis and symmetry probabilities are diagnostics, with no gate on their size.

## Frozen comparison

The primary benchmark is the **IA** column of Pastore, Pieper, Schiavilla & Wiringa,
[Phys. Rev. C 87, 035503 (2013)](https://doi.org/10.1103/PhysRevC.87.035503),
[arXiv:1212.3375v2](https://arxiv.org/abs/1212.3375v2), Table III, χEFT† (HH) rows with
AV18+UIX hyperspherical-harmonics states: **+2.569 (³H), −1.749 (³He) \(\mu_N\)**.
Table III reports no IA uncertainty for these deterministic HH rows; its precision is 0.001
\(\mu_N\). The fitted full-current column is excluded. The independently tabulated AV18+IL7
GFMC IA rows (+2.556(1), −1.743(1)) are a cross-check, not a replacement for the primary.
HH solves the relevant A=3 bound states with a realistic two- and three-nucleon Hamiltonian and
its IA operator matches the order and contents above. Unlike a single-particle estimate, it
includes wavefunction correlations; unlike the full-current calculation, it excludes exchange
currents and higher-order relativistic terms.

Experimental context: [IAEA LiveChart card snapshot](../../cards/data/ensdf/README.md), ground
rows `nuc-1-2` and `nuc-2-1` of [`moments.csv`](../../cards/data/ensdf/moments.csv), fetched
2026-12-07, per-nuclide ENSDF cutoff 30-Jun-2015, LiveChart μ sources Stone INDC(NDS)-0794/-0816
(the API supplies no per-value reference): **+2.978962460(14)** and **−2.12762531(3) \(\mu_N\)**,
respectively, with ³H uncertainty explicitly \(1.4\times10^{-8}\ \mu_N\).
The IA-to-experiment gaps are substantial (about 14% and 18% of the measured magnitudes);
the measured comparison is context, without a pass rule.

**Pass per state source:** numerical checks pass and **both** isotopes have
\(\lvert\mu_{\rm model}-\mu_{\rm HH,IA}\rvert\le 0.050\ \mu_N\), inclusive. This absolute
band exceeds the tabulation precision and the HH–GFMC IA spread (~0.013 \(\mu_N\)) while
remaining well below the size of the omitted-current discrepancy. Also report signed residuals
to IA and experiment, \(\mu_S=(\mu_{\rm H}+\mu_{\rm He})/2\), and
\(\mu_V=(\mu_{\rm H}-\mu_{\rm He})/2\) (positive-triton half-difference, unlike Table III's
full, opposite-sign difference); these are diagnostics. No combined pass can compensate for
one isotope failing.

## Execution order

Commit this preregistration before running any moment (including fixtures). Write and commit
the raw model output and numerical checks without comparison inputs. Then score the committed
raw output in a separate commit. Run on `tosh`, lane `a3-mom`, with one BLAS thread; record host,
wall time and peak RSS, fetch the raw output before syncing again, and clean that lane.
