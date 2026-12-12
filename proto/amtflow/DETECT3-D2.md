# D2 — when can an opening be followed?

**Scoped pass, planted instruments only.** Complete affine material histories resolved all 64 replacements on each grid. With geometry alone, or the middle motion knots missing, neither tracker certified any link. The [D1a failure](DETECT3.md) stands. [The detector task](../../.tasks/task-shatter-detect.md) remains open.

## The information limit

Let `O` return the sampled geometry of a history and `C` indicate continuous, unbranched opening between two observations. If `O(H₁) = O(H₂)` but `C(H₁) ≠ C(H₂)`, no function of `O` equals `C` on both. Even a randomized binary rule choosing continuation with probability `p` on that observation has errors `1−p` and `p`. At least one is ≥½. An error-free rule on both histories must abstain.

Such a pair exists even with exact endpoint material coordinates. Between opposed walls at `m(t) ± g(t)/2`, take a positive constant `g₀` in one history and `g₀ |2t−1|` in the other for time normalized to `[0,1]`. Use the same midplane `m(t)` and sealed sides. The second opening is empty at the midpoint. The sampled ends coincide. This excursion can be inserted inside any unsampled interval without path constraints, even leaving constant-gap neighbourhoods at both ends to match sampled velocities. In the panel, 48 matched pairs per grid had byte-identical endpoint masks **and** identical material positions at knots 0, 2 and 4. A closure at knot 1 or 3 changes the answer.

This is a non-identifiability result for unrestricted intervening motion, not a claim that every pair of frames admits both answers. D2 conservatively censors the whole interval when the motion contract or a knot is missing. The cost of that choice is measured below.

## Positive certificate

The [reader](shatter/detect3_d2.py) uses a fixed 12×12 partition of a side-3 box into square footprints. Each has a solid attached to the bottom and another to the top. Their free-face positions `lᵢ(t), uᵢ(t)` are the two material degrees of freedom per column, in units of 1/16. The index is spatial mesh connectivity; there is no cavity identifier. Faces may touch but not penetrate. The rim stays closed. For this manufactured domain the motion **is** affine between each consecutive pair of five knots, rather than an assumption fitted to sparse outputs. Given these positions and the static contract, the reader derives all masks, partitions, events and paths. Only the recipe and audit counts are retained.

1. **Exact slice.** A footprint contains an open interval iff `uᵢ−lᵢ > 0`. Adjacent open footprints communicate iff `uᵢ−lⱼ > 0` and `uⱼ−lᵢ > 0`. At equality the touching solids block passage. Each open column interior is connected; a positive face overlap gives a path through the face. Conversely a path in the open complement can be perturbed off grid edges and corners, so face passages suffice. Graph components are exactly the open components. D2 checks both endpoint renders and their detected partitions against this representation.
2. **No skipped topology.** These predicates have affine left sides on each segment. Enumerate the knots and every interior sign-changing root `a/(a−b)` for endpoint values `a,b`. An identically zero predicate stays false. Evaluate at each exact event and one midpoint per intervening interval; the signs are constant on that open interval. Rational times and integer comparisons after multiplying by the common denominator preserve zero-duration contacts.
3. **Time-directed paths.** Join an event component to an adjacent interval component iff they share an open column. Necessity follows from openness at the event: a small spatial neighbourhood persists on the adjacent side. Sufficiency follows by following a shared column's mid-height through the event. Inside an interval one can switch columns along a finite chain of overlapping faces near its midpoint: strict inequalities give a positive time neighbourhood for those crossings. The edges therefore compose to a continuous path with increasing time. This is a topological witness, without a propagation-speed bound.
4. **Decision.** No directed path means separation. For a positive link require one successor and one predecessor along the entire path, plus a unique proposal from that tracker. A split or merge ends identity even if the branches rejoin. Tracker A (voxel overlap) returns a common column open throughout: its mid-height gives a single continuous witness. Tracker B (centroid and volume) returns the sequence of shared columns for the transitions, allowing a handoff. All remaining pairs are unresolved. The [proposal methods](shatter/detect3_track.py) differ; the exact spacetime veto is shared.

## Frozen challenge and results

[Preregistration](DETECT3-D2-FREEZE.md) `4812300d2bff16a681c15e1267c494998c080eba` supplied the post-freeze seed `0x4812300d2bff16a6`. The [scorer](shatter/detect3_d2_check.py) generated 16 blocks with randomized positions, sizes, reflections and axis choices, shuffled 192 histories, and kept the construction oracle outside `assess`. This is input blinding, not an independently authored holdout. The same histories were rendered at 24³ and 48³; counts below are **per grid**, not pooled. Both resolutions gave identical scores.

| History | Tracker | Positive links / 80 | Misses | Abstentions / 272 | Separations | Replacements confirmed / 64 | False links / separations |
|---|---|---:|---:|---:|---:|---:|---:|
| All knots | A | 64 (80%) | 16 | 112 | 96 | 64 | 0 / 0 |
| All knots | B | 80 (100%) | 0 | 96 | 96 | 64 | 0 / 0 |
| Geometry alone | Each | 0 | 80 | 272 | 0 | 0 | 0 / 0 |
| Knots 0, 2, 4 | Each | 0 | 80 | 272 | 0 | 0 | 0 / 0 |

* Of 272 endpoint pairs, 80 were unbranched continuations, 96 were separated (64 replacements plus 32 unrelated cross-pairs), and 96 were branch-ambiguous. Before certification **both raw methods made 96 false links**. They disagreed on 16 pairs.
* Each certified all 16 stationary openings, 16 axial drifts, 16 partial-overlap lateral drifts and 16 unaffected neighbours beside a replacement. A abstained on all 16 disjoint-footprint handoffs; B followed all 16. The frozen coverage minima were 70% and 90%, respectively.
* Every split, merge, split/rejoin, and exchange had the correct event order **and exact times**. In the 16 bridge exchanges all five knot slices were connected. In eight, the two passages both closed only at the half-tick; in eight, they were both shut from one-third to two-thirds of a tick. An independent face flood verified the connected knot slices and disconnection at the predicted contacts. These exchanges would defeat a check limited to complete knot slices.
* An unknown motion law forced abstention. Penetration, an open rim and a mismatched endpoint were rejected. A complete knot stream is a trusted input in this test; the reader cannot authenticate history or detect a falsely asserted interpolation law.

Run on tosh, single CPU thread, 2026-12-12, implementation `491e8ee`, exit 0. [Planted receipts](shatter/detect3_d2.jsonl) SHA-256 `bca686b2304605af0008a4b1359055bde771589c0b03425641f57a5dd9864de9`.

```sh
tools/ilk-remote --lane amt-detect --no-merge tosh -- nice -n 10 env \
  OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
  ilk-python -B proto/amtflow/shatter/detect3_d2_check.py
```

**Remaining limit.** These are aligned columns, not evolving fracture meshes. Applying the proof to [material replay](RECORD3.md) needs certified within-step trajectories, topology changes and contact times, or bounds that return unresolved when connectivity could differ. D2 does not address D1a's translation-sensitive topology, general field extraction, collisions or physical persistence.

**Note for Binyamin (draft, unsent):** We tested prescribed wall motions, not your dynamics. Matching snapshots could hide a closure. With complete motion we could tell when the opening stayed connected, even if it moved between different walls. This resolves a measurement ambiguity in a restricted geometry. Should continuity of the open region alone count, or must a physical survivor also retain some material or field quantity?
