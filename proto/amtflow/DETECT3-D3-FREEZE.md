# D3 · manufactured periodic surface gate (OURS)

Freeze before scoring. Seed Python `random.Random` with the first 16 hex digits
of this commit. Shuffle histories, axes and integer translations (force a seam
crossing in at least half the blocks). Only the periodic mesh, signed material
geometry at knots and motion contract enter either tracker. Construction truth
stays in the scorer. Input blind, not an independent holdout. Preserve failures.

Domain: side 12, periodic Freudenthal tetrahedra, closed material `f ≤ 0`,
piecewise linear in space, nodal values affine between authenticated integer
knots 0,1,2. This is prescribed geometry, not a pressure cut, dynamics or a
claim about interpolating replay. Exact zero blocks. Require nonempty 3D open
complement and no nonzero lift cycle for enclosure. No inferred knot or charge.

* Eight blocks each: stationary isolated tent, disjoint-endpoint moving tent,
  identical-end replacement, partial-overlap replacement, unaffected neighbour
  beside a replacement, split, merge, instantaneous split/rejoin, within-step
  bridge exchange, simultaneous two-in/two-out encounter through a shared
  component, opening to a winding channel and reseal. Check exact events and
  times, endpoint counts, all endpoint pairs (continue, separate, ambiguous).
  No continuation across branching or venting. Censor both observation edges.
  Encounter is geometric only. Check isolated tent volume exactly 1/2.
* Eight additional seam-translated non-column solids with multiple void layers
  and a closed loop; eight random correlated extruded fields with guaranteed
  winding; all material, all empty and zero barriers. No false enclosures.
* Repeat at 12³ and 24³ vertices (same physical PL geometry by subdivision);
  one vs two probes per open sign interval, including every exact root; full
  vs missing middle knot (must censor the latter, even for true links).
  Independent vertex and tetrahedron incidence trackers, same motion contract.
  Score every setting separately. Require exact answers on complete histories
  for both, no claims with gaps. Abstentions on required answers count as misses.
  Report paired counts and 95% Wilson bounds for random negatives; do not pool.

This gate advances [the detector task](../../.tasks/task-shatter-detect.md).
It cannot close field association, physical collisions or D1a knot clearance.
