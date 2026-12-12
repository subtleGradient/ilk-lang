# SRVOID3 — full-volume challenge to the planar opening

2026-12-12 · [Frozen screen](SRVOID3-FREEZE.md) `8c647c7` ·
[Work order](../../.tasks/task-srvoid3.md) · [2D reference](SRVOID.md)

**Empty space survived the move to 3D. The compact, reproducible
enclosure did not pass this screen.** There really is a bounded,
non-wrapping gap on the finer grid, large enough for an empty ball
of radius 1.3878. It is too broad for the frozen half-box test.
No unit ball fits in any sampled coarse frame, and the fine rest
state itself releases energy. Do not promote the planar result to a
resolution-independent 3D structure.

## What the volume actually contains

The periodic cube is 12 on each side. At t=38.5 on 32,000 parcels:

* Center (7.9375, 7.9375, 4.3125), minimum distance to **all** parcel
  centers including periodic images 2.38780772. Unit support therefore
  leaves an open ball of radius 1.38780772. Its face-connected witness
  component alone certifies 113.302734375 cubic units of vacuum.
  The launch center is occupied: its nearest parcel is .1345 away.
* Every voxel in each of the full slabs x, y or z in [0,.125] is
  certified occupied. No possible vacuum can escape across any seam.
  Independently the 26-neighbor lift detects no winding. **The
  rejection is for extent, not winding**: the witness spans
  6.75 × 6.625 × 6.625, above the frozen limit of 6. This is not a
  claim that the entire component is spherical or simply connected.
* At 48 the fine run still has a certified empty radius 1.1235 and
  the same occupied-slab test passes. Its witness spans
  8.125 × 7.375 × 7.75. These snapshots do not establish identity
  over time. Possible components never wound in any of the five runs.

The [post-screen ball audit](shatter/srvoid3_ball.py) checked for an
empty unit ball **even outside** the size gate. For cells with
`d+pad≥2` it subdivides by eight, checks exact nearest neighbors, and
excludes children only by their own half-diagonal upper bound. All
frames resolved. Unit balls existed on 29 of 97 fine samples, first
at 25.5. The longest uninterrupted sampled sequence was 31.5–41;
this does not require the same component. Neither coarse run had one
(0/97, 0/49). No claim about between-sample events.

## Frozen comparison

Uniform FCC starts, radius-4 spherical release, ρ̄=.46, U=.30.
The velocity is the 3-vector `2U X exp(−s/(1−s))/(1−s)²`,
X=(position−center)/4, s=X·X<1, zero outside. Peak initial |v_z|
was .624 and .637 respectively; both also evolved transverse to z.
All three canonical momenta are kicked by the full central forces.
Both density sums use 21/(2πh³) normalization, the derivative uses
20/h² times that prefactor before the cubic factor and separation
vector. Same [memory, work and potential](MEMVOID-FREEZE.md) as
before. No opening switch, deletion or clipping.

| Parcels | dt | End | First witness | Max grid d | Best radius inside extent gate | Max witness volume inside gate | Peak speed / c | Max relative energy error |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 16,384 | 1/32 | 48 | 3.5 | 1.961 | .1955 | .0332 | .9452 | .0001813 |
| 16,384 | 1/64 | 24 | 3.5 | 1.924 | .1920 | .0332 | .9659 | .0000473 |
| 32,000 | 1/32 | 48 | 4 | 2.388 | .3900 | 2.971 | .9811 | .0001913 |

No component passed all three tests (extent, radius ≥1, witness
volume ≥4π/3), so no qualified track triggered the 96-unit extension.
This is a 48-unit screen. The coarse dt comparison through 24 reduced
energy error 3.84× and reproduced onset and small compact volume,
but total certified empty volume at 24 differed (116.7 vs 87.9).
The larger late gaps are not converged. All numerical books passed;
maximum canonical momentum change <7.11×10⁻¹³. The tangential-speed
proxy exceeded v_s at .6875 on both coarse clocks and 1.0625 on
the fine grid. These are not relativistically covariant interactions.

### Resolution changes the reference material

| Launch at t=48 | Coarse | Fine |
|---|---:|---:|
| Initial kinetic / potential | 15.556 / 78.597 | 15.557 / 70.881 |
| Final kinetic / potential / memory / lost | 18.597 / 73.751 / .014 / 1.778 | 36.847 / 45.993 / .023 / 3.562 |
| Peak kinetic fraction, last 16 | .202 | .435 |
| Initial short / wide density | .496 / .474 | .474 / .463 |
| Final short min / mean / max | .320 / .610 / .764 | .298 / .592 / .790 |
| Final wide min / mean / max | .182 / .578 / .667 | .226 / .573 / .688 |
| Initial virial pressure | −.1835 | −.2387 |

Density statistics are at parcels including self, not the volume
average (fixed .46). The short self term alone is .3167 vs .1622.
Matched U gives similar launch kinetic energies despite the large
change in background energy and stability. The coarse rest
stayed quiet; fine rest first crossed the 1% kinetic-plus-loss
falsifier at 27.46875, peaked at **4.332%** by 29.21875, and made no
vacuum. The first fine unit ball precedes that threshold, but the
late formation cannot be attributed to the release alone under the
frozen rule. Neither launch passed the kinetic settling condition.

**Why the rest control matters.** A [post-screen lattice check](shatter/srvoid3_modes.py)
finds a transverse instability even in continuous time. For FCC
y-displacement ∝exp(ikx), ±y neighbor symmetry cancels first-order
density change and hence Maxwell forcing. With `g=(.5+ln R)/R²+A/2`,
the squared frequency is the neighbor sum
`Σ m(2g ∂yy W_.8 − A ∂yy W_1)(1−cos(kΔx))`.
For k=2πj/12 through axial Nyquist, the coarse minimum is +.12349,
but the fine minimum is **−1.94116** at j=15. The fine lattice can
amplify tiny perturbations without an imposed defect. This is not
proof of stability in other directions on the coarse grid.

Changing dimension also changes radial spreading, the surface cost,
the amount of free volume, the lattice and kernel quadrature. In
particular even a sphere filling the full nominal relaxed volume
deficit `12³(1−.46/b)` would have diameter about 9.27, above the
fixed compactness limit. The 2D result alone cannot isolate these effects.

## Reproduce

Copy the `srvoid3*` C++ and Python sources and [run driver](shatter/srvoid3_run)
to isolated scratch on tosh. Use GCC 16.2.1 and the `amtflow-cavity`
Python environment. At most three single-thread jobs; address space
caps 300,000 KiB per solver, 800,000 per scorer. Commands below are serial.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
nice -n 15 g++ -std=c++17 -O3 -march=native -fno-math-errno -ffp-contract=off srvoid3.cpp -o sim
nice -n 15 g++ -std=c++17 -O3 -ffp-contract=off -shared -fPIC srvoid3_near.cpp -o near.so
nice -n 15 python srvoid3_score.py check
for n in 16 20; do
    for mode in 1 0; do bash srvoid3_run "$n" 32 "$mode" 0 24; done
done
bash srvoid3_run 16 64 1 0 24
for n in 16 20; do
    for mode in 1 0; do bash srvoid3_run "$n" 32 "$mode" 24 48; done
done
nice -n 15 python srvoid3_collect.py
nice -n 15 python srvoid3_ball.py
nice -n 15 python srvoid3_modes.py
```

[Solver](shatter/srvoid3.cpp) saves staggered restart data and last
full state. [Detector](shatter/srvoid3_score.py) with [raster and lift](shatter/srvoid3_near.cpp)
uses all 96³ voxels. Its synthetic checks include a ball straddling
all seams, possible-only diagonal escape, actual winding and independent
periodic nearest-neighbor queries. [Compressed results](shatter/srvoid3.json.gz)
use `n-rate-launch`; initial/final are step, K, relaxed, memory, loss,
three momentum components, virial, maximum endpoint/drift/tangential/|z|
speeds, short then wide min/mean/max. Per-frame `outerSpan` and
`witnessSpan` count voxels in winding and over-wide nonwinding components
respectively. [Ball records](shatter/srvoid3_ball.json) and
[full-volume masks](shatter/srvoid3_masks.npz) cover peak and final
frames; unpack each with `np.unpackbits(mask).reshape(96,96,96)` in xyz.
