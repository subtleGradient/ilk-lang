# D5 · does a shared-rim touch split the opening?

**Only if it closes the last passage.** In the manufactured two-fan panel,
simultaneous closure split the opening and immediately rejoined it. Staggered
touches left a path through the other port. Neither endpoint inspection nor
adding the half-tick saw any of eight planted instantaneous pinches. The
continuous certificate distinguished all three cases. This is prescribed
geometry, not a collision law or a physical survivor.

## What was tested

[Freeze](DETECT3-D5-FREEZE.md) `0fa9d93` supplied the seed. The
[scorer](shatter/detect3_d5_check.py) builds two triangular fans over adjacent
rectangles. They share a three-edge rim with two movable interior vertices.
Each lobe center and each interior rim vertex has two independently addressable
traces. The perimeter stays tied. Triangular prisms between the box walls and
the two sheets are material, and a staircase subdivision between the sheets
proposes empty tetrahedra. The reader receives this **candidate completion**,
the pinned box shell, trace pairing and quadratic vertex paths, not the lobe
anchors, answers or case names. Motion includes tangential drift and differing
opening directions. Eight blocks vary rational paths, vertex names and cell
order. This is input blinding, not a separate author's holdout.

The construction oracle follows the two center gaps and the two rim ports.
A positive port joins the open lobes. With both shut the full shared rim is
material; positive lobes lie on opposite sides. One lobe can also disappear
beside a surviving neighbour. At a simultaneous collapse of all four pairs
there is no empty volume. Expected events follow from these prescribed
heights, not from running the tetrahedral flood.

## Certificate and failure boundary

The [reader](shatter/detect3_d5.py) extends the
[single-fan chord check](DETECT3-D4.md) to quadratic paths with instantaneous
changes in the number of nondegenerate empty tetrahedra.

1. Solve the first nonidentical coordinate of each proposed pair difference
   exactly; check candidate roots against all three coordinates. A double
   root matters even without a sign change. Distinguish permanent coincidence
   from isolated contacts. Unsupported irrational candidates abstain, even
   when additional analysis could exclude them.
2. Partition the tick at all contact times. On each open interval identify
   permanently coincident pairs. At each exact knot additionally identify
   the pairs touching there. Delete only **filler** tetrahedra with repeated
   vertices after identification. A collapsed material cell or a residual
   flat cell with four distinct labels is unresolved. These identifications
   belong to the geometry query; the released traces never rebond.
3. Each edge has three quadratic Bernstein controls. By multilinearity the
   determinant control of degree six at index `k`, times `choose(6,k)`, is
   the sum over `i+j+l=k` of edge-control determinants weighted by
   `choose(2,i) choose(2,j) choose(2,l)`. Nonnegative numerators with at least
   one positive give strict positivity on the **open** interval. Exact knots
   get independent strict determinant tests after quotienting. Negative
   coefficients veto the certificate; they need not prove penetration.
   All arithmetic here is rational.
4. Require opposite internal face orientations, unchanged pinned exterior
   chain and no exposed filler face. As in D4, oriented ray counting gives
   multiplicity one inside and zero outside, so the positive tetrahedra tile
   the box. No filler can occupy material interior. Flood fillers across
   shared triangular faces: paths in the open complement can avoid the
   finite edge and vertex skeleton. Touching through a point alone is not
   a passage.
5. A filler still positive at a knot persists on the adjacent open interval.
   Its barycenter supplies an incidence witness. Conversely an open path
   through the knot can be perturbed into such a cell: an interior point
   has positive clearance from the finite union of closed moving material
   tetrahedra. The interval partition is constant in cell labels. Thus
   shared **surviving** filler indices suffice for the [Boolean event
   reducer](shatter/detect3_d4.py) in this fixed completion. This argument
   does not transport indices through an arbitrary remesh.

## Results · tosh, 2026-12-12

Implementation `3a3ea6f`, exit 0. [Receipts](shatter/detect3_d5.jsonl)
SHA-256 `eb94e900a194d3ba6a62f90838d3b144a1d11f5ec26ff93d115c8c107c636d34`.
Per setting; the extra probe repeats the certified interval partition and
tests incidence reduction, not an independent geometry measurement.

| Probes | Histories | Endpoint regions | Isolated pair contacts | Permanent pairs | Timed events | Continue / separate / ambiguous |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 88 | 240 | 144 | 40 | 96 | 48 / 48 / 80 |
| 2 | 88 | 240 | 144 | 40 | 96 | 48 / 48 / 80 |

Zero missed or extra events, incorrect links or unsupported abstentions on
the complete positive panel. Ambiguity is a required answer after branching,
not a positive identity. The endpoint split, merge and two-in/two-out cases
test one-sided incidence at the recorded boundaries only.

* **Matched endpoints:** both ports follow `(t−r)²`, or its strictly positive
  endpoint chord, with the same center paths. The endpoint coordinates are
  identical. The former gives split and merge at `r`, the latter continuation.
  All eight `r` were off the half-tick. Static inspection saw one region at
  every observed time and missed 8/8 pinches at both cadences. This concerns
  sampled connectivity; three exact coordinate samples plus a guaranteed
  quadratic law would determine the paths. Without motion both members of
  all eight pairs censored.
* **Degeneracies:** all eight examples of each defect abstained: signed gap
  `(t−1/4)(t−3/4)` with hidden reversal, material flattening, missing cell
  and displaced exterior. Both reversal and flattening failed orientation;
  neither was scored as a physical disappearance. Total required abstentions
  including missing paths: 48/48 per setting.

```sh
tools/ilk-remote --lane amt-d5 --no-merge tosh -- nice -n 15 env \
  OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1 \
  ilk-python -B proto/amtflow/shatter/detect3_d5_check.py
```

## Pivot: remove the supplied completion

More paired fans with the same staircase would mainly retest the oracle.
The reusable result is a **verifier**, not a method for finding a filling
or predicting impacts. Next, withhold filler connectivity and trace pairing
from an independently triangulated two-sided replay. Give only the motion
contract, material mesh and release history. Require reconstruction of a
checked local completion or abstention. Force a vertex–face contact away
from matching vertices and change the triangulation on one side. Compare
against a known spacetime partition and report abstention coverage. Such
contact needs feature-event isolation and verified incidence across changes
of filling, not more temporal probes. If no admissible motion is available,
keep the [D4 information limit](DETECT3-D4.md) and prioritize the missing
surface law. Derived fillings and event graphs need no history storage.

**Draft for Binyamin, unsent.** A prescribed contact ended continuity only
when it blocked the last route. We can verify that distinction for a supplied
moving mesh. What governs the motion and exchange of momentum when unrelated
faces first touch?
