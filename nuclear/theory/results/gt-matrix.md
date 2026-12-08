# Tritium β decay: replacing M05's typed Gamow–Teller strength

**Both wavefunctions miss both preregistered comparisons.** M03 gives
\(B_{\rm GT}=2.89437\); M04 LOCV gives 2.99526, nearly the typed value of 3.
M03 moves toward the experimental strength, but still gives a corrected
comparative half-life 5.15% short. The M03 substitution happens to give
12.30 years in M05 with Σ set to zero. That agreement does not carry over
to the independent comparative half-life or the one-body benchmark.

## Scores

Here \(g=|\langle{+}|O_z|{+}\rangle|\), \(B_{\rm GT}=3g^2\), and the
squared reduced matrix element before initial-spin averaging is \(2B_{\rm GT}\).
There is no \(g_A\) in these three numbers.

| State | \(g\) | \(B_{\rm GT}\) | Reduced squared | Corrected ft (s) | ft error | \(g\) error vs AV18/UIX |
|---|---:|---:|---:|---:|---:|---:|
| M05 typed control | 1.00000 | 3 | 6 | 1044.71 | −7.92% | +8.41% |
| M03 correlated Gaussians | 0.98224 | 2.89437 | 5.78875 | 1076.16 | −5.15% | +6.49% |
| M04 LOCV packets | 0.99921 | 2.99526 | 5.99053 | 1046.08 | −7.80% | +8.33% |

The [preregistration](gt-matrix-prereg.md) set limits of 3% on corrected ft
and 2% on the one-body \(g\). The experimental comparison is **1134.6(3.1) s**
in the outer-radiative-correction convention of [Baroni et al., Sec. IV,
Eq. (33)](https://arxiv.org/abs/1605.01620v3), using
[Simpson (1987)](https://doi.org/10.1103/PhysRevC.35.752). Baroni's
extracted \(g=0.9511(13)\) includes physics beyond impulse approximation.
The model amplitudes are 3.27% and 5.06% above it, respectively.
Their separate **AV18/UIX one-body** result is 0.9224 (Table I, LO,
no quoted uncertainty). Even against this like-operator comparison the
two model amplitudes are high. All of this is on an exposed transition.

## M05 Stage 4B substitution

The [scorer](../machines/gt_matrix_score.py) uses the
[verified Stage 4B function](../machines/m05final_checks.py), including
M05's measured Q input (18.59 keV), \(B_F=1\), its phase-space integral
\(2.8834148\times10^{-6}\), and its weak constants. Ratio is to Stage 4B's
typed 12.32 Julian years. Only \(B_{\rm GT}\) and Σ change across cells.

| Strength | Σ | T½ (s) | T½ (y) | Ratio |
|---|---:|---:|---:|---:|
| M05 typed | 0.18 | 4.31829×10⁸ | 13.684 | 1.111 |
| M03 | 0.18 | 4.44589×10⁸ | 14.088 | 1.144 |
| M04 LOCV | 0.18 | 4.32386×10⁸ | 13.701 | 1.112 |
| M05 typed | 0 | 3.76574×10⁸ | 11.933 | 0.969 |
| M03 | 0 | 3.88034×10⁸ | 12.296 | 0.998 |
| M04 LOCV | 0 | 3.77074×10⁸ | 11.949 | 0.970 |

At the typed Σ the M03 substitution makes the half-life **longer**, worsening
the discrepancy. Removing Σ has a larger effect than changing either state.
The table is conditional on Q and the remaining typed inputs; it does not
establish a rule for choosing Σ.

## Which states and which numerical checks?

- [M03 contraction](../machines/gt_matrix.py), [raw receipt](gt-matrix-m03.json):
  [`capture_m03_trinucleons`](../machines/trinucleon_ff.py) supplies both
  normalized eigenvectors and their original basis at `d2bda8d`. A neutron
  flip changes the species ordering. Both possible flips, both like-pair
  antisymmetrizers, and the corresponding spatial and spin exchanges enter
  the matrix element. In a phase with F positive, S and D give
  −0.98222942 and −0.00000865 to GT_z. Computed F = 0.999724.
  Norm errors are below \(2\times10^{-14}\); reversing bra and ket changes
  the blocks by at most \(1.0\times10^{-13}\).
- [M04 contraction](../machines/gt_matrix_locv.py), [raw receipt](gt-matrix-locv.json):
  uses the [committed packet/coefficients export](trinucleon-ff-locv-model.json)
  (`0156457`, energies −8.28683/−7.41854 MeV), including its canonical-orbital
  transforms. We project both sides onto \(J=M=K=1/2\), positive parity,
  before contracting charge-changing Slater cofactors. Doubling each polar
  quadrature 6→12 and relative azimuth 12→24 changes \(g\) by less than
  \(4\times10^{-16}\). The refined overlap matrices reproduce the exported
  ones within \(6.1\times10^{-7}\) after allowing for M04's half-normalized
  projector; each refined state is normalized separately. Computed
  F = 0.999210, equal in magnitude to GT_z at the reported precision.
  These are localized packets; we retain their CM overlap as frozen.
- The symmetric S-wave singlet-pair check gives \(|F|=g=1\) within
  \(2\times10^{-15}\) in both implementations. The computed F values above
  are checks only; the ft and Stage 4B tables retain their frozen F values.
  [Machine-readable scores](gt-matrix-score.json).

## ¹⁴C → ¹⁴N feasibility (no transition evaluated)

**Yes, the pinned [M04 source](../../../repos/asymmetric-tensor/Nuclear%20Geometry/trefoil_04_part2_quantum_gcm_z3_to_z7.py)
specifies both ground-state configuration spaces.** The ¹⁴C `raw_14c` block
has five 0⁺ configurations and its own projected matrices. The printed ¹⁴N
ground state is `e14n_gs` from the **five** `raw_14n_c3` configurations
(`m14_c3`, K=1), not the separately constructed six-configuration
`raw_14n_orth` Full-K space for the M1 excitation. `solve_hw_spectrum`
forms `c_st` internally (L603–633); capture the ground eigenvectors rather
than reconstructing them from the printed energies. None of this requires
us to choose a mixing angle or add configurations.

Before attempting the [hindered decay of Maris et al. (2011)](https://doi.org/10.1103/PhysRevLett.106.202502),
freeze those exact blocks and state indices, the two different source
projection grids, CM convention, natural-basis cutoffs and coefficient
normalization. A new rectangular transition kernel must convert a neutron
to a proton between (6p,8n) and (7p,7n); a diagonal density or M1 matrix
cannot supply it. Freeze the one-body/current convention, angular reduction
for **0→1**, independent checks of the minor signs and rotational components,
and a quadrature/convergence or inconclusive rule tight enough to resolve
cancellation in the *amplitude*. Fix the data source, uncertainty, benchmark
and score before opening any comparison. No ¹⁴C transition strength, half-life
or comparison was calculated here.

## For Binyamin

Direct evaluation reduces M03's tritium strength by 3.52% relative to the
typed 3; LOCV reduces it by only 0.16%. Both exceed the conventional impulse
benchmark. Is there a continuum-derived axial-current correction or
transition-independent rule for Σ that can be specified before another
transition is tested?
