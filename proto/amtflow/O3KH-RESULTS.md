# O3KH: low positive pressure shear

2026-12-12. [Frozen protocol](O3KH.md) `71685c4`. [Numerical receipt](shatter/o3kh.json).

**No empty region, even transiently at the sample times.** All 12 runs
finished at t=96. Over 2,316 snapshots, the largest sampled nearest-centre
distance was 0.83224 (P=.04, N=96, stronger subharmonic, t=14). Adding
the pixel half diagonal 0.08839 still gives <0.921 everywhere by the
distance Lipschitz bound. The support radius is 1. No empty track,
persistent hole or spinning void, independent of component thresholds.
The time between snapshots is not certified.

**Angular flow did respond.** At t=16 the stronger-subharmonic case
scored −.259 / +.260 on the two sheets at P=.04, N=96; its reflection
scored +.259 / −.260. At N=128 it was −.270 / +.302 and the opposite,
respectively. Straight controls were near zero then. This descriptive
comparison is not an onset test. Late angular extrema also occur in
unperturbed controls, which are free to amplify numerical symmetry
breaking. The score takes a spatial maximum and can catch noisy
local motion. In particular, at P=.04, N=128 the stronger perturbation
gave fewer late angular hits than the straight control.

**No roll-up age or pairing time identified.** The fundamental A₄
never met .12, even though stronger subharmonic input produced larger
A₂ than weak input in all three blocks. At N=128, A₂ reached .213
from about .029 initially, but a long wave growing directly is not
evidence that two earlier rollers merged. All onset and takeover
comparisons are censored; neither faster pairing nor absence of KH
instability follows. No extended sweep.

| P | N | case | max d | peak A₂ | peak A₄ | late angular hits y=0 / 16 | final mass ≥b |
|---|---:|---|---:|---:|---:|---:|---:|
| .04 | 96 | straight | .665 | .037 | .048 | 44 / 44 | 85.5% |
| .04 | 96 | weak | .763 | .064 | .052 | 31 / 33 | 81.3% |
| .04 | 96 | strong | .832 | .109 | .049 | 33 / 32 | 81.0% |
| .04 | 96 | reflected | .832 | .109 | .065 | 30 / 36 | 81.6% |
| .04 | 128 | straight | .502 | .043 | .031 | 21 / 26 | 84.3% |
| .04 | 128 | weak | .636 | .059 | .095 | 10 / 8 | 78.1% |
| .04 | 128 | strong | .749 | .213 | .069 | 11 / 6 | 78.0% |
| .04 | 128 | reflected | .749 | .213 | .069 | 16 / 12 | 77.2% |
| .16 | 96 | straight | .529 | .063 | .051 | 48 / 48 | 96.5% |
| .16 | 96 | weak | .571 | .065 | .074 | 31 / 34 | 93.8% |
| .16 | 96 | strong | .648 | .159 | .059 | 31 / 35 | 93.9% |
| .16 | 96 | reflected | .649 | .159 | .059 | 35 / 35 | 94.1% |

Peaks over either sheet, not necessarily simultaneous. Late hits count
frames with |score|≥.25 of 49 samples, not vortex lifetime. Maximum
relative energy change 17.88 ppm, momentum change norm <2.51e−12.
All parcels began above b. **Every .04 run failed the final 90% bulk
gate**, unlike .16; positive starting pressure is not positive pressure
throughout. Below-shelf mass is not vacuum. The model permits overlapping
parcels and has resolution-dependent self binding. The substantial change
in modal response and late angular hits with N precludes a convergence
claim. These findings apply to the proposed law and this matrix only.

## Replay

In a fresh directory on cake, copy `shatter/o3kh*.py`, `shatter/cohere2.c`
and `shatter/cohere2.py` (the latter two from `4c40a3f`). The
[builder](shatter/o3kh_build.py) checks the original C hash, replaces
initialization, duration and output cadence only. Native layout as in
[COHERE2](COHERE2-RESULTS.md). Apple clang 21.0.0 arm64, Python 3.9.6,
NumPy 2.0.2, SciPy 1.13.1. Under `nice -n 15 bash`:

```bash
set -e
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1
python3 o3kh_build.py > o3.c
clang -std=c99 -O3 -ffp-contract=off -Wall -Wextra o3.c -lm -o o3
python3 o3kh_check.py
for n in 96 128; do
  for i in 0 1 2 3 4 5 6 7; do
    if (( n == 128 && i >= 4 )); then continue; fi
    ./o3 "$n" "$i" > "$n-$i.bin"
    python3 o3kh.py "$n" "$i" < "$n-$i.bin" > "$n-$i.json"
  done
done
python3 o3kh_collect.py > replay.json
```

Indices 0–3 use P=.04, indices 4–7 repeat those cases at .16. Receipt
SHA-256 hashes cover each raw binary. `sheets` in y=0,16 order;
mode pairs in k=2,4 order. `descriptive_snapshots` adds post hoc
time slices `[signed angular extremum,A₂,A₄]` for both sheets. Tied
onsets use y=0. Only populated angular stencils enter extrema.
