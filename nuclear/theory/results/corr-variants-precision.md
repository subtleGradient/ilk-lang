# Correlated-state precision rerun

**Both uncorrelated norm controls pass. The frozen primary fails all three validation rows.** Its ⁶Li quadrupole has the wrong sign, its magnetic moment is too large, and its resolved ¹²C first zero falls below the experimental shoulder bracket. The [⁴He development improvement](corr-variants-dev.md) did not transfer to these measurements.

| Bare norm control | Order 4 / order 8, refined mesh | Independent particle integral ± SE | Difference from order 8 | Allowed absolute difference |
|---|---:|---:|---:|---:|
| ⁶Li | 3.048824 / 3.051610 | 3.07125 ± 0.03699 | +0.01964 | 0.0875 |
| ¹²C | 1.004090 / 1.004230 | 0.98980 ± 0.00600 | −0.01443 | 0.0201 |

The two angular estimates differ by 0.091% and 0.014%, respectively (limit 2%). Both sampled identity norms are positive by more than five SEs. All three primary rows pass their numerical gates, including the signed-node and leave-one-out tests for ¹²C. The result is a failed comparison on these observables, rather than the [first run's failure to resolve the controls](corr-variants-score.md).

| Observable | Identity packet | V-local (primary) | Measured value or proxy | Closest preregistered conventional value |
|---|---:|---:|---:|---:|
| ⁶Li Q (e fm²) | +0.1435 ± 0.0135 | **+0.1557 ± 0.0161** | −0.0806(6) | SA-NCSM −0.08 (as printed) |
| ⁶Li μ (μN) | 0.8771 ± 0.0050 | **0.8676 ± 0.0049** | 0.822043(3) | GFMC IA 0.817(1) |
| ¹²C first zero q (fm⁻¹) | 1.7274 ± 0.0078 | **1.7035 ± 0.0190** | 1.8490; bracket [1.8151, 1.8723] | GFMC one-body 1.8821; one+two-body 1.8856 |

Model uncertainties are one jackknife SE; the pass rules use 2.365 SEs. The primary's carbon interval is [1.6585, 1.7485] fm⁻¹, wholly below the measured bracket. The ⁶Li magnetic moment moves toward experiment compared with identity, but still misses by 0.0455 μN versus the conventional central error of 0.0050 μN.

**Alternatives:** none passed. All six give positive ⁶Li quadrupoles. For carbon, state-load, packet-load and coordinate-load give 1.6694 ± 0.0177, 1.6582 ± 0.0188 and 1.6355 ± 0.0119 fm⁻¹. D-identity gives 1.5343 ± 0.0858 fm⁻¹. The J1-local and S-column carbon model norms are unresolved; their node estimates earn no interpretation. The [complete score](corr-variants-precision-score.json) retains the separate status of every row. There are no unmeasured forecasts to enter.

## Production record

The [deviations, code hashes and norm-only pilot results](corr-variants-precision-deviations.md) were frozen in `1cfb6c7`. The run used the original [preregistration](corr-variants-prereg.md) and the [same packet coefficients](corr-variants-states.json). No native kernel was required.

Both commands ran detached on lane `corr-var` with one BLAS thread per process:

```sh
ilk-python -B nuclear/theory/machines/corr_variants_precision.py 6Li nuclear/theory/results/corr-variants-precision-6Li.json --blocks 1024 --batch 512 --seed 163201 --workers 4
ilk-python -B nuclear/theory/machines/corr_variants_precision.py 12C nuclear/theory/results/corr-variants-precision-12C.json --blocks 1024 --batch 1024 --seed 163202 --workers 4
```

[⁶Li raw arrays](corr-variants-precision-6Li.json): cake, job `d20261207-181709-22c030`, 1,218.14 s wall; peak parent RSS 124.5 MiB, largest worker 486.6 MiB. RSS figures are per process.

[¹²C raw arrays](corr-variants-precision-12C.json): tosh, job `d20261207-181708-f5cd54`, 1,257.62 s wall; peak parent RSS 117.9 MiB, largest worker 168.0 MiB. Both receipts were checked for complete finite replicate arrays at the frozen budgets and committed at `94c14e6` before starting the [norm-first scorer](../machines/corr_variants_precision_score.py).
