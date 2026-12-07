# Preregistration: ³H/³He charge form factors from M04 LOCV states

This is a preregistered **wavefunction-source retest on exposed experimental rows**. Collard's
rows were already used in the [M03 test](trinucleon-ff-prereg.md). No LOCV form factor has been
computed yet. Only the wavefunction source changes: the primary is the same intrinsic one-body
charge operator with the same free M01 nucleon factors and no exchange charge. The matrix
elements have to be taken in M04's displaced Slater-packet basis.

## Pinned inputs

| Artifact | SHA-256 |
|---|---|
| [M04](../../../repos/asymmetric-tensor/Nuclear%20Geometry/trefoil_04_part2_quantum_gcm_z3_to_z7.py) at `03af72a68c705d12448070b69044686253d787eb` | `7d8d41dd90788d25c5709f00ed635a2996aa0190c2a3ebb18595f24c7285582f` |
| [LOCV exporter and basis adapter](../machines/trinucleon_ff_locv.py) | `f62b149721e1eb806b9735f5e27ce9626d6fa95d1c90baf9908d4a615a375dbc` |
| [Frozen operator](../machines/trinucleon_ff.py) | `14eeb34eba96785ee716c14baefac364c5957ede92486f897fe0383810df6d3e` |
| [Frozen scorer](../machines/trinucleon_ff_score.py) | `6618ad144bca092c0a4e06864913e43ca3e16d289a7f04b7abb399374eb78be0` |
| [Collard rows](../../cards/data/reference/collard1964-table2.csv) | `e482c15201e13a55bbe03d86f68173f5cc9caa429ba6bfece9ebefc283085d5e` |

The byte-identical M01 (free and Kelly Sachs factors), M03 (diagnostic bank only), and Argonne
³H/³He AV18+UX densities retain their hashes in the [first preregistration](trinucleon-ff-prereg.md#1-frozen-artifacts-sha256).

## State export and center of mass

- Use the pinned M04 `main()` setup and nested `run_ax_z3` verbatim (L1713–1719, 1725, 1764–1766,
  1913–1952, 1959–1965), skipping unrelated stages. Run both three-configuration, \(J^\pi = 1/2^+\)
  blocks with their original axial projection. Capture `c_st` from the original ground-state
  `solve_hw_spectrum` return frame. Export prepared centers, widths, spinors, canonical orbital
  transforms, projection grid and weights, projected matrices, and the normalized coefficients.
- The [monograph](../../../repos/asymmetric-tensor/Nuclear%20Geometry/Nuclear%20Geometry.tex)
  L1199 and [#112](https://github.com/lilalittle/asymmetric-tensor/issues/112) identify these
  states by \(E=-8.287/-7.419\) MeV (³H/³He). Check to that precision. If the pinned code prints
  different energies, report both and score the exact pinned-code states as such, without
  searching other parameter settings or revisions. The exported vectors are packet GCM
  states of M04's LOCV effective Hamiltonian (L437–469); no additional two-body Jastrow factor
  is applied.
- M04 centers packet **centroids** in `prep_config` (L471–479) and explicitly subtracts CM
  kinetic terms (L1134–1145). The localized packets still have finite CM width. With multiple
  widths and unequal masses there is no common factor that can be divided out of a form
  factor. Report the per-mode primitive Gaussian CM variances and the largest absolute
  covariance of \(R_{\rm cm}\) with \(r_i-R_{\rm cm}\). These characterize the basis; they are
  not additional state constraints.
- For the observable, integrate over the CM coordinate in the full exported GCM density
  (i.e., trace out CM). This leaves the original coefficients, overlaps and intrinsic reduced
  density intact, including any width-induced CM–intrinsic entanglement; a separate \(P_{\rm cm}=0\)
  wavefunction projection would define a different state. No Tassie–Barker factor applies.
  Evaluate the same \(j_0(q|r_i-R_{\rm cm}|)\) using `species_vectors` and `charge_ff` from
  the frozen operator. In each Slater determinant assignment the matched packets give
  independent real Gaussian coordinates with means \(\boldsymbol\mu_j\) and per-axis variances
  \(s_j\). With \(v_j=\delta_{ij}-m_j/\sum_k m_k\), the angular-averaged Gaussian integral divided
  by its overlap is
  \[
  \exp\!\left(-\frac{q^2}{2}\sum_j v_j^2 s_j\right)
  j_0\!\left(q\left|\sum_j v_j\boldsymbol\mu_j\right|\right).
  \]
  Contract the signed assignments including canonical-orbital determinants, then the M04
  angular/parity weights and Hill–Wheeler coefficients. No real-space sampling or fitted radius.
- **Gates before scoring.** Require \(|c^\dagger S c-1|\), the maximum elementwise difference of both
  the overlap and the two \(q=0\) point matrices from \(S,\ ZS,\ (A-Z)S\) (where \(S\) is M04's
  overlap matrix), and the maximum kernel change after shifting all bra and
  already rotated ket packets by \((1.7,-0.9,2.3)\) fm, all within \(10^{-12}\). The same shift
  must change the raw laboratory point kernel by more than \(10^{-12}\). Require
  \(|F(0)-1|<10^{-6}\) and the Richardson slope of \(F\) at zero to agree within 0.5% with M04's
  independent intrinsic proton-radius matrix plus the unchanged M01 analytic moments.

## Score and decision

Use the ten frozen Collard HEPL-336 (October 1964) Table II rows per isotope, \(1\le q^2\le6\)
fm⁻², and report pulls on \(|F|\). Require each isotope to pass all three: **C1** median absolute
relative error <15% and below both same-slope Gaussian and dipole; **C2** mean absolute error
<0.05; **C3** median absolute relative error ≤25% on resolved \(q>1.75\) fm⁻¹ rows with
\(F_{\rm exp}/\sigma>3\). Otherwise **STOP**. A screen pass on both earns independent replication
and unchanged-operator ⁴He transfer. Practical promotion additionally requires beating the Argonne
median on both.

Keep the diagnostic density × nucleon-factor cross and the same \(q\sqrt{1-\lambda}\) proton-only
and proton-plus-neutron contractions. Evaluate M03's diagnostic \(\lambda\) on the new state:
M03 L933–946 weights its Gaussian pair operator by \(0,\ 1/Z,\ 2/Z\) for nn, pn, pp,
respectively; use that same M03 bank and M04's Gaussian pair integrals in `r2_ilam_cov`.
This is distinct from M04's own \(I_\Lambda\). No diagnostic rescues a primary miss.

## Commands and order

Commit this protocol and its adapter, run the model without reading the Collard observations,
commit the model/state output, then invoke the unchanged scorer and commit that result.
Record host, wall time and peak RSS. The endorsed hosts are cake (preferred) or tosh.

The first cake attempt after `0fc79a9` stopped before writing or displaying any model output:
the adapter interchanged the projection-grid and momentum axes at the shift check and
contraction. The adapter hash above includes the axis fix. The calculation and criteria are
unchanged.

```sh
tools/ilk-remote cake --lane ff-locv --no-merge \
  --fetch nuclear/theory/results/trinucleon-ff-locv-model.json -- \
  env OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
  ilk-python nuclear/theory/machines/trinucleon_ff_locv.py \
  --ng "repos/asymmetric-tensor/Nuclear Geometry" \
  --out nuclear/theory/results/trinucleon-ff-locv-model.json
tools/ilk-remote cake --lane ff-locv --no-merge \
  --fetch nuclear/theory/results/trinucleon-ff-locv-score.json -- \
  /usr/bin/time -lp ilk-python nuclear/theory/machines/trinucleon_ff_score.py \
  --ng "repos/asymmetric-tensor/Nuclear Geometry" \
  --collard nuclear/cards/data/reference/collard1964-table2.csv \
  --argonne-dir nuclear/theory/results/trinucleon-ff-work \
  --model nuclear/theory/results/trinucleon-ff-locv-model.json \
  --out nuclear/theory/results/trinucleon-ff-locv-score.json
```
