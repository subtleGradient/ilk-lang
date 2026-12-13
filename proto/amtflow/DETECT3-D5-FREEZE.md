# D5 · moving shared rim and exact contact

Preregistered engineering gate for [surface detection](../../.tasks/task-shatter-detect.md).
Use the first 16 hex digits of this commit as Python `Random` seed. Eight
blocks of two adjacent released fans, two interior shared-rim vertices,
stationary outer box, randomized rational motion, vertex relabeling and cell
order. Geometry and connectivity only enter the reader; oracle stays outside.
Manufactured, not an independent holdout or a physical contact law.

* Quadratic rational-coordinate trajectories on one tick. Require a conforming
  oriented completion by material and empty tetrahedra on all open intervals
  and at exact contacts, with instantaneous quotient of coincident paired
  vertices. No positive material cell may collapse. Certify polynomial signs
  throughout; an unresolved sign, unsupported degeneracy, missing path or
  inconsistent boundary must abstain, never repair. Use [D4](DETECT3-D4.md)
  reduction on proven incidences, not centroid or sampled overlap.
* Per block: open, permanently divided, simultaneous double-port pinch,
  single active port pinch, staggered contacts with a bypass, isolated lobe
  replacement beside an unaffected neighbour, whole-opening replacement,
  split, merge, two-in/two-out encounter and a matched no-contact path.
  Require exact endpoint counts, all pair verdicts, complete event times and
  contact times including tangencies. Check one and two probes per open
  interval separately. Report all misses, extra events and abstentions.
* Pick interior tangencies off the half-tick. Require the pinch and matched
  control to have identical sampled ends and distinct correct lineage.
  Count misses of endpoint and half-tick inspection. With unknown motion
  censor both. Veto interpenetration hidden between positive endpoints,
  material flattening, a broken completion and a displaced exterior.

Preserve failures, identities and repair versions. Assess whether further
manufactured fans add information before extending the family.
