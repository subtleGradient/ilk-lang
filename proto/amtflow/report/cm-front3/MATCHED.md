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

## Results

All eight [seed records](matched.jsonl) passed the frozen scores. Spatial
error dominated throughout. The last two spatial orders were 1.9989 and
1.9997 (rounded); temporal orders across all grids were 2.00000–2.00071.
Dense cross-check errors were below 1.73e−15. The largest sampled spatial
error occurred at transit for every grid and seed.

| N | Final spatial L2 | Final fine time L2 | Worst fine map L2 | Fine brightest-site matches / 61 |
|---:|---:|---:|---:|---:|
| 24 | 56.48–62.10% | .0720–.0815% | 38.91–42.31% | 15–21 |
| 48 | 14.58–16.06% | .0198–.0224% | 10.43–11.36% | 37–50 |
| 96 | 3.66–4.03% | .00506–.00573% | 2.62–2.85% | 51–58 |
| 192 | .916–1.009% | .00127–.00144% | .656–.714% | 58–61 |
| 384 | .229–.252% | .000319–.000361% | .164–.179% | 59–61 |

Seed 62002 still exceeded 1% spatial error at 192. At 384 both exact
stencil and fine split matched all eight continuous global events with
worst map errors below .179%. Yet each missed one frame maximum for
62003 and 62008 and two for 62004. Even a final fine map correlation
above .999993 in every run does not guarantee identical site selections.
These numbers apply to this smooth spectrum and sampled events only;
they do not bound grid-scale noise, unsampled peaks or object persistence.

## Reproduction

Freeze `acff45a`. The [driver](../../shatter/amt_random_matched.py) uses the
62 conjugate pairs directly, so even at 384³ it only materializes grids for
the common samples. For either symbol `s`, each triple's parallel part is
constant. The remainder rotates at `|s|` with initial derivative from the
two signed curls (`i s ×` for curl). The split instead iterates half b,
full e, half b steps. The Fourier L2 ratios equal grid ratios because the
modes are distinct and below Nyquist even at N=24. A side-length transit
does not imply a recurrence for oblique modes.

CPU on `lila@cake`, NumPy 2.5.4. The first launch stopped before Python:
Darwin rejected `ulimit -d`. Instead the run used a 1 GiB RSS guard
sampled every 0.1 s (peak observed 77,776 KiB). From an unused lane:

```sh
tools/ilk-remote cake --lane cm-matched -- true
ssh lila@cake 'cd ~/ilk-lanes/cm-matched && OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 nice -n 10 .ilk-remote/bin/ilk-python -' <<'PY'
import subprocess as sp, sys
with open('matched.jsonl','x') as out:
    p = sp.Popen([sys.executable,'proto/amtflow/shatter/amt_random_matched.py'],stdout=out)
    while True:
        try:
            sys.exit(p.wait(timeout=.1))
        except sp.TimeoutExpired:
            rss = sp.run(['ps','-o','rss=','-p',str(p.pid)],capture_output=True).stdout.strip()
            if rss and int(rss) > 1048576:
                p.kill()
                p.wait()
                sys.exit('RSS limit exceeded')
PY
scp lila@cake:ilk-lanes/cm-matched/matched.jsonl /tmp/opencode/matched.jsonl
```

Each seed row includes SHA-256 of its initial complex128 coefficients
(little endian, positive representatives in C order), `dense_checks`,
continuous `reference_peak`, five `grids` and a `failures` list. `event`
is `[j,x,y,z]`; `matching_frames` includes the initial sample. `stationary_l2`
is a norm ratio, not its square. Orders use log₂(coarser error/finer error).
