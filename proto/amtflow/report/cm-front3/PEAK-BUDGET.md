# Seed 41: spatial resolution at exact time

In [PP §13.1](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1847-L1873)
Binyamin keeps compression in symmetric diagonals. In defect-free vacuum
with macro plus dynamic load much smaller than Pc, raised skew divergence
couples slip to rotation; lower cyclic closure gives rotation's response.
Substitution reduces to a wave at c for solenoidal slip. [Raising reverses
only mixed signs](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L701).
Reversing both first-order signs could pass a speed test but change the
signed samples. We use the [indexed convention](../../sources/wiki/tensor.md)
and retain stationary longitudinal mismatch as a numerical extension.
This synthetic control tests spatial error only.

**First passing side lengths: 816, 144, 96** for second, fourth and sixth
order respectively, among integer refinements of 48. Whole-grid error
decides all three. Even sixth order at 48 passes the site test while
missing the endpoint field by 10.545%.

## Frozen before the budget run

Given only frame zero of the [same recording](PEAK-SPACE.md), derive six
lower skew planes at equal ct for each stencil. Compare to the unprojected
Fourier limit, never to subsequent recorded frames. The site and time
were selected in earlier work, so this is a regression test.

* Period 48, spacing 48/n. Search n = 48, 96, …, 1536 in ascending order
  per stencil, stopping at the first joint pass. No monotonicity assumption.
* Require `max ||A_n(ct) - A_limit(ct)||₂ / ||A_limit(ct)||₂ < 0.01`
  over all 61 saved times `ct = 0.8 j`, j = 0…60. Norms include all six
  planes on the common 48³ nodes. A failing endpoint suffices to reject;
  check every time for survivors.
* Also require `|C_n / C_limit - 1| < 0.01` at (42,20,37), ct = 33.6.
  C divides summed six-plane squares there by their own simultaneous
  48³ mean. No moving the site or aligning phases.

## Results

All errors below are percentages. Each winner's maximum occurred at ct = 48.
Every smaller candidate failed at that endpoint; shown beside each winner
is its immediate predecessor.

| Order | n | L² at 48 | Concentration | Site error | Joint |
|---:|---:|---:|---:|---:|:---|
| 2 | 768 | 1.020618 | 3.154690 | 0.076609 | fail |
| 2 | 816 | 0.904112 | 3.154397 | 0.067304 | pass |
| 4 | 96 | 3.315033 | 3.134463 | 0.565065 | fail |
| 4 | 144 | 0.677566 | 3.147414 | 0.154219 | pass |
| 6 | 48 | 10.544994 | 3.124863 | 0.869590 | fail |
| 6 | 96 | 0.279113 | 3.149369 | 0.092196 | pass |

These minima apply to this series, candidate list and saved times. They
do not bound errors between saves, measure kernel throughput or include
time discretization.

## Independent site confirmation

Before this search, the [packed oracle](../../shatter/amt_peak_oracle.py)
at `52d89d3` reproduced [4f64a7d](PEAK-SPACE.md) by direct signed sums.
At ct = 33.6 the second-order concentrations for n = 48, 96, 192, 384,
768, 1536 and the limit were 7.126126843, 3.755751483, 3.240114176,
3.164140854, 3.154690084, 3.152846770 and 3.152275171. Maximum absolute
difference from the six-decimal output was 4.829e−7 (threshold 5e−7).

Removing the continuum-parallel part once at the start, retaining the
mean, gave 3.174653251. The absolute shift 0.022378080 was 0.5631% of
the 3.973851672 difference between exact-time 48 and limit. Relative
grid L² shifted by 0.01294988 versus 0.95875329, a ratio of 1.3507%.
Both ratios were below the frozen 10% sensitivity threshold. This control
isolates removal of the mismatch, not all polarization-axis effects.

## Method and receipt

The [budget script](../../shatter/amt_peak_budget.py) packs planes
`(01,02,03) + i(23,31,12)` as Z. For signed m from −24 to 24 per axis,
split each aliased coefficient equally among its representatives. With
`h = 48/n`, use `q = Σ_j w_j sin(2πjm/n)/h` componentwise, j starting
at 1, with exact alternating zeros. Weights are `(1)`, `(4/3,−1/6)`
and `(3/2,−3/10,1/30)` respectively. The limit uses `2πm/48`.
Rotate by the generator `Z′ = −q × Z` at each requested time, retaining
null modes. Check the cached rotation against the oracle at 33.6. Only
49³ modes are needed; sum directly at the site and fold aliases before
Parseval for common-node norms. No refined volumes or time steps.

On tosh, NumPy 2.5.5, in `~/ilk-lanes/cm-peak-oracle` with both scripts,
`amt_record.py` and `amt_sample.py`, input SHA-256
`7b0c3075c2b6f98e5f4c080ef0661fd6223696c684a8367ac79c4684f256dc11`:

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 15 prlimit --as=1073741824 -- \
  ../.venv-ref/bin/python amt_peak_budget.py ../cm-front3/random02/41-transverse.amt
```

For the independent check substitute `amt_peak_oracle.py` and append
`reference.txt`, the saved stdout of the [earlier audit](PEAK-SPACE.md#receipt).
