# Finite-range K probe: bounded vacuum opened, none survived

2026-12-12, **PROPOSED**. [Shear freeze](COHERE2.md) `9a52465`,
[impact freeze](COHERE2-IMPACT.md) `bccdd8e`, [numerical receipt](shatter/cohere2.json).
16 completed trajectories on cake, 129 observations each. No forced motion
after initialization. This tests an ideal cohesive alternative to AMT, not
the Maxwell/De mechanism or a species score.

At 2.6c the offset impact produced an empty disk of radius **at least
0.955 / 0.839** at t=2.25 (96² / 128²). Both lie inside bounded,
non-winding vacuum components. The head-on controls also opened. The
offset openings had weak mean rotation, about 0.06c. **No qualified
tracks at either resolution.** Even dispensing with all size, shape,
spin and identity cuts, there is no vacuum at t=32 in any run.

## Measurements

Each pair is coarse / fine. d is distance to nearest centre maximized over
sampled pixels and times. The frames column counts snapshots with *any*
whole empty pixel, not a lifetime or necessarily the same component.

| case | initial velocity | max d | frames | worst relative energy change, ppm |
|---|---|---:|---:|---:|
| 0 | rest | .206 / .088 | 0 / 0 | <.001 / 0 |
| 1 | straight shear | .222 / .140 | 0 / 0 | .038 / .005 |
| 2 | disturbed shear | .468 / .422 | 0 / 0 | 4.62 / 1.89 |
| 3 | fast disturbed | .645 / .472 | 0 / 0 | 9.53 / 2.52 |
| 4 | head-on 1.6 | 1.042 / .942 | 0 / 0 | 32.15 / 6.21 |
| 5 | offset 1.6 | 1.041 / .986 | 0 / 0 | 18.12 / 4.85 |
| 6 | head-on 2.6 | 1.763 / 1.615 | 17 / 8 | 33.42 / 13.89 |
| 7 | offset 2.6 | 1.955 / 1.839 | 27 / 22 | 19.89 / 10.24 |

Distance is 1-Lipschitz. A sampled d>1 guarantees an empty open disk
of radius d−1. Adding the pixel half-diagonal 0.08839 to max d bounds
the true maximum from above. Thus cases 0–3 had full coverage at every
sample. The coarse 1.6 impacts opened tiny gaps even without a whole
empty pixel; at fine resolution the pixel test is inconclusive for
such gaps. No sampled peak met the frozen d≥2 cut; between-pixel
peaks can be larger. The final impact upper bound was ≤0.616.

**Post hoc** at the sampled peak, including subthreshold openings,
using the frozen connectivity, envelope and annulus definitions:

| case | time | witness area | possible envelope area | tangential speed (signed) |
|---|---:|---:|---:|---:|
| 6 | 2 | 9.875 / 7.813 | 12.250 / 10.094 | −.038 / +.014 |
| 7 | 2.25 | 5.422 / 3.672 | 8.203 / 6.969 | +.059 / +.060 |

These are local particle means, not wall speeds. Case 7 peaks were
near (23.06,20.81) / (23.06,20.94), at the retreating back of the right
jet. A plausible mechanism is separation under rapid unloading; offset
alone did not sustain the opening. The area change with refinement is
substantial. Both time step and parcel mass changed; this is no continuum
convergence result. At N=96 the strict offset y cut excludes on-edge
rows, so case 7 also starts with slightly less moving mass per jet.

Total mass 1024; initial parcel density 1.00514 / 1.00121 (quadrature).
Across all observations ≥96.21% of mass remained at ρ≥b, ≥99.27% at
the end. Maximum absolute change of total momentum normed as |p−p₀|
was below 1.0e−11. All energy and bulk gates passed. See receipt for
initial/final energy partitions, density ranges, peak data and SHA-256
of each raw trajectory. No continuous-time survival inference from
subthreshold snapshots.

## Replay

Copy `shatter/cohere2.c` and `shatter/cohere2*.py` to a fresh isolated
directory on cake. Apple clang 21.0.0 arm64, Python 3.9.6, NumPy 2.0.2,
SciPy 1.13.1. Run there under `nice -n 15 bash`:

```bash
set -e
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1
clang -std=c99 -O3 -Wall -Wextra -ffp-contract=off cohere2.c -lm -o sim
python3 cohere2_check.py
for n in 96 128; do
  for i in 0 1 2 3 4 5 6 7; do
    ./sim "$n" "$i" > "$n-$i.bin"
    python3 cohere2.py "$n" "$i" < "$n-$i.bin" > "$n-$i.json"
  done
done
python3 cohere2_collect.py > replay.json
```

The first four cases used the C source at `bccdd8e` before adding
the impact initializer. For exact build provenance use that source for
0–3 and the current one for 4–7. Floating-point hashes are build specific.
Native records are eight doubles (x,y,u,v,ρ,ax,ay,e′) per parcel, row
major per sample. Static solver arrays (~21 MiB), fixed pair budget with
hard stop, one frame at a time in analysis; ≤3 single-thread jobs at once.
The detector instrument passed a separate wrapped disk, possible winding
connection, spin, persistence and split/merge check. No planted test
state entered the dynamics.
