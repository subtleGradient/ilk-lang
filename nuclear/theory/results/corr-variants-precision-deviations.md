# Deviations: numerical precision rerun of the correlated-state transfer

The original [preregistration](corr-variants-prereg.md) (`0625f75`), [raw outputs](corr-variants-6Li.json) (`eaefca3`) and [score](corr-variants-score.md) (`f32c190`) stand. This is a requested post-score numerical replication, not another blind test. **Only the uncorrelated norm control was used to choose the fix and sample counts. No validation residual was used.** The diagnostics load the exported packet states but no measurement, comparator, or previous validation numerator. The covariance check uses invented packets.

## Diagnosis before rerun

| Norm-only test | ⁶Li | ¹²C |
|---|---:|---:|
| Original one-panel angular quadrature, orders 4 / 8 | 2.977250 / 3.051599 | 0.997854 / 1.004230 |
| Two-panel polar quadrature and doubled azimuth sampling, orders 4 / 8 | 3.048824 / 3.051610 | 1.004090 / 1.004230 |
| Original production identity sampler | 1.621 ± 0.172 | 1.051 ± 0.017 |
| Fresh seeds, original sampler, first quarter of larger diagnostic | 2.859 ± 0.366 | 1.017 ± 0.033 |
| Same diagnostic, all samples | 2.228 ± 0.145 (262,144) | 1.002 ± 0.013 (524,288) |
| Independent packet-density pilot, new estimator | 3.046 ± 0.087 (32,768) | 1.018 ± 0.038 (65,536) |

Errors are SEs across eight replicates. **⁶Li has two separate failures.** The order-4 discrepancy falls from 2.44% to 0.091%; order 8 itself changes by only 0.000011. Increasing the original sample count by 16× does not reliably recover the norm. Just 1% of draws carry 67–81% of the absolute weight across replicates (largest positive weight 25,057); the all-coordinate width mixture poorly samples a compact core with an extended pair. The original state includes packet centers out to 5.27 fm. Independent bra and ket orientations add signed cancellation. The one-relative-rotation, packet-density result recovers the reference without using its value in the estimator. The evidence identifies quadrature error and an inefficient importance distribution; it does not establish a wrong factor of two in the wave function.

**¹²C:** the fine angular integral changes by less than 10⁻⁷ on refinement. With unchanged old code and a fresh 4× sample, the earlier 0.047 norm excess disappears. This is consistent with sampling variance; it is not evidence of a deterministic normalization bug. The replacement samples independently so it also removes chain equilibration and autocorrelation as possible explanations. The pilot has not demonstrated a smaller per-sample variance for carbon.

Norm-only receipts: original [lithium](corr-variants-norm-probe-6Li.json), [carbon](corr-variants-norm-probe-12C.json); replacement [lithium](corr-variants-norm-direct-6Li.json), [carbon](corr-variants-norm-direct-12C.json). The [diagnostic](../machines/corr_variants_norm_probe.py) also integrates Gaussian overlaps over scrambled Haar rotations independently of the deterministic grid. That low-order angular sampling is a diagnostic, not the precision reference.

## What changes and why

1. Still compare Gauss orders **4 and 8** to the same 2% limit, but use each order on *each half* of `cos(beta)` with twice as many azimuths. The mesh changed; the old one-panel failure is not erased.
2. Importance-sample the exact unprojected packet Slater densities plus a full-support Gaussian. The [direct sampler](../machines/corr_variants_slater_draw.py) draws one particle from the normalized remaining one-particle projector, removes that occupied direction, and repeats. The product of these conditional densities is the normalized squared determinant. Rejection uses a checked spectral bound on the raw-orbital mixture; no Markov-chain burn-in or clipped weights. Use the **whole mixture** in the denominator, marginalizing over all output spins for lithium.
3. For lithium, write the left and right rotations as `U` and `U R`. The pair factors commute with a common rotation. Integrate `U` out: for the norm, Wigner orthogonality gives `3 δ_KH`; for the vector and quadrupole, average the same Wigner product times `n_a` or `n_a n_b`, `n = R_Uᵀ z`. This retains the full K mixture, laboratory M=1, and the intrinsic orbital derivative. The derivative samples one of three Cartesian components uniformly and multiplies by three. The [synthetic comparison](corr-variants-precision-check.json) with explicit, independently rotated lab-frame spinors agrees to relative 2.8×10⁻¹⁵ in norm, 3.1×10⁻¹⁵ in Q and 4.7×10⁻⁹ in μ at the original finite-difference step. For carbon the scalar already used one relative rotation. Both use independently scrambled Haar points per block. The actual identity control on each nucleus is a particle integral; neither denominator is set equal to the reference norm.
4. One production budget and fresh seed per nucleus: lithium **1,024 × 512**, seed **163201** (32× original count); carbon **1,024 × 1,024**, seed **163202** (8×). The pilot SEs scaled by the square root of count imply relative norm SEs of roughly 0.7% and 0.9%, respectively. This is a planning estimate, not an acceptance rule. Eight independent replicate means, same jackknife and same pass rules as before. All variants receive the same draws. Run on cake and tosh with `--detach`, independent replicates split among processes. No rediagonalization or native-kernel substitution.
5. Commit the raw production receipts before applying the [norm-first scoring entry point](../machines/corr_variants_precision_score.py). If either uncorrelated norm gate still fails, stop with **unresolved**, without a residual comparison or further passes. Otherwise apply the original comparator and pass code verbatim. Existing results are kept under their original paths.

## SHA-256 at freeze

| Input or code | SHA-256 |
|---|---|
| [Preregistration](corr-variants-prereg.md) | `ea5a5983d3bcf2f3b289dfb75d95b98b11cc1770fe0fa2ca67bc3daef9de5e3a` |
| [State export](corr-variants-states.json) | `67d75fb9e921750a2467996e32645419059f63ae2e584e4f481d56d27e9230cf` |
| [Pair bank and variants](../machines/corr_variants.py) | `3f0726a1978d619a0ed35b2ce264d34e4b92c67d0c86340629ddc0a468182004` |
| [Spin action; now allows parallel K columns](../machines/corr_variants_dev.py) | `b8ae4c8f64b79c3cdef394303886c074890075986c8770fc979caae305453918` |
| [Carbon spin-path action](../machines/corr_variants_gt.py) | `78cd957fb439bdc602a7b669fe392148405252b8b8314bd7dc6d86c1c63e23e8` |
| [Precision estimator](../machines/corr_variants_precision.py) | `63ed1428cbdd90b60c712bb18e034376d5459aadb83965a538b56fb8954f1c6c` |
| [Direct Slater sampler](../machines/corr_variants_slater_draw.py) | `2222dfd8374912208e8b06c37621f4423dcca992a35fbb1e568516b01031cf4c` |
| [Norm diagnostic / quadrature](../machines/corr_variants_norm_probe.py) | `03118a9037bae90350ed87c6449e78057126ba99f2e85b116d4caf349f880fa8` |
| [Synthetic covariance check](../machines/corr_variants_precision_check.py) | `f1d3a6bee7236358a3ee891fafd76be3563547ad830b4371ae93d92cc5298a08` |
| [Scorer; only the receipt path prefix changed](../machines/corr_variants_score.py) | `3e1e7b21ebaaf179bb148e5b9a284340039d478a4e434de66c702f2ff251e3d5` |
| [Norm-first stop](../machines/corr_variants_precision_score.py) | `62ad88bd8630d850a90538aa337e06dddf725f48c95866a8e13714653b9cccf3` |
