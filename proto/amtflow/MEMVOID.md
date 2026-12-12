# MEMVOID — can a local passive memory leave an enclosed gap?

2026-12-12 · [Work order](../../.tasks/task-memvoid.md) ·
[First freeze](MEMVOID-FREEZE.md) `d9e5b5e` ·
[Subsonic freeze](MEMVOID-LOW.md) `66a3092` ·
[Pair freeze](MEMVOID-PAIR.md) `d9d41e4`

**Yes for a bounded empty region; no for a settled medium.** Under
imposed dilation the radial release produced an enclosed support gap
for over 100 time units on both grids and after translation. Its late
area was bounded, but the sheet remained kinetically active. The
no-memory case did it too. This is evidence for finite-range cohesion
and prestress, not a demonstration that Maxwell relaxation is required.

## What changed and what it costs

This is **PROPOSED**. The split keeps the uniform continuum pressure,
but changes the stress of gradients and the finite parcel lattice.
Unlike [DILATE2](DILATE2.md), it also uses a staggered lattice, smaller
box and a smaller density range for the short interaction. The box
sets the available free area. No conclusion about a solitary self-bound
structure follows even from a persistent hole. The launch is entirely
kinematic in a uniform sheet. The single radial release is not evidence
for a collision. The two elliptical packets have disjoint initial supports.

For the [frozen energy](MEMVOID-FREEZE.md), the derivatives used in
the [solver](shatter/memvoid.c) are

    gᵢ = (.5+ln Rᵢ)/Rᵢ² + A/2 + B(ln Rᵢ−zᵢ)/Rᵢ
    aᵢⱼ = −m[(gᵢ+gⱼ)∇W_.8 − A∇W_1].

Each pair impulse is central and antisymmetric; the gradient formula
uses the vector difference directly even at zero separation. The
material memory remains on each parcel. With positions fixed, its
deviation from ln R decays by exp(−dt/2) in each half-step. Consecutive
endpoint kicks therefore differ only by a known exponential in their
memory terms. The code evaluates both from the same neighbor list,
recording the intervening full-step state. The energy check sums
kinetic, relaxed, stored Maxwell and accumulated lost energy. Pressure
is the configurational virial (no launch kinetic contribution). The
cohesive energy includes self densities. No wall algorithm, deleted
parcel, floor or velocity drag.

## First screens

At 36×42 through t=48, each entry is maximum nearest-center distance /
longest qualified duration. A unit empty radius requires distance ≥2;
it also needs the area and torus enclosure tests.

| Density | Pair .55 | Pair 1.05 | Radial .55 | Radial 1.05 |
|---|---:|---:|---:|---:|
| .46 | 2.068 / 2 | 1.801 / — | 2.692 / 15.5 | 1.685 / — |
| .50 | 2.373 / 11 | 1.382 / — | 2.370 / 10 | 1.136 / — |

Neither rest screen moved appreciably (conversion below 7×10⁻²⁷).
No launch passed the terminal 16-unit screen. The best by duration,
radial .46/.55, began with 6.993 kinetic and 5.132 potential and
lost .728 to relaxation by 48. Its late kinetic peak still reached
61.4% of the initial total.

## Longer observation of the radial .46/.55 release

All four tensile launches passed the **geometric** gates over [96,144].
None passed the ≤10% late kinetic gate. Each row gives the last track,
mean witness area, max/min, change of final versus first eight samples,
minimum empty radius, peak kinetic fraction and accumulated memory loss.

| Run | Track through 144 | Area | Ratio | Change | Radius | K/E₀ | Loss |
|---|---:|---:|---:|---:|---:|---:|---:|
| 36×42 | from 32.5 | 10.444 | 1.269 | +4.4% | 1.322 | .554 | 1.761 |
| Shifted | from 19 | 10.539 | 1.412 | −3.2% | 1.373 | .561 | 1.749 |
| 48×56 | from 37.5 | 10.236 | 1.264 | −8.9% | 1.403 | .666 | 1.450 |
| No memory | from 18.5 | 9.237 | 1.294 | −10.5% | 1.261 | .635 | 0 |

Band spin changed sign with magnitude below .043. Only the shifted
track qualified continuously from its first detection. The b-density
control had initial virial +.00105, peak d=1.353 and no qualified
gap. Both matched rest runs stayed quiet, with kinetic plus loss below
6×10⁻²⁷ of initial energy. Initial virials −.2631 and −.2735 confirm
tension. Thus the new split supports a geometrically persistent pocket
under dilation **without requiring memory**. Nor is a persistent shape
the same as an equilibrated medium: the scalar compression memory cannot
directly relax velocity fluctuations that leave local R unchanged.

## Lower-speed block

At U=.12/.20/.30 radial, longest qualified durations were 4.5/2/15
for .46 and none/9.5/11.5 for .50. Paired U=.20/.30 gave one
isolated qualifying frame / 6.5 time units at .46 and none / 4 at
.50. Thus none triggered the conditional 384-unit campaign. A larger
clearance alone did not help: .46/.12 radial reached d=4.141, but
at that instant the empty disk alone spans more than half the box,
outside the frozen enclosure bound.

## Separated packets

The [final comparison](MEMVOID-PAIR.md) extends the original .50/.55
pair independently of the lower-speed block. At 48×56 an enclosed
gap qualified from t=76 to 144. Its late mean area was 7.012 with
max/min 1.495 and minimum disk radius 1.172. Mean area **decreased
15.41%**, just outside the frozen 15% bound. The late kinetic peak
was 59.1% of the initial total. The refined pair therefore fails
both the drift and settling tests.

At 36×42 the original and translated pairs held qualifying tracks
for the final 76 and 119.5 units, but area drifted +45.0% and +29.7%.
The no-memory pair held 90.5, with max/min 1.536. Either packet alone
also left a long enclosure (57.5 and 74 units), though with area ratios
2.498 and 2.174. The b-density pair had no empty pixel. Thus neither
collision necessity nor stable pair geometry survived the controls.

Across all 36 trajectories (including extended screen recipes), all
energy and momentum books passed. Worst sampled relative energy
residual including relaxation was .000405; maximum absolute momentum
change 2.17×10⁻¹³. Neither matched rest grid at either tensile density
developed vacuum or converted more than 1.36×10⁻²⁶ of initial energy.
This checks spontaneous breakup over the observation period, not
stability to arbitrary perturbations.

## Reproduction

Use a new tosh scratch directory, copy the `memvoid` source and
scripts from [shatter](shatter/), and extract the original detector
from repo root with `git show bccdd8e:proto/amtflow/shatter/cohere2.py > "$scratch/cohere2.py"`.
The [scorer](shatter/memvoid_score.py) resizes its periodic grid only.
In scratch, with the `amtflow-cavity` Python environment on PATH:

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
nice -n 15 gcc -std=c99 -O3 -ffp-contract=off -Wall -Wextra memvoid.c -lm -o memvoid
for rho in .46 .50; do nice -n 15 bash memvoid_run "$rho"; done
nice -n 15 python memvoid_score.py *-48
for lane in a b; do nice -n 15 bash memvoid_long "$lane"; done
for rho in .46 .50; do nice -n 15 bash memvoid_low "$rho"; done
for lane in c d; do nice -n 15 bash memvoid_long "$lane"; done
nice -n 15 python memvoid_collect.py
```

[Receipts](shatter/memvoid.jsonl.gz) use names
`Nx-mode-density-U-shift-memory-end`. Modes 0/1/2/3/4 are rest,
left, right, both, radial. `initial` and `final` list time, kinetic,
relaxed, memory, loss, momentum x/y and pressure. Tracks list time,
witness area, signed spin, empty radius and peak x/y. `area` is zero
if no terminal area pass; `lateK` is the maximum terminal kinetic
fraction. `sha256` covers the raw sampled x,y,u,v,z arrays. Timings
and continuity refer to half-unit sampling only. The [collector](shatter/memvoid_collect.py)
also reports diagnostic mean kinetic energies and loss increments
in consecutive 24-unit bins, plus late peak-position spans (not
material trajectories). [Final states](shatter/memvoid_final.npz)
are x,y,u,v,z at 144, arrays `radial0`–`radial3` and `pair0`–`pair3`
in order original, shifted, refined, no memory.
