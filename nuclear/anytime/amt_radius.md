# A charge-radius shortcut for M05 Stage 2A

Binyamin: for a specified tournament geometry, the Hamiltonian can be skipped entirely if the question is its charge radius. A single identity rotation gives a quick intrinsic estimate. Integrating just the one-body radius operator on your final Euler grid recovers your projected result. Neither calculation fits a coefficient to radii.

```sh
# From the repository root, in a Python environment with NumPy and SciPy
OPENBLAS_NUM_THREADS=1 python3 nuclear/anytime/amt_radius.py 20Ne --factor 1.03 --teacher
```

The input is the exposed ²⁰Ne winning architecture at **1.03 × its published scale**. This changes the centers and recomputes orbital overlaps and the charge-size correction. The three answers are the unprojected preview, the radius-only projection, and the optional actual upstream evaluation of the same configuration. Omit `--teacher` on a latency-sensitive path. The supported domain is the nine printed non-GCM winners, with local scale factors from 0.90 to 1.10. An off-scale configuration is a trial state, not a new determination of the ground state.

When a C compiler is present, `configuration` and `radius_only` run the compiled [`rprep` and `rproj` columns of m05core](../../proto/m05core.ilk/README.md) (same formulas, [timings](../theory/results/m05-rproj.md)); `AMT_NUMPY=1` forces upstream's `prep_su4_cfg` and the NumPy sum. The latencies in the CPU receipt below were measured with NumPy.

### What is being reproduced?

Reference: B. T. Bair-Mosheh, [companion Module 05](../../repos/asymmetric-tensor/Nuclear%20Geometry/trefoil_05_supernucleon_periodic_ladder.py), upstream `03af72a68c705d12448070b69044686253d787eb`; [the loader](../theory/machines/m05final_common.py) verifies the file SHA-256. We use the [public replay board and winning centers](../theory/results/m05-final-audit-work/replay-cake/m05final-replay.json) and the model side of [the replay printout](../theory/results/m05-final-audit-work/replay-cake/m05final-run.txt). The check verifies center coordinates, architecture, scale, diagonal bra/ket, and final grid for every winner.

* The board’s `r2` is the normalized point mean-square radius in fm², **not** the printed charge radius. The one-body kernel uses Gaussian midpoint squares, the packet width `b = 1.43 fm`, antisymmetrized overlaps, and the center-of-mass subtraction `1.5 b²/(4 Nα)` (M05 lines 920–925).
* In the diagonal calculation, if `B` is the raw Gaussian overlap between bra centers and rotated ket centers, the density factor is elementwise `B × B⁻ᵀ`. This follows by canceling the invertible orthonormalizing matrices in lines 769–773. The projection uses the upstream singular-value and overlap-weight screens and fourth-power determinant weights. We sum all surviving rotations rather than grouping symmetry-equivalent ones.
* The printed `rE Mod` is `sqrt(r2 + λ (0.8195² − 0.11699))` in fm. M05 lines 1210–1212 determine `λ` from the configuration’s mean proton and neutron pocket strengths. We call upstream `prep_su4_cfg`, or compute the fields of it that the radius reads, with just the needed fields of its frozen packet bank. No radius, dilation or overlap is cached by nuclide.

### Checks and scope

[Run the check](amt_check.py) to reproduce the [CPU receipt](amt_receipt.json). Seven nuclides are development cases; every configuration of ²⁰Ne and ⁴⁰Ca is reserved for the final comparison. The operator is derived without training. This split tests transfer of the calculation between architectures; the published winning geometries were known. The held-out check also changes each winner’s scale, so the reference answers cannot come from looking up its printed radius.

For ²⁰Ne at 1.03 × scale the preview gives **3.093292 fm**, then the projection gives **3.054261 fm**. Across the two reserved nuclides at factors 0.97, 1.00 and 1.03, mean absolute preview error was **0.0303 fm** against the actual teacher. Across all 13 replay and local-scale comparisons, the projected discrepancy was below **2 × 10⁻¹⁵ fm** on tosh.

The final-grid comparison is **fidelity to a finite quadrature**, not an error bound relative to exact angular projection or experiment. Grid choices are (6,5,6) for ²⁰Ne, ²⁴Mg, ²⁸Si and ³⁶Ar, otherwise (6,6,6); see the separate [convergence audit](../theory/results/m05-final-audit.md). This shortcut needs a specified architecture: it cannot select a winning minimum, mix GCM states, add excess neutrons, or infer radii across the chart.
