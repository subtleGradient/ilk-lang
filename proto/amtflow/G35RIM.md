# G35 rim audit: the angular motion does not balance the inward force

2026-12-12, development diagnostics on the [G35 half-speed release](G35-RESULTS.md).
[Numerical receipt](shatter/g35rim.json) · [analysis](shatter/g35rim.py) ·
[instrument checks](shatter/g35rim_collect.py). Same proposed finite-range
material, P=.16, U=.45, S=0 or +.20 and a coarse reversal. No forcing.
Only observations **before** the first full-step speed ≥c enter physical
diagnostics. This is a matched replay, not an independent discovery sample.

**The old spin reading does not establish a generated vortex.** Relative
to shear alone, angular motion is weaker. At peak empty area, even counting
all tangential motion as radial support gives just **1.8% / 4.9%** of the
inward term (96² / 128²). The first speed hit is associated with closing
inflow, but membership of the exposed rim is not resolution robust.

## Shear versus circulation

Mean over each positive-shear arm's qualified, speed-safe samples. The
96² window is 4.75–9.5; 128² is 4.25–9.25. The refined no-shear
window was 4.25–9.125, only one sample shorter. Neither comparison
reaches G35's half-unit extension threshold.

| Quantity | 96² | 128² |
|---|---:|---:|
| Original annular mean tangential velocity | +.08893 | +.09412 |
| Shear-only flow at those same positions | +.14763 | +.14815 |
| Difference | −.05870 | −.05403 |
| Difference using the same parcel IDs instead | −.01204 | −.00787 |
| Actual boundary circulation Γ | −.0760 | +.6112 |
| Shear-only Γ on the identical curve | +1.2140 | +1.2798 |

The original detector uses a two-unit particle annulus about the
largest sampled empty disk. For each frame subtract the translational
velocity of the tracked rim cohort defined below, **not** a finite
difference of the jumping peak location. Its centre is stationary at
(16,16) by inversion symmetry to numerical precision. Thus frame
subtraction barely changes the annular values. Compare both the
undisturbed control mass-flux velocity ΣWv/ΣW on the actual positions
and the velocities carried by the same labels in that control. The
control is filled; no division in vacuum. The two differences answer
different questions because the release transports labels across a
velocity gradient. Neither indicates positive enhancement.

For Γ, reconstruct the **actual support edge**. Find all owners of
potentially exposed unit disks using the half-pixel diagonal bound,
subtract angular intervals covered by their neighbours and stitch
surviving circular arcs by ordered owner pairs. Traverse counterclockwise
about the void. Each open arc has one owner's limiting velocity, so
Γ=Σ vᵢ·Δxᵢ and dA/dt=Σ(vₓᵢ Δyᵢ−vᵧᵢ Δxᵢ) exactly for this geometry.
Constant frame translation cancels. Integrate the shear-only control
on the same arcs by 12-point Gauss quadrature per arc. The peak-area
flux check against symmetric geometry displacements at h=10⁻⁴ agreed
within 5×10⁻⁹. Only frames with one qualified witness and one boundary
loop were used; no qualified frames were lost to that second test.
Γ has units of velocity times length, not velocity. Its sign fails
to converge; the **deficit** versus background has the same sign.

As a separate check, freeze the ordered arc-owner labels at sampled
maximum area and compute the trapezoidal polygon circulation
½Σ vᵢ·(xᵢ₊₁−xᵢ₋₁) as these labels move. Subtract that same label
polygon's circulation in the release-only and shear-only runs. This
interaction residual is zero at launch by linear superposition. At
peak area it is +.0418 / −.2070; time means −.0489 / −.4101.
At 96² reversing shear reverses the angular diagnostics, including the
residual. A polygon of parcel centres can fold and is not the surface;
neither subtraction is a Kelvin theorem or a conserved circulation.
There is no robust evidence here of *additional co-rotating* circulation.

## Why it contracts

Use the unique owners exposing arcs at sampled maximum area (46 / 64
for positive shear). Keep these labels fixed. Subtract their centre
of mass position, velocity and acceleration from each parcel's. For
distance r to that moving centre, radial unit vector e and relative
tangential speed vθ, the exact kinematic identity is

    mean(r)″ = mean[e·(a−a_cm)] + mean[vθ²/r].

Here a is the actual discrete force per mass from the [solver](shatter/cohere2.c):
Σⱼ 20m(7/π)(1−rᵢⱼ)³(gᵢ+gⱼ)(xᵢ−xⱼ) inside unit range,
g=(½+ln ρ)/ρ². This includes compression and cohesion. No far-field
pressure integral, irrotational assumption, or local Euler law at the
empty boundary. The balance is for material radii, not the second
derivative of an equivalent circular hole radius.

| At peak | t | area | force term | tangential term | mean radial acceleration |
|---|---:|---:|---:|---:|---:|
| 96² rest background | 7.25 | 7.839 | −.3130 | .00229 | −.3107 |
| 96² shear | 7.25 | 8.369 | −.2375 | .00425 | −.2332 |
| 128² rest background | 6.375 | 9.666 | −.1091 | .00535 | −.1038 |
| 128² shear | 6.375 | 9.417 | −.1315 | .00644 | −.1251 |

Even the unsheared case has a positive quadratic term: deformation
counts, not just rotation. In shear, 83% / 81% of owners accelerate
inward in the radial force projection. A hypothetical uniform |vθ| at
the **same positions and forces** would need .776 / .579 to balance
the mean, from √(−mean force / mean(1/r)). These are instantaneous
diagnostics, not launch prescriptions or sufficient stability conditions.

Integrate the two terms for one time unit after peak (trapezoids at
1/8). In shear the predicted Δmean radial speed is −.2678 / −.06891,
observed −.2692 / −.06862. True empty area fell to 5.921 / 7.787.
Owners can cease to border the gap; `still_exposed` records that
turnover. Neither the acceleration magnitude nor the effect of shear
on it has converged, but both resolutions show the same imbalance.

## Where c was reached

Use first-hit IDs only to identify the parcels, and evaluate their
exposure and velocities at the **preceding** safe step. No claim about
the unsampled instant of crossing or any subsequent evolution.

* **Shear, 96²:** first hit t=9.765625. At 9.75 the two IDs each owned
  an exposed arc of length .462. Mean velocity normal to each arc,
  positive out of the void, was −.910. Area .828, dA/dt −3.443.
  These were closing rim parcels.
* **Shear, 128²:** first hit t=9.64583. At 9.63542 area was 1.151,
  dA/dt −1.893. Both IDs were moving toward the gap but had **zero**
  exposed arc. Nearest possible vacuum was ≥1.0995 from their centres,
  beyond unit support. A strict rim-hit interpretation fails refinement.
* **No shear:** first hit t=10.65625 at both resolutions. Already at
  the preceding full step the upper bounds on nearest-centre distance
  everywhere were .856 / .977 or less, so no rim remained.

## One recommendation

The most promising configuration to test next is a **compact, nearly
circular release in a broad co-rotating sheath with little radial
inflow**. Seek it from a grazing pair of finite offset streams carrying
the same sense of angular momentum about their common centre, rather
than increasing the straight shear. This is a hypothesis, not a stable
solution. The criterion to pursue is sustained material radial balance
with circulation above the matched background and no speed hit; the
annular sign alone would have selected this failed case.

## Replay

Copy `shatter/{cohere2.c,cohere2.py,o3kh.py,g35_build.py,g35.json,g35rim*.py}`
to a fresh directory on cake. Same toolchain as [G35](G35-RESULTS.md).
Run under `nice -n 15 bash`:

```bash
set -e
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1
python3 g35rim_build.py > rim.c
clang -O3 -std=c99 -Wall -Wextra -ffp-contract=off rim.c -lm -o rim
for n in 96 128; do
  for i in 4 5 6 7; do
    if (( n == 128 && i == 6 )); then continue; fi
    ./rim "$n" "$i" "$n-$i.hit" > "$n-$i.bin" 2> "$n-$i.log"
  done
  for i in 4 5 6; do
    if (( n == 128 && i == 6 )); then continue; fi
    python3 g35rim.py "$n" "$i" > "$n-$i.json"
  done
done
python3 g35rim_collect.py > replay.json
```

Cases 4 release only, 5 positive, 6 negative, 7 shear only (reflect
in y for the negative control). The [collector](shatter/g35rim_collect.py)
checks coarse first hits, sample times and annular spin against the
saved receipt, closed contours and independent area slopes. Output
hashes cover only the streamed safe frames, not the hit file.
