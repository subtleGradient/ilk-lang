# Correlated-state transfer to ⁶Li and ¹²C

**Verdict: no validation credit, 0/3 primary observables.** The ⁴He development result did not establish transfer. The ⁶Li bare norm failed both numerical checks; the ¹²C bare norm failed replay, and the primary ¹²C curve did not resolve opposite signs around its apparent first zero. The failures prevent a physical interpretation of the validation residuals. No alternative passed or replaced the primary.

| Ket | ⁶Li Q (e fm²) | ⁶Li μ (μN) | ¹²C first zero, q (fm⁻¹) |
|---|---:|---:|---:|
| Identity | +0.06 ± 1.41 | +0.835 ± 0.062 | 1.720 ± 0.006 |
| **V-local** | **+4.29 ± 1.72** | **+1.46 ± 0.71** | **1.697 ± 0.084** |
| state-load | +4.83 ± 1.79 | +1.46 ± 0.69 | 1.594 ± 0.037 |
| packet-load | +4.84 ± 1.78 | +1.47 ± 0.71 | unresolved crossing |
| coordinate-load | +4.77 ± 1.87 | +1.42 ± 0.65 | 1.561 ± 0.034 |
| J1-local | +1.13 ± 1.39 | +5.34 ± 3.31 | nonpositive norm |
| D-identity | +3.25 ± 1.53 | +1.83 ± 0.94 | 1.06 ± 0.68, unstable |
| S-column | +0.98 ± 2.07 | +5.31 ± 3.81 | unresolved norm and crossing |

Entries are **raw estimates ± one jackknife SE**, not validated predictions. All rows in either isotope inherit its bare-replay failure. The [score receipt](corr-variants-score.json) includes every gate, leave-one-out root where available, comparator and residual.

- **⁶Li:** The order-4 and order-8 reference norms were 2.9773 and 3.0516, differing by 2.44% against the 2% gate. The identity Monte Carlo norm was 1.621 ± 0.172. The primary Q and μ uncertainties alone exceed the respective absolute residuals of the SA-NCSM Q (−0.08 versus −0.0806(6) e fm²) and GFMC IA μ (0.817(1) versus 0.822043(3) μN). The published Q comparator rounds to the observed value at its precision.
- **¹²C:** The exact-overlap grid refinement passed (0.99785 → 1.00423), but the identity estimate 1.051 ± 0.017 missed the reference by 0.047, outside the frozen replay tolerance. The primary's nominal zero is 0.152 fm⁻¹ below the experimental proxy. The [experimental shoulder interpolation](../../cards/data/reference/c12-ff-lovato-fig1.csv) gives 1.8490 fm⁻¹; changing the two magnitudes by their printed error bars gives 1.8475–1.8507, inside the much wider 1.8151–1.8723 shoulder bracket. The same interpolation gives 1.8821 and 1.8856 fm⁻¹ for AV18+IL7 GFMC one-body and one+two-body charge; the residuals are 0.0331 and 0.0366 fm⁻¹, respectively. The primary's central residual is larger than both, even before accounting for its sampling error.

The immediate computational limitation is estimating the projected norm and the small signed numerator together. A better many-body estimator should first reproduce the known identity norm, then resolve signed form factors or transition amplitudes with independent replicas. This run does not justify changing a physical load or tensor rule.

## Reproduction

The [seven variants](corr-variants.md) were frozen in `08ae8f6`, [development results](corr-variants-dev.md) in `abd0981`, and the [test and comparators](corr-variants-prereg.md) in `0625f75`. All raw validation outputs were committed in `eaefca3` before scoring. The [Python state export](corr-variants-states.json) used upstream `03af72a` directly: 60 packet×K coefficients for the ⁶Li J=1 state and eight packet coefficients for ¹²C J=0. Export on cake took 257.20 s and 449.5 MiB peak RSS. The [⁶Li receipt](corr-variants-6Li.json) used 128 × 128 samples on cake (80.42 s, 146.2 MiB). The [¹²C receipt](corr-variants-12C.json) used 128 × 1,024 on tosh (476.79 s, 221.0 MiB).

Commands from the worktree root, under `tools/ilk-remote HOST --lane corr-var --detach -- env` with a single BLAS thread:

```sh
ilk-python -B nuclear/theory/machines/corr_variants_export.py nuclear/theory/results/corr-variants-states.json
ilk-python -B nuclear/theory/machines/corr_variants_validation.py 6Li nuclear/theory/results/corr-variants-6Li.json --blocks 128 --batch 128
ilk-python -B nuclear/theory/machines/corr_variants_validation.py 12C nuclear/theory/results/corr-variants-12C.json --blocks 128 --batch 1024
```

The two validation jobs use the same exported coefficients. The separate [scorer](../machines/corr_variants_score.py) only reads committed receipts and the two reference tables. A synthetic ⁶Li-size spinor check on tosh agreed with independently expanding the selected determinant component within 6.7×10⁻²³ absolute.
