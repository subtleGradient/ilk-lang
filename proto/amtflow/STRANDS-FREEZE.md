# S1 · topology of a sampled strand

Before scoring the [strand task](../../.tasks/task-shatter-strands.md).
The [D1a](DETECT3.md) panels are public; input blind, not a fresh holdout.
Seed Python `Random` from the first 16 hex digits of this commit.

* All eight D1a positive masks, sizes 64³, 96³, 128³. Repeat after a
  random integer periodic translation and vary collapse order (ascending
  and descending). Only masks, pitch and algorithm settings enter the
  reader. Include empty, full, hollow and three winding controls, a ball,
  an edge pinch and a corner pinch. Keep raw failures and counts per
  setting. No smoothed or supplied paths as evidence.
* Interpret exact masks as unions of **closed voxels**. Require a compact
  lift, PL manifold checks and elementary collapse onto an embedded interior
  polygonal circle before any core invariant. Give lower bounds on core
  clearance and separation of nonincident segments, and the exact minimum
  inter-body L∞ gap for pairs. Test a possible bridge by expanding each
  body one Chebyshev cell; do not infer robustness from exact topology.
* Score only the following distinctions: nonconstant Fox 3-colorability
  for either trefoil hand, Fox 5 for figure-eight, neither for ring and
  twisted unknot. Test both primes for every core; require exact generic
  integer projections, no guessed crossing repairs. For the pairs require
  absolute linking 1 and 0 respectively. No inference of handedness, full
  knot name, splitness or unknot from these tests. Compare against the
  construction; mismatches might be digitization changes, not classifier
  errors. Count all abstentions as misses. Require zero false calls, no
  translation changes and complete coverage at 128³ in both orders for
  the exact-mask panel pass. Report coarser losses, not pooled confidence.
* For the weaker interpretation (membership only at sample sites), give
  indistinguishable examples changing clearance and topology. Distinguish
  that limit from the exact voxel theorem. Never promote a synthetic panel.
