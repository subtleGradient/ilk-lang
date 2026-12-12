# SRVOID — local parcel cohesion with bounded kinetic velocity

2026-12-12 · [Freeze](SRVOID-FREEZE.md) `5cebd18` ·
[Work order](../../.tasks/task-srvoid.md)

**The proposed kinetic law produced a persistent enclosed support gap
with every measured parcel speed below c.** The .30 result survived
refinement, translation and both perturbation signs. The sheet did not
settle, the tangential-speed proxy exceeded v_s, and the area depended
strongly on box size. This is not a self-bound object.

[Watch the fine-grid replay](shatter/srvoid.mp4) ·
[15 numerical histories](shatter/srvoid.json) ·
[Exact detector archive](shatter/srvoid_replay.npz)

## Baselines

The U=.30 release passed the speed, geometry and cross-grid tests.
The weaker .20 launch passed geometry only on the coarse grid.
At U=.30 the initial peak was .6511c, compared with .4341c at U=.20.
Peak speed includes all completed steps and all outgoing drifts.
Times are first empty pixel, first qualified component, and beginning
of the final uninterrupted track through 144. Area and drift use [96,144].

| U | Grid | Peak / c | Empty | Qualified | Final start | Mean area | Drift |
|---|---|---:|---:|---:|---:|---:|---:|
| .30 | 36×42 | .96007 | 5.375 | 14.875 | 52.75 | 13.514 | −1.70% |
| .30 | 48×56 | .94381 | 5.875 | 23.125 | 46 | 13.026 | −0.61% |
| .20 | 36×42 | .95562 | 6 | 8.25 | 74.5 | 14.505 | +7.34% |
| .20 | 48×56 | .94204 | 11.75 | 60.25 | 143.75 | — | — |

At .30 the two late area means differed by 3.6%. Minimum certified
disk radii were 1.614 and 1.732, area max/min 1.360 and 1.183.
The final tracks lasted 91.25 and 98; neither was continuous from
first detection. Initial virial pressures were −.2631 and −.2735.
Neither rest grid made a witness pixel. The .30 late peak kinetic
fractions were .512 and .618: **no kinetic settling**. The lower .20
launch also exceeded the 10% settling bound on both grids.

## Independent challenges

At 96, branch from the unshifted .30 state with opposite signs of
the same zero-mean sinusoidal **canonical** impulse. Each branch uses
the identical pre-kick state on its grid. Fresh shift (.093,.171)
is a separate launch, not a perturbation at 96. Work is the exact
kinetic difference across the impulse. All six challenges passed.

| Grid | Challenge | Work | Final start | Mean area | Max/min | Drift |
|---|---|---:|---:|---:|---:|---:|
| 36×42 | − | −.001651 | 52.75 | 13.442 | 1.267 | −2.39% |
| | + | +.004743 | 52.75 | 13.532 | 1.395 | +1.54% |
| | shift | 0 | 71.125 | 13.499 | 1.344 | −3.89% |
| 48×56 | − | +.004261 | 46 | 13.056 | 1.157 | −1.92% |
| | + | −.001477 | 46 | 13.072 | 1.168 | −.84% |
| | shift | 0 | 20.625 | 12.979 | 1.325 | −5.99% |

No sign broke the terminal track. The smallest late consecutive
intersection/union across the six was .958. The b-density comparison
had virial +.00105 and no certified empty pixel. At L=16 with fixed
physical spacing and launch, the terminal track ran 92.625–144,
minimum disk radius 2.562, area ratio 1.312, drift +10.78%.
Mean late area 31.382 versus 13.514 at L=12 is **2.32×**, exceeding
even box area growth (1.78×). Certified empty fraction rose from
9.38% to 12.26%. Initial kinetic energy was the same (2.7672);
stored potential rose from 5.132 to 9.124. The larger rest sheet
remained quiet. This is a tensile, finite-box result.

Across 15 histories, including shared prefixes, the largest speed
was .972113c (shifted coarse). Worst full-step relative energy residual
including memory loss and external work was .00015410, and maximum
canonical momentum residual 4.07×10⁻¹³. An [independent check](shatter/srvoid_verify.py)
reconstructed initial velocities and checked kinetic energy, canonical
momentum and maximum speed from every emitted frame.

## Separate shear diagnostic

The total speed already exceeds v_s≈.08542c at launch, but the imposed
field is purely radial. We also project each physical velocity onto the
tangent of the minimum-image radius about the fixed launch center.
For .30 the first maximum |v_t|≥v_s occurred at t=1.729 and 2.097,
before certified empty pixels, with run maxima .946c and .926c.
At .20 the first times were 2.604 and 2.528. A small signed wall-band
mean does not rescue this test: the .30 fine late spin ranged only
from −.0040 to +.0172 while individual tangential speeds were large.
Over [96,144], 71.5% and 73.9% of parcel-step samples respectively
exceeded or equaled v_s in absolute tangential speed. No parcel was
exactly at the center in these runs.
The proxy fails. This frame-dependent projection is not a measurement
of the internal Clebsch channel or a proof of its limit. The kinetics
guarantee no separate shear cap.

## Exact scope

**PROPOSED.** This changes the kinetic Hamiltonian, not the force.
With c=1 and q canonical momentum per mass, velocity is
`q/√(1+|q|²)` and kinetic energy per mass is
`|q|²/(√(1+|q|²)+1)`. The latter is the rationalized square-root
difference, valid at zero. The radial launch prescribes physical
velocity exactly as in [MEMVOID-CHECK](MEMVOID-CHECK.md); only at
initialization is it converted to q. The experiment matches starting
velocities, not kinetic energies. No clipping or subsequent velocity
rescaling. The [short and wide kernel potentials](MEMVOID-FREEZE.md)
still generate equal and opposite forces. The scalar memory still
relaxes exactly in each fixed-position half step with its lost energy
recorded. Sum **canonical momenta**, not velocities, for the conserved
momentum book. The imposed perturbations change only qₓ; both physical
velocity components can respond.

This does not turn the model into relativistic AMT. Neighbors still
interact instantaneously over finite range in one fixed periodic
frame. Neither stress propagation nor collective wave speed is bounded
by this change. The nominal time 144 is 12 box lengths at c in L=12.
Geometry uses the [original enclosure and unique overlap test](MEMVOID-CHECK-FREEZE.md)
at ⅛ intervals. An empty pixel witnesses zero reconstructed density;
qualified components additionally need enclosure, area and clearance.
A track can reset without all vacuum disappearing.

## Reproduction

In a new tosh scratch directory copy `srvoid*` code files from
[shatter](shatter/). Extract the pinned force, detector and replay reader
from the repository:

```sh
git archive c0f721e proto/amtflow/shatter/memvoid.c proto/amtflow/shatter/memvoid_check_build.py proto/amtflow/shatter/memvoid_check.py proto/amtflow/shatter/memvoid_check_replay.py | tar -xf - -C "$scratch" --strip-components=3
git show bccdd8e:proto/amtflow/shatter/cohere2.py > "$scratch/cohere2.py"
```

In scratch, using the `amtflow-cavity` Python environment, GCC 16.2.1,
nice 15, at most two single-thread lanes:

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
nice -n 15 python srvoid_build.py
for L in 12 16; do
    nice -n 15 gcc -std=c99 -O3 -ffp-contract=off -Wall -Wextra -DBOX=$L srvoid.c -lm -o sr$L
done
for n in 36 48; do
    nice -n 15 bash srvoid_run screen "$n"
    nice -n 15 python srvoid_score.py 12-"$n"-*
done
nice -n 15 python srvoid_collect.py
for n in 36 48; do
    nice -n 15 bash srvoid_run test "$n" .30
    nice -n 15 python srvoid_score.py 12-"$n"-4-.30-*
done
nice -n 15 bash srvoid_run box 48 .30
nice -n 15 python srvoid_score.py b/12-* 16-*
nice -n 15 python srvoid_collect.py
nice -n 15 python srvoid_verify.py
nice -n 15 python srvoid_movie.py
```

The [builder](shatter/srvoid_build.py) retains the original force,
clock, half-relaxations and branch checkpoint. The [step](shatter/srvoid_step.inc)
and [kinetic functions](shatter/srvoid.h) store q internally but emit
physical velocities. The [scorer](shatter/srvoid_score.py) replaces
the old unchanged-vᵧ assertion with a check of the intended canonical
impulse reconstructed from velocity. [Collection](shatter/srvoid_collect.py)
checks the rest and cross-grid gates. Names give L-Nx-mode-U-shift/branch;
mode 4 is radial and 0 rest. `b/` denotes zero-pressure-density input.

The [compressed archive](shatter/srvoid_replay.npz) preserves the
fine .30 baseline's 1,153 bit-packed witness and possible masks,
track records, full-step and drift speed maxima, shear diagnostics
and binary64 x,y,vₓ,vᵧ,z every 3 time units. The
[movie renderer](shatter/srvoid_movie.py) reads that archive with
NumPy and FFmpeg (libass, libx264). The [movie](shatter/srvoid.mp4)
shows one mask per frame, no interpolated geometry. Track numbers
are one-based; the area graph includes every certified empty pixel,
not only those in qualified tracks, and scales to its own maximum.
The speed graph runs from 0 to c and samples the instantaneous maximum
at detector times. The archive, not the video codec, retains exact masks.
