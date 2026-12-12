# MEMVOID-CHECK — full-step speeds and enclosure robustness

2026-12-12 · [Freeze](MEMVOID-CHECK-FREEZE.md) `55cef85` ·
[Task](../../.tasks/task-memvoid-check.md) · [Original experiment](MEMVOID.md)

**Do not promote this as a speed-admissible opening.** All ten excited
histories reached c before the first certified empty pixel. The late
enclosure survived each perturbation, but its area grew substantially
in the larger box. These are diagnostics of the finite-range model.

## Speed and identity

Unkicked runs, t=0 through 144. Peak is the maximum across all parcels
and all completed steps. Times in the last three columns are first
certified empty pixel, first qualified enclosure, and beginning of the
uninterrupted track reaching 144.

| L / grid | U | Initial max | First ≥c | Peak (time) | Empty | Qualified | Final track |
|---|---:|---:|---:|---:|---:|---:|---:|
| 12 / 36×42 | .55 | 1.19368 | 0 | 3.613 (4.25) | 3.375 | 20.5 | 32.5 |
| 12 / 48×56 | .55 | 1.19370 | 0 | 3.272 (2.417) | 5.75 | 32.875 | 37.5 |
| 12 / 36×42 shifted | .55 | 1.19369 | 0 | 3.592 (4.188) | 4.125 | 18.375 | 19.5 |
| 12 / 36×42 | .30 | .65110 | 2.04167 | 2.012 (4.417) | 5 | 21.75 | 32.625 |
| 12 / 48×56 | .30 | .65111 | 2.48611 | 2.149 (26.847) | 5.375 | 8 | 30.875 |
| 16 / 48×56 | .55 | 1.19368 | 0 | 3.611 (4.25) | 3.375 | 15.375 | 59 |

At .30 the first failing steps were 98/48 and 179/72. Every
unperturbed excited run also had at least one parcel above c when
its final track began. This is a global speed check, not evidence that
the fastest parcel formed the wall. No excited run kept a qualified
track continuously from its first detection. In particular the
shifted result that looked continuous from 19 at half-unit cadence
missed at 19.125 and 19.375. Its last track spans 124.5 units.
All five available half-unit reference hashes matched exactly.

## Signed perturbations at 96

The independent branches apply the [frozen transverse sinusoid](MEMVOID-CHECK-FREEZE.md)
to the same pre-kick state at each resolution. The original terminal
tracks continued through the impulses to 144. IoU is the smallest
consecutive intersection/union of the qualified witness pixels over
[96,144]; drift compares the first and last 32 area samples.

| Grid | Sign | Work | Late mean area | Max/min | Drift | Min IoU |
|---|---|---:|---:|---:|---:|---:|
| 36×42 | 0 | 0 | 10.428 | 1.298 | +4.14% | .941 |
| | − | +.002651 | 10.656 | 1.287 | +1.49% | .943 |
| | + | +.000733 | 10.756 | 1.260 | +3.13% | .948 |
| 48×56 | 0 | 0 | 10.226 | 1.271 | −8.00% | .942 |
| | − | −.001146 | 10.208 | 1.211 | −5.41% | .941 |
| | + | +.004399 | 10.012 | 1.286 | −5.67% | .941 |

Both signs passed the geometric gates. Work can have either sign due
to the velocity cross term. No settling pass: peak late kinetic energy
was 55.9–67.3% of initial energy in these six runs. Across all eleven
histories worst work-corrected relative energy residual was .000515,
maximum impulse-corrected momentum residual 4.07×10⁻¹³.

## Box dependence

Holding physical spacing, launch radius, clock and density fixed, L=16
gave a terminal enclosure for 85 units. Its mean area was 28.596,
max/min 1.162, drift −2.46%, minimum empty radius 2.443. The matched
rest sheet had no witness and kinetic plus loss below 6×10⁻²⁷ of
initial energy. The mean enclosed area grew **2.74×**, closer to
free-area scaling (1.78×) than a fixed hole (1×), but larger than
either prediction. Mean total certified empty area grew from 10.429
to 28.596, or 7.24% to 11.17% of the box. Even counting *all possible*
empty pixels at L=12 gives only 12.904 mean area. The increase cannot
be explained by the witness margin alone. Two box sizes at one density
support strong box dependence, not a universal area law or self-binding.

## Interpretation

Speeds are absolute parcel speeds in the initial sheet frame, c=1.
U scales the velocity potential, not the maximum speed: at normalized
radius x the launch speed is `2Ux exp(−x²/(1−x²))/(1−x²)²` inside
the packet. The frozen threshold is a diagnostic, not a singularity of
these proposed equations. We do not clip velocities or treat a later
gap in the unrestricted ODE as speed-admissible.

First witness means an entire empty 1/8 cell, not a stable void. First
qualification additionally requires an enclosed component with witness
area ≥π and an empty disk of radius ≥1. A terminal track links back
through consecutive unique overlaps at 1/8 time spacing. A miss, split
or merge resets identity. The area ratio and drift use only the final
48 time units. This tests identity of connected vacuum, not the same
parcels at the boundary or continuity between observations.

## Reproduction and replay

In a new tosh scratch directory, copy the four `memvoid_check` scripts
from [shatter](shatter/). Extract the inputs from the repo:

```sh
git archive 818c81a proto/amtflow/shatter/memvoid.c proto/amtflow/shatter/memvoid.jsonl.gz | tar -xf - -C "$scratch" --strip-components=3
git show bccdd8e:proto/amtflow/shatter/cohere2.py > "$scratch/cohere2.py"
```

In scratch with `amtflow-cavity` Python on PATH, GCC 16.2.1, nice 15,
at most two workers:

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
nice -n 15 python memvoid_check_build.py
for L in 12 16; do
    nice -n 15 gcc -std=c99 -O3 -ffp-contract=off -DBOX=$L memvoid_check.c -lm -o mv$L
done
for lane in a b; do nice -n 15 bash memvoid_check_run "$lane"; done
nice -n 15 python memvoid_check.py 12-36-* 16-48-*
nice -n 15 python memvoid_check.py 12-48-*
nice -n 15 python memvoid_check.py collect
```

The [instrumenter](shatter/memvoid_check_build.py) changes sampling,
box/centering and impulse handling, preserving the force and integration
scheme. The two signs restart from the same saved state just before
the incoming half-kick at 96. The [scorer](shatter/memvoid_check.py)
checks byte-identical full-step pre-impulse states and unchanged
positions, transverse components and memory immediately after. It
checks work against the actual kinetic jump, includes impulse in the
momentum balance and uses the unperturbed prefix before 96.

[Receipts](shatter/memvoid_check.json) are labeled L-Nx-mode-U-shift/branch,
where mode 4 is radial, 0 rest. Speed records are `[t,max,id,x,y]`
with zero-based parcel id. The [compressed replay](shatter/memvoid_check_replay.npz)
selects the shifted .55 run by longest geometric pass (none passed
speed). It stores bit-packed witness and possible masks every ⅛ (x first), exact
track records, full-step maxima, counts and argmax, and binary64
`x,y,u,v,z` checkpoints every 3 units. Run
`python memvoid_check_replay.py 1152 > final.pgm` beside the archive
for the last of 1,153 frames. Black is certified empty, gray possible
only, white occupied. No interpolation or quantized positions are
used for scoring.
