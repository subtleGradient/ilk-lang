# D4 · what does a replay certify between frames?

**One enclosed opening throughout 31 discrete drifts, conditional on a specified
path.** For the selected [MEET control](RECORD3.md), a tetrahedral completion
certifies that the opening exists for every time after step 249 through step
280 when each regenerated drift is represented by its endpoint chord. This
uses the actual moving material mesh, not a sampled clearance field. The
convention is **OURS**, not a physical trajectory guarantee. The
[causality failure](MEET-CAUSAL.md) and [mesh failure](MEET-MESH-RESULTS.md)
stand. There is no natural survival claim.

## What was and was not in the record

The [reader](shatter/detect3_d4_check.py) regenerated both existing controls,
wrote temporary RECORD3 epochs and read them losslessly. Both recipe digests
match the published tosh receipts. The [MEET driver](shatter/meet.py) saves
the tied geometry at step 249 before releasing a fan of three triangles.
Relaxation and kicks do not move coordinates; the drift updates positions
once. The one-drift run supplies step 250 and heat. The
[restart](shatter/record3_check.py) supplies all 30 later drift ends. All
eight overlapping follow samples (252, 256, …, 280) matched exactly.

The discrete update fixes rounded endpoints. D4 chooses the straight line
between consecutive **full-step** endpoints as the geometry of that update;
it does not promote the rounded result to an exact unrounded integration or
join sparse archive samples. Birth at step 249 (`.06225`) denotes the left
boundary of an open interval: there is no positive gap at the instant of
release. Step 280 (`.070`) is right-censored.

**Counterexample with the other actual recipe.** The prescribed octahedron
sets positions at ticks; the velocity is test payload, not their derivative.
On ticks 1–2 multiply the open central-corner displacements by a piecewise
linear height through quarter-tick values
`(0, 1/4, 1/2, 3/4, 1)` or `(0, 1/2, 0, 1/2, 1)`. Keep all other inputs
unchanged. Each tetrahedron stays in its octant with volume fraction
`1−h/2` of its initial volume. At positive height the center lies in an open
empty neighbourhood; at zero the whole octahedron is filled. All five saved
state hashes agree between paths, yet the second closes again at 1½. Thus
even a bit-exact replay of this control cannot decide within-tick lineage.
The reader reports unknown. This argument does not override an explicitly
specified path.

## Exact certificate on the moving mesh

1. Rebuild groups from the released mesh, check all tied coordinates and
   pinned exterior vertices at every drift end. Recognize a single doubled
   vertex and triangular rim by incidence. Insert three **measurement-only**
   tetrahedra, each spanning both copies of the vertex and a rim edge. Orient
   them to cancel the exposed material faces. Require every interior triangle
   twice with opposite orientations and the original exterior chain exactly.
   The cube generator supplies the initial oriented boundary.
2. For affine edges `a,b,c`, the determinant is cubic. In Bernstein form,
   control `k` for volume is the mean determinant over choices of `k` final
   edges and `3−k` initial edges, divided by six. Evaluate with exact integers
   after dyadic conversion, accounting separately for the two scales.
   Positive controls bound the whole interval because the basis is nonnegative
   and sums to one. An inconclusive control stops certification, not necessarily
   motion. A half-turn test has positive determinants at both endpoints and
   collapses at the midpoint; it was vetoed, as were a missing drift, unknown
   path and changed seam list.
3. The oriented boundary implies coverage multiplicity one inside the cube
   and zero outside: away from faces, count intersections along a generic ray;
   internal contributions cancel and only the cube boundary remains. Positive
   orientations prevent overlaps from cancelling. The closed union covers
   the cube by density. The three filler interiors communicate across shared
   triangles (locally both sides filled, leaving no room for a material
   tetrahedron). All exposed filler faces meet closed material. Thus the
   complement is a single enclosed region. An interior filler barycenter
   supplies a continuous witness; no particle identity or propagation speed
   follows.

| Per-cell bound, volume in `(c t_r)³` | Minimum control, rounded for display |
|---|---:|
| 4,224 material cells, all 31 drifts | 6.48312315216 × 10⁻⁵ |
| Three fillers, first drift, controls 1–3 | 1.55261193944 × 10⁻⁹ |
| Three fillers, subsequent 30 drifts | 4.66115057970 × 10⁻⁹ |

The first filler controls at index 0 vanish exactly. For normalized first
drift time `s`, each filler volume is at least the exact second-row minimum
times `1−(1−s)³`. The [receipts](shatter/detect3_d4.jsonl) give exact fractions.

## Independent reduction

The [D4 reducer](shatter/detect3_d4.py) constructs a Boolean incidence matrix
between adjacent time strata. Row and column sums give branch and termination
events. Multiply matrices over the Boolean semiring once for reachability
and once retaining only nonwinding edges of degree one at both ends. The
second product certifies continuation; only the first means ambiguous;
neither means separate. Missing strata censor. Incidence tokens must be
certified to persist across the transition; equal arbitrary IDs do not suffice.

On [D3](DETECT3-D3.md) this shares the sign scheduler and vertex partitions,
not the previous path flags or event reduction. Each of 12³ and 24³ matched
107/107 histories, 260 endpoint regions, 128 timed events, 42 continuations,
58 separations and 88 ambiguous pairs with zero extras or misses. All 107
gap controls per grid censored. This is a regression, not independent new
draws. On MEET the connected filler cells provide the incidence tokens:
one birth, one continuation from step 250, no subsequent events.

## Minimal nonredundant motion contract (PROPOSED)

For these piecewise-affine epochs, require a versioned path convention and
deterministic regeneration of every drift endpoint, oriented mesh, domain
identifications and ordered changes of ties. Bind those choices to the recipe.
No new arrays are needed for this MEET suffix. For a generator with independent
intermediate motion, retain only the non-regenerable knot times and free
coordinates or equivalent generating inputs. Remeshing requires a reproducible
transition relating the two physical domains, including sided traces at
contact. Otherwise censor at the transition. Reconstruct fillings, determinant
bounds, partitions, incidence and events on demand. This is sufficient for
the tested family; the octahedron proves some path information necessary,
not a universal minimum bit count.

**Next discriminator:** two adjacent released fans with a shared moving rim,
including a zero-duration touch. Require either a conforming complement
through each open time interval and certified incidence across the touch,
or an explicit unresolved result. A single-fan completion cannot decide
this. No collision law, strand clearance or fracture/flow association was tested.

## Reproduction

[Freeze](DETECT3-D4-FREEZE.md) `a4ed0cb`, implementation `7b1fc08`, tosh,
2026-12-12, exit 0. Receipt SHA-256
`93e49244e54e3699d2bd10cd56cbe2a525f0adb571780fb7958f8787e72a3122`.

```sh
tools/ilk-remote --lane amt-d4 --no-merge tosh -- nice -n 15 env \
  OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1 \
  ilk-python -B proto/amtflow/shatter/detect3_d4_check.py
```

**Draft for Binyamin, unsent.** On one numerical release we could prove an
enclosed gap stayed open along the specified discrete drifts. A separate
prescribed replay allowed an unseen closure. Which material law would fix
the trajectory and contact outcome when two openings meet?
