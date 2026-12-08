# Preregistration: unchanged one-body charge operator on ⁴He

Frozen before computing any ⁴He form factor. The [A = 3 LOCV result](trinucleon-ff-locv.md)
earned transfer; this is the first test of its operator against the ⁴He diffraction shape. The
experimental values are public and were transcribed and committed first (`bb8b82e`); this is
a model-output preregistration, not a blind experiment. Neither the elastic data nor a measured
radius enters the state or the charge operator.

## Experimental rows and decision rule

Score the [Frosch measurements](../../cards/data/reference/he4-ff-frosch1967.csv) checked against
the [published replots](he4-ff-data.md), using precisely these \(Q^2\) rows in fm⁻²:
1, 1.5, 2, 3, 4, 5, 6, 7, 8, 8.1, 8.5, 9, 9.5, 11, 12, 13.5, 15, 16, 18, 20.
Use the digitized central magnitudes and half the width of each digitized error bar. Compare
with \(|F_{\rm pred}|\) and report all pulls. No synthetic zero is added to the measurement rows.
The first three criteria retain the [A = 3 definitions](trinucleon-ff-locv-prereg.md#score-and-decision):

| Criterion | Pass rule |
|---|---|
| C1 — row accuracy | Median absolute relative error <15% and below both same-slope controls. |
| C2 — absolute accuracy | Mean absolute \(\lvert\Delta F\rvert < 0.05\). |
| C3 — resolved high momentum | Median absolute relative error ≤25% on rows with \(q>1.75\) fm⁻¹ and \(|F_{\rm exp}|/\sigma>3\) (16 rows, \(4\le Q^2\le20\)). |
| C4 — first diffraction zero | First positive-to-negative zero of signed \(F_{\rm pred}\) at \(Q^2=10.25\pm0.75\) fm⁻² (inclusive). The tolerance is the bracket from the Frosch markers at 9.5 and 11 on the two sides of the dip shown by Arnold, not a confidence interval for a measured root. |
| C5 — second maximum | The first local maximum of \(|F_{\rm pred}|\) after the first zero lies in \(11<Q^2<20\) fm⁻² and its height differs by ≤25% from the largest measured \(|F|\) on the frozen 12–20 fm⁻² rows: 0.009810 (bar half-width 0.000788) at 16 fm⁻². This is an observed peak proxy on a discrete row grid. |

Export the signed curve on \(0\le Q^2\le30\) fm⁻² with 0.05 fm⁻² spacing, including all rows.
Find the first zero by linear interpolation across the first downcrossing, and the first
subsequent maximum by a three-point parabola around its grid node. An absent zero or peak
fails its respective criterion. A missing zero also fails C5. All five must pass; otherwise
the outcome is **STOP**. Practical promotion additionally requires the model's all-row median
to beat Argonne's. The descriptive pulls from digitized bars do not constitute a covariance fit.

## State and operator

Use the [M04](../../../repos/asymmetric-tensor/Nuclear%20Geometry/trefoil_04_part2_quantum_gcm_z3_to_z7.py)
⁴He block at `03af72a68c705d12448070b69044686253d787eb` exactly as `main()` builds it:
L1713–1719, L1725–1726, L1764–1766 and L1791–1796. Export the `c4` prepared packets, canonical
transforms, M04 overlaps and other Hill–Wheeler matrices, and read the original `c_st` via
the [LOCV adapter](../machines/trinucleon_ff_locv.py). M04 uses one centered, common-width
\(b_{\rm core}=1.43\) fm closed-shell Slater configuration; its occupied 0s orbitals and paired
spin projections already give \(0^+\). M04 uses the identity Euler point here and no GCM
shape mixing. This state is a replay of the implemented LOCV-effective block
([Nuclear Geometry V3.4](../../../repos/asymmetric-tensor/Nuclear%20Geometry/Nuclear%20Geometry.tex)
L863, L934, L1243; M05 prints −28.243249 MeV). Check the energy against −28.243249 MeV at 1-keV
rounding; report the exact code result and any discrepancy, with no revision or state search.

Use `species_vectors`, `build_m01_sachs`, `charge_ff` and `slope_r2` from the
[frozen operator](../machines/trinucleon_ff.py). Keep mass-weighted \(r_i-R_{\rm cm}\), M01 free
proton/neutron Sachs factors with `dressed=False`, and \(q=\sqrt{Q^2}\) in fm⁻¹ as for A = 3.
No exchange charge, separate Jastrow factor, fitted radius, contraction, lab-coordinate rescale
or external CM factor enters. With common-width coincident packets, each Slater assignment
has the same spatial factor, so the LOCV kernel reduces exactly to the product of the two
canonical-spin overlap determinants times the angular-averaged intrinsic Gaussian for each
nucleon. For \(v_j=\delta_{ij}-m_j/\sum_k m_k\), that factor is
\(\exp(-q^2\sum_j v_j^2 b_j^2/4)\,j_0(q|\sum_j v_j\boldsymbol\mu_j|)\).
This specializes the A = 3 kernel's formula without changing its operator. The finite-\(q\)
one-body folding prescription is our extension.

Before scoring, check norm \(c^\dagger S c=1\), independently reconstructed overlap \(S\),
and \(q=0\) point kernels \(ZS\), \(NS\) to \(10^{-12}\) absolute; require the intrinsic
kernel to change by less than \(10^{-12}\) after translation by \((1.7,-0.9,2.3)\) fm and
the lab kernel to change by more than \(10^{-12}\). Require \(|F(0)-1|<10^{-6}\) and the
Richardson charge slope radius squared to match the M04 proton-radius matrix plus unchanged
M01 free moments within 0.5%. Export the primitive CM variance and CM/intrinsic covariances.

## Controls

- Gaussian \(\exp(-Q^2 R^2/6)\) and dipole \((1+Q^2 R^2/12)^{-2}\), both with the model's
  own slope \(R^2=-6\,dF/dQ^2|_0\). They have no zero and automatically fail C4 and C5.
- Wiringa et al., [Phys. Rev. C **89**, 024305 (2014)](https://doi.org/10.1103/PhysRevC.89.024305),
  Argonne [⁴He AV18+UX VMC density](https://www.phy.anl.gov/theory/research/density/he4.density),
  18-Dec-12 (500k samples), retrieved 2026-12-07. Argonne's
  [density page](https://www.phy.anl.gov/theory/research/density/) gives the same shape for
  protons and neutrons in this \(T=0\) state. Normalize to one particle with the published
  0.1-fm midpoint sum and fold with the same M01 Kelly convention used in the A = 3 comparator.
  This is a density-only impulse calculation, with no two-body charge. Retain its comparison
  against the model on the same rows and shape criteria.
- Compute the diagnostic density × nucleon-factor cross (M04 × Kelly; Argonne × M01-free).
  Neither diagnostic enters the decision.

## Frozen artifacts and run order

| Artifact | SHA-256 |
|---|---|
| [Frosch rows](../../cards/data/reference/he4-ff-frosch1967.csv) | `16ef51cbbea87eb13761f14d0e91cc44e6c6040ac32db4c61e0514082d8ce384` |
| [Argonne table](he4-ff-argonne-av18ux.density) | `41e82648b2d9a69af7ef4627486de91972796dcd5aec5446db1865fa6c14c237` (raw download `e15816f0c1d5409f35c99615bdc1053bebb1918f5f6d20b1b570b4f1d08616bd`; only trailing whitespace removed) |
| M04 | `7d8d41dd90788d25c5709f00ed635a2996aa0190c2a3ebb18595f24c7285582f` |
| M01 | `d5a0761088abe17581c13d42398a50de2557b8405518cef5bf5ed27525474062` |
| [Frozen A = 3 operator](../machines/trinucleon_ff.py) | `14eeb34eba96785ee716c14baefac364c5957ede92486f897fe0383810df6d3e` |
| [Frozen A = 3 LOCV adapter](../machines/trinucleon_ff_locv.py) | `f62b149721e1eb806b9735f5e27ce9626d6fa95d1c90baf9908d4a615a375dbc` |
| [A = 3 scorer](../machines/trinucleon_ff_score.py), `metrics` and `fold` | `6618ad144bca092c0a4e06864913e43ca3e16d289a7f04b7abb399374eb78be0` |
| [⁴He exporter](../machines/he4_ff.py) | `2316e59c86e16034a5f3bb4463d381b1977340fec152eb8205021454ba06cb4b` |
| [⁴He scorer](../machines/he4_ff_score.py) | `f8a6146238348513a364e7ed135255c3ec9e20da25566359fcb15da2e4cb9214` |

After committing this protocol and the two drivers, run and commit the model export. The
exporter reads no observations or comparator densities. After the export commit, invoke the
scorer and commit its evidence. Use cake, or tosh if cake is unavailable; record host, wall
time and peak RSS for each. The two commands are separated by the required export commit.

```sh
tools/ilk-remote cake --lane he4-ff --no-merge \
  --fetch nuclear/theory/results/he4-ff-model.json -- \
  env OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
  ilk-python nuclear/theory/machines/he4_ff.py \
  --ng "repos/asymmetric-tensor/Nuclear Geometry" \
  --out nuclear/theory/results/he4-ff-model.json

tools/ilk-remote cake --lane he4-ff --no-merge \
  --fetch nuclear/theory/results/he4-ff-score.json -- \
  ilk-python nuclear/theory/machines/he4_ff_score.py \
  --model nuclear/theory/results/he4-ff-model.json \
  --rows nuclear/cards/data/reference/he4-ff-frosch1967.csv \
  --argonne nuclear/theory/results/he4-ff-argonne-av18ux.density \
  --out nuclear/theory/results/he4-ff-score.json
```
