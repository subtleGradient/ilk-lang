# D6 · reconstructing a gap from unpaired triangles

**Scoped pass.** Both triangulations recovered all 96 supported histories
without filler cells or vertex correspondence. In eight penetrating cases
every original vertex stayed nonpenetrating throughout the tick. The negative
gap was at an intersection of two projected edges. More temporal samples at
those vertices would never find it.

This is an exact geometric calculation on manufactured inputs. It replaces
the supplied completion in [D5](DETECT3-D5.md) **for a narrower motion
class**: two continuous height graphs over the same convex polygon, fixed
projected vertices, quadratic rational heights, sealed rim. It does not
accept the general moving MEET projection or derive an impact law.

## What information enters

The [reader](shatter/detect3_d6.py) gets a shuffled collection of oriented
triangles with three quadratic Bernstein controls per corner, plus the path
contract. No side IDs, shared indexing, rim list, anchors, pairing, topology
events or empty cells enter. The nominated projection is `xy`. The local
domain contract says these are the complete facing surfaces, material lies
below the lower and above the upper sheet, and no third body enters. Otherwise
two patches alone cannot exclude an unseen obstruction.

1. Projected orientation separates lower from upper. Reject moving or
   degenerate projections. Per sheet require consistent heights at repeated
   projected vertices, opposite internal edges, a single convex supporting
   rim and no repeated directed edge. The oriented boundary winds once
   inside; positive projected triangles therefore cover once. Require equal
   areas of both domains and their intersection. Triangulations need not
   agree, even on rim subdivisions.
2. Clip each lower triangle by each upper triangle using rational half-plane
   intersections. In each resulting convex polygon interpolate both heights
   barycentrically. Their difference `g` is spatially affine there. Require
   zero gap along the rim. The volume is the integral of `g`: triangulate
   each polygon and sum area times mean corner gap, separately for each time
   control. This gives the entire quadratic volume, not a sampled estimate.
3. The minimum over each polygon occurs at a vertex, including new edge
   crossings. For each vertex minimize its quadratic over the closed tick:
   endpoints and any interior convex minimum suffice. A negative value
   returns the point, time and exact signed gap and stops lineage. For
   nonnegative quadratics these candidates contain all isolated zeros;
   identically zero corners remain blocked. No discriminant tolerance or
   time stepping is needed. Barycentric support identifies the two features.
4. Over `g>0`, moving to the mid-height retracts each open fiber onto the
   projected region. In a convex overlay cell the positive subset is convex,
   and every open shared edge has a positive endpoint. Connect positive
   vertices in each cell. This gives exactly the connected empty regions.
   Zero gap alone never connects two lobes. Positive vertices at an event
   persist on both incident intervals, and every open point can reach such
   a vertex in its polygon. Thus the fixed overlay provides incidence tokens
   to the [D4 reducer](shatter/detect3_d4.py). This proves open-path
   continuity without a speed bound, not persistence of specific material.

## Frozen checks · tosh, 2026-12-12

[Freeze](DETECT3-D6-FREEZE.md) `ea05084` supplied the seed. The
[scorer](shatter/detect3_d6_check.py) constructed separate triangulations,
varied heights, contact points, times and face order, and integrated the
two original sheets independently for the volume oracle. The second setting
subdivides only the lower triangles at their centroids, preserving geometry.
Counts are paired, not independent holdout draws.

| Setting | Supported / attempted valid | Endpoint regions | Continue / separate / ambiguous | Timed events | Exact volumes | Penetration witnesses | Required abstentions |
|---|---:|---:|---:|---:|---:|---:|---:|
| Original | 96/96 | 240 | 64 / 24 / 72 | 64 | 96/96 | 16/16 | 48/48 |
| One side subdivided | 96/96 | 240 | 64 / 24 / 72 | 64 | 96/96 | 16/16 | 48/48 |

* No erroneous links, extra or missed events, or unsupported abstentions on
  valid inputs. Eight vertex–face touches (both orders) and eight edge–edge
  touches had exact times and locations without splitting the region.
  Feature labels were required before subdivision only. A whole dividing
  cut did split and immediately rejoin; its positive endpoint chord had the
  same sampled ends and continued. Complete collapse separated identities.
* All 24 positive near misses per setting stayed open. Perturbations were
  `±2⁻²⁰` or `±2⁻⁹⁰` at prescribed minima. All eight edge-crossing penetrations
  escaped the input-vertex-only check even after subdivision. A negative
  witness is not a physical continuation through penetration.
* Each setting censored 16 missing-motion cases and eight each of opened
  rim, incomplete sheet, collapsed projection and moving projection. No
  false penetration claims on these controls. This is coverage of the
  listed defects, not proof of completeness of an unknown surface export.

Implementation `766de9d`, exit 0. [Receipts](shatter/detect3_d6.jsonl)
SHA-256 `5210f265bdefb91f54a9fd4152524deac2030e7fd5af08c954f25bceb4655497`.

```sh
tools/ilk-remote --lane amt-d6 --no-merge tosh -- nice -n 15 env \
  OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1 \
  ilk-python -B proto/amtflow/shatter/detect3_d6_check.py
```

## Information bound and pivot

Exact computation cannot recover lost input precision. For example, take
the upper tip at `(4,3)` above the test plane with height controls
`(5/4, 5/4+1, 5/4+4)` and add gap controls `(1/9, −2/9, 4/9)`.
The gap is `(t−1/3)²`. Adding `+2⁻⁹⁰` or `−2⁻⁹⁰` to all three tip controls
gives a near miss or penetration instead of touch. **All three histories
round to identical binary64 controls.** The unperturbed tip controls are
nondyadic rationals with denominator dividing 36 in `[1,8)`. Rounding
boundaries there are multiples of `2⁻⁵³`, so the distance to any such
boundary is at least `2⁻⁵³/36`, greater than either perturbation. Other
inputs agree. This is an analytic example, not an additional scored draw.

For a declared discrete geometry, exact stored numbers can define the
problem. For an underlying trajectory known only up to rounding, require
certified input bounds and abstain when admissible paths disagree. No
threshold can resolve the example. Do not spend another panel on more
fixed-projection fans. The next discriminator is a **moving projected
edge crossing** from a replay with specified motion and uncertainty:
reconstruct changes of overlay and prove incidence across them or censor.
If the path is absent, address the [replay contract](DETECT3-D4.md) first.
The [surface task](../../.tasks/task-shatter-detect.md) remains open.

**Draft for Binyamin, unsent.** A gap can invert between two edges while
every vertex stays clear. We can detect this on exact prescribed paths,
but rounding can erase the distinction between touch and passage. What
would determine the surface trajectory and its continuation at contact?
