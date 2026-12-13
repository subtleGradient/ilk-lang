# One box transit of the same random polynomial

In [PP §13.1](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1847-L1874)
Binyamin leaves compression in symmetric diagonals. In weak defect-free vacuum,
skew divergence changes transverse momentum and cyclic closure changes rotation.
Substituting the latter into the differentiated former gives a wave because
solenoidal slip removes the gradient of divergence. Raising
[flips only mixed entries](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L701).
For lower triples `e=(01,02,03), b=(23,31,12)` we therefore read **raised**
first-index divergence as `e′=−curl b` and **lower** closure as `b′=curl e`
in `ct`. Reversing both signs could pass a speed test while changing the
trajectory. This [indexed choice](../../sources/wiki/tensor.md) does not settle
the printed field-pair orientation. PP blob `03763aebdefad695680bbf4619936bdbfe4d0572`.

## Frozen before execution

Numerical control only. Extend the [short spatial check](../../shatter/amt_random_space_check.py),
not the spectrum or seeds of the [random replay](RANDOM.md). Unit periodic box;
PCG64 seeds 62001–62008, one complex standard-normal draw (real then imaginary
arrays of shape 62×2×3) for each lexicographically positive integer triple
in [−2,2]³, with conjugates. Project both triples perpendicular to `k=2πm`
once, normalize joint six-entry RMS to 1e−7 once. Reuse identical coefficients
at N=24,48,96,192,384. No grid projection: retain and report the stationary
longitudinal L2 fraction for `q=N sin(k/N)`.

Compare exact time at k, exact time at q, and the [symmetric split](../../shatter/amt_transverse.py)
at q with `Δct=0.1/N` and `0.05/N`. Save comparisons at `ct=j/60`, j=0…60.
Spatial = exact q vs exact k; temporal = split vs exact q; combined = split
vs exact k. Report final and worst sampled relative six-entry L2 (reference
denominator; Parseval). At N=24 check sparse exact q at transit and one fine
split step against [dense exact](../../shatter/amt_skew_exact.py) and dense
split respectively; stop on error >1e−12, invalid arithmetic or nonfinite data.

For exact q and fine split versus exact k, compare concentration (sum of six
squares divided by current spatial mean) on common 24³ nodes only. Record
worst relative map L2, final centered map correlation, number of matching
frame maxima, global sampled peak value, frame and xyz (earliest then
lexicographic ties), and value at the reference peak event. No alignment.

Per seed require both last spatial doubling orders and fine-vs-coarse temporal
orders at every N in [1.9,2.1] using final errors; at N=384 require final
spatial <1%, fine temporal <0.01%, both worst map errors <1% and identical
global peak events to continuous. Finish all eight even on score failures,
report each miss, no tuning or extra seeds. No physical inference.
